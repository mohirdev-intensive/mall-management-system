"""Mini App initData check (TZ §6, F16): only data signed by Telegram for OUR bot, and fresh, is accepted."""
import hashlib
import hmac
import json
import time
from urllib.parse import urlencode

from django.core.cache import cache
from django.test import SimpleTestCase, TestCase, override_settings

from bot import views
from bot.webapp import InvalidInitData, validate_init_data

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

    def test_valid_data_signs_the_session_in(self):
        response = self.post(sign(fields(auth_date=int(time.time()))))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.session["tg_user_id"], 777)
        self.assertEqual(self.client.session["tg_first_name"], "Ali")

    def test_sign_in_starts_a_new_empty_session(self):
        """New session id (no fixation) and nothing left from a previous user on a shared phone."""
        session = self.client.session
        session["leftover"] = "from user A"
        session.save()
        old_key = session.session_key
        self.post(sign(fields(auth_date=int(time.time()))))
        self.assertNotEqual(self.client.session.session_key, old_key)
        self.assertNotIn("leftover", self.client.session)

    def test_long_first_name_is_cut(self):
        self.post(sign(fields(auth_date=int(time.time()), user={"id": 5, "first_name": "A" * 300})))
        self.assertEqual(len(self.client.session["tg_first_name"]), 64)

    def test_post_without_csrf_token_is_refused(self):
        """Login CSRF: another site must not be able to sign a visitor in as the attacker."""
        client = self.client_class(enforce_csrf_checks=True)
        response = client.post(self.URL, {"init_data": sign(fields(auth_date=int(time.time())))})
        self.assertEqual(response.status_code, 403)
        self.assertNotIn("tg_user_id", client.session)

    def test_post_with_the_pages_csrf_token_works(self):
        client = self.client_class(enforce_csrf_checks=True)
        html = client.get("/").content.decode()
        token = html.split('name="csrf-token" content="')[1].split('"')[0]
        response = client.post(self.URL, {"init_data": sign(fields(auth_date=int(time.time())))},
                               HTTP_X_CSRFTOKEN=token)
        self.assertEqual(response.status_code, 200)

    def test_forged_data_gets_403_and_no_session(self):
        forged = sign(fields(auth_date=int(time.time()))).replace("%22id%22%3A777", "%22id%22%3A1")
        self.assertEqual(self.post(forged).status_code, 403)
        self.assertNotIn("tg_user_id", self.client.session)

    def test_outdated_data_gets_403(self):
        self.assertEqual(self.post(sign(fields(auth_date=int(time.time()) - 2 * 86400))).status_code, 403)

    def test_get_is_not_allowed(self):
        self.assertEqual(self.client.get(self.URL).status_code, 405)

    def test_rate_limited_per_address(self):
        for _ in range(views.AUTH_LIMIT):
            self.assertEqual(self.post("x").status_code, 403)
        self.assertEqual(self.post("x").status_code, 429)
        # another address is not affected
        self.assertEqual(self.post("x", HTTP_X_FORWARDED_FOR="10.0.0.9").status_code, 403)

    def test_faked_forwarded_entries_do_not_bypass_the_limit(self):
        """Only the last X-Forwarded-For entry (added by the proxy) counts; the client controls the rest."""
        for i in range(views.AUTH_LIMIT + 1):
            response = self.post("x", HTTP_X_FORWARDED_FOR=f"1.1.1.{i}, 10.0.0.5")
        self.assertEqual(response.status_code, 429)
