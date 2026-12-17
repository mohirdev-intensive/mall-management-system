"""Mini App initData check (TZ §6, F16): only data signed by Telegram for OUR bot, and fresh, is accepted."""
import hashlib
import hmac
import json
import time
from urllib.parse import urlencode

from django.core.cache import cache
from unittest import mock

from django.test import RequestFactory, SimpleTestCase, TestCase, override_settings

from bot import views
from goodbuy.ratelimit import client_ip
from bot.webapp import TOKEN_MAX_AGE, InvalidInitData, user_from_request, validate_init_data

TOKEN = "123456:TEST-token-for-tests-only"
NOW = 1_800_000_000
USER = {"id": 777, "first_name": "Ali", "language_code": "uz"}


def sign(fields, token=TOKEN):
    """Build initData the way Telegram does (core.telegram.org/bots/webapps)."""
    check = "\n".join(f"{k}={v}" for k, v in sorted(fields.items()))
    secret = hmac.new(b"WebAppData", token.encode(), hashlib.sha256).digest()
    return urlencode({**fields, "hash": hmac.new(secret, check.encode(), hashlib.sha256).hexdigest()})


def fields(auth_date=NOW, user=USER):
    return {"auth_date": str(auth_date), "query_id": "AAH1", "user": json.dumps(user, separators=(",", ":"))}


class ValidateTests(SimpleTestCase):
    def check(self, init_data, token=TOKEN, now=NOW):
        return validate_init_data(init_data, token, now=now)

    def test_valid_data_returns_the_user(self):
        data = self.check(sign(fields()))
        self.assertEqual(data["user"]["id"], 777)

    def test_changed_user_id_is_refused(self):
        """Forged data: someone edits the user id but cannot recompute the hash without our token."""
        forged = sign(fields()).replace("%22id%22%3A777", "%22id%22%3A1")
        self.assertNotEqual(forged, sign(fields()))
        with self.assertRaises(InvalidInitData):
            self.check(forged)

    def test_signed_with_another_bot_token_is_refused(self):
        with self.assertRaises(InvalidInitData):
            self.check(sign(fields(), token="999:other-bot"))

    def test_missing_or_wrong_hash_is_refused(self):
        for bad in [urlencode(fields()), sign(fields())[:-1] + "0", sign(fields()) + "&hash=abc"]:
            with self.subTest(bad=bad[-20:]), self.assertRaises(InvalidInitData):
                self.check(bad)

    def test_outdated_data_is_refused(self):
        old = sign(fields(auth_date=NOW - 2 * 3600))
        with self.assertRaises(InvalidInitData):
            self.check(old)
        self.assertEqual(self.check(sign(fields(auth_date=NOW - 59 * 60)))["user"]["id"], 777)

    def test_data_from_the_future_is_refused(self):
        with self.assertRaises(InvalidInitData):
            self.check(sign(fields(auth_date=NOW + 600)))

    def test_new_signature_field_is_part_of_the_check(self):
        """Telegram now also sends `signature` (Ed25519); it is signed like any other field."""
        data = {**fields(), "signature": "abc_DEF-123"}
        self.assertEqual(self.check(sign(data))["user"]["id"], 777)
        with self.assertRaises(InvalidInitData):
            self.check(sign(data).replace("abc_DEF-123", "changed"))

    def test_non_ascii_or_short_hash_is_refused_not_a_crash(self):
        for bad_hash in ["%C3%A9" * 32, "ab", "G" * 64]:
            with self.subTest(bad_hash=bad_hash[:8]), self.assertRaises(InvalidInitData):
                self.check(urlencode(fields()) + "&hash=" + bad_hash)

    def test_repeated_user_field_is_refused(self):
        with self.assertRaises(InvalidInitData):
            self.check(sign(fields()) + "&user=%7B%22id%22%3A1%7D")

    def test_user_id_must_be_a_number(self):
        for user in [{"id": "777"}, {"first_name": "Ali"}]:
            with self.subTest(user=user), self.assertRaises(InvalidInitData):
                self.check(sign(fields(user=user)))

    def test_no_token_configured_fails_closed(self):
        with self.assertRaises(InvalidInitData):
            self.check(sign(fields(), token=""), token="")

    def test_garbage_is_refused(self):
        for bad in ["", "not a query", "a" * 5000, sign(fields(user="x"))]:
            with self.subTest(bad=bad[:15]), self.assertRaises(InvalidInitData):
                self.check(bad)


@override_settings(TELEGRAM_BOT_TOKEN=TOKEN)
class EndpointTests(TestCase):
    URL = "/tg/auth/"

    def setUp(self):
        cache.clear()

    def post(self, init_data, **extra):
        return self.client.post(self.URL, {"init_data": init_data}, **extra)

    def fresh(self, **kw):
        return sign(fields(auth_date=int(time.time()), **kw))

    def test_valid_data_returns_a_token_with_the_user(self):
        response = self.post(self.fresh())
        self.assertEqual(response.status_code, 200)
        request = RequestFactory().get("/", HTTP_X_GOODBUY_TG=response.json()["token"])
        self.assertEqual(user_from_request(request), {"id": 777, "name": "Ali"})

    def test_no_cookie_is_set(self):
        """Telegram Web / Desktop frame the page on another site, where our cookies are blocked
        (OPEN_QUESTIONS #27), so sign-in must not depend on one."""
        response = self.post(self.fresh())
        self.assertEqual(dict(response.cookies), {})

    def test_works_without_csrf_token(self):
        """Nothing ambient is set, so a cross-site POST gains nothing (no login CSRF), and the
        iframe in Telegram Web has no CSRF cookie to send."""
        client = self.client_class(enforce_csrf_checks=True)
        self.assertEqual(client.post(self.URL, {"init_data": self.fresh()}).status_code, 200)

    def test_tampered_token_is_refused(self):
        token = self.post(self.fresh()).json()["token"]
        request = RequestFactory().get("/", HTTP_X_GOODBUY_TG=token[:-2] + "xx")
        self.assertIsNone(user_from_request(request))
        self.assertIsNone(user_from_request(RequestFactory().get("/")))

    def test_old_token_is_refused(self):
        token = self.post(self.fresh()).json()["token"]
        request = RequestFactory().get("/", HTTP_X_GOODBUY_TG=token)
        with mock.patch("django.core.signing.time.time", return_value=time.time() + TOKEN_MAX_AGE + 60):
            self.assertIsNone(user_from_request(request))

    def test_long_first_name_is_cut(self):
        token = self.post(self.fresh(user={"id": 5, "first_name": "A" * 300})).json()["token"]
        self.assertEqual(len(user_from_request(RequestFactory().get("/", HTTP_X_GOODBUY_TG=token))["name"]), 64)

    def test_forged_data_gets_403_and_no_token(self):
        forged = self.fresh().replace("%22id%22%3A777", "%22id%22%3A1")
        response = self.post(forged)
        self.assertEqual(response.status_code, 403)
        self.assertNotIn("token", response.json())

    def test_outdated_data_gets_403(self):
        self.assertEqual(self.post(sign(fields(auth_date=int(time.time()) - 2 * 86400))).status_code, 403)

    def test_get_is_not_allowed(self):
        self.assertEqual(self.client.get(self.URL).status_code, 405)

    # Render's shape (OPEN_QUESTIONS #26): "<what the client sent>, <visitor>, <render hop>, <render hop>"
    def via_render(self, visitor, faked=""):
        return (faked + ", " if faked else "") + f"{visitor}, 10.1.0.1, 10.1.0.2"

    def long_window(self):
        """61 requests to a remote test database take longer than the real 60 s window, and the cache row expires
        by the database's clock, so a frozen Python clock is not enough: count these in a 15 min window."""
        patcher = mock.patch.object(views, "AUTH_WINDOW", 900)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_rate_limited_per_address(self):
        self.long_window()
        for _ in range(views.AUTH_LIMIT):
            self.assertEqual(self.post("x", HTTP_X_FORWARDED_FOR=self.via_render("5.5.5.5")).status_code, 403)
        self.assertEqual(self.post("x", HTTP_X_FORWARDED_FOR=self.via_render("5.5.5.5")).status_code, 429)
        # another visitor behind the same Render hops is not affected
        self.assertEqual(self.post("x", HTTP_X_FORWARDED_FOR=self.via_render("6.6.6.6")).status_code, 403)

    def test_faked_forwarded_entries_do_not_bypass_the_limit(self):
        """A client can put anything in front; only the entry Render adds before its own hops counts."""
        self.long_window()
        for i in range(views.AUTH_LIMIT + 1):
            response = self.post("x", HTTP_X_FORWARDED_FOR=self.via_render("5.5.5.5", faked=f"1.1.1.{i}"))
        self.assertEqual(response.status_code, 429)


class ClientIpTests(SimpleTestCase):
    def ip(self, forwarded=None):
        extra = {"HTTP_X_FORWARDED_FOR": forwarded} if forwarded is not None else {}
        return client_ip(RequestFactory().get("/", REMOTE_ADDR="127.0.0.9", **extra))

    def test_visitor_is_the_entry_before_renders_two_hops(self):
        self.assertEqual(self.ip("185.1.2.3, 10.1.0.1, 10.1.0.2"), "185.1.2.3")

    def test_faked_first_entry_is_ignored(self):
        self.assertEqual(self.ip("203.0.113.7, 185.1.2.3, 10.1.0.1, 10.1.0.2"), "185.1.2.3")

    def test_short_or_missing_header_falls_back_to_remote_addr(self):
        self.assertEqual(self.ip("10.1.0.1, 10.1.0.2"), "127.0.0.9")
        self.assertEqual(self.ip(""), "127.0.0.9")
        self.assertEqual(self.ip(), "127.0.0.9")
