"""Findings of the independent review of 2026-12-20. Run on the code before the fixes, every finding
fails at least one test here; the others guard what must keep working."""
import tempfile
from datetime import timedelta
from unittest import mock

from django.conf import settings
from django.core.cache import cache
from django.core.exceptions import ValidationError
from django.core.management import call_command
from django.db import DatabaseError
from django.test import SimpleTestCase, TestCase, override_settings
from django.utils import timezone

from analytics import record as record_module
from analytics.models import Event
from bot import replies
from goodbuy.ratelimit import is_blocked
from promos.models import Promotion
from stores.models import Category, Floor, Store
from stores.pictures import static_file_exists

BROWSER = "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/131.0 Mobile Safari/537.36"


def ask(text, chat_id=42):
    return replies.reply_to({"message": {"text": text, "chat": {"id": chat_id, "type": "private"}}})


class BotLimitTests(TestCase):
    """M1: a script writing to the bot must not fill the database."""
    fixtures = ["demo"]

    def setUp(self):
        cache.clear()

    def test_a_chat_over_its_limit_gets_no_answer_and_writes_nothing(self):
        with mock.patch.object(replies, "CHAT_LIMIT", 3):
            answers = [ask("kofe") for _ in range(5)]
            other = ask("kofe", chat_id=43)
        self.assertEqual([a is not None for a in answers], [True, True, True, False, False])
        self.assertIsNotNone(other)  # other people are not affected
        self.assertEqual(Event.objects.count(), 4)

    def test_bot_events_stop_at_the_site_wide_limit_but_the_bot_still_answers(self):
        with mock.patch.object(record_module, "SITE_MINUTE_LIMIT", 2):
            answers = [ask("kofe", chat_id=n) for n in range(4)]
        self.assertTrue(all(answers))
        self.assertEqual(Event.objects.count(), 2)

    def test_a_broken_cache_does_not_silence_the_bot(self):
        with mock.patch.object(replies, "hit", side_effect=DatabaseError("no cache table")), \
                self.assertLogs("bot.replies", "ERROR"):
            self.assertIsNotNone(ask("/start"))


class SharedQuotaTests(TestCase):
    """L2: requests refused for one address must not use up everyone's quota."""
    fixtures = ["demo"]

    def test_refused_requests_do_not_count_for_the_site(self):
        cache.clear()
        with mock.patch.object(record_module, "RATE_LIMIT", 2), mock.patch.object(record_module, "SITE_MINUTE_LIMIT", 4):
            for _ in range(10):
                self.client.get("/promos/", HTTP_USER_AGENT=BROWSER, REMOTE_ADDR="10.0.0.1")
            self.assertFalse(is_blocked("event-site-min", "all", 4))
            self.client.get("/promos/", HTTP_USER_AGENT=BROWSER, REMOTE_ADDR="10.0.0.2")
        self.assertEqual(Event.objects.count(), 3)


class WrongFileNameTests(TestCase):
    """M2: the admin refuses a file that does not exist."""
    fixtures = ["demo"]

    def test_the_admin_form_refuses_a_missing_file(self):
        now = timezone.now()
        store = Store.objects.get(slug="nova-shoes")
        store.photo = "img/cat/oyoq-kiyimm.webp"
        promo = Promotion(title_uz="Sinov", image="img/nope.webp", starts_at=now, ends_at=now + timedelta(days=1))
        cases = [(store, "photo"), (promo, "image"),
                 (Floor(number=9, name="9-qavat", svg="floors/no-such-floor.svg"), "svg"),
                 (Floor(number=9, name="9-qavat", svg="img/cat/kiyim.webp"), "svg")]  # exists, but is not a plan
        for obj, field in cases:
            with self.assertRaises(ValidationError) as ctx:
                obj.full_clean()
            self.assertEqual(list(ctx.exception.message_dict), [field])

    def test_existing_files_are_accepted(self):
        store = Store.objects.get(slug="nova-shoes")
        store.photo = "img/cat/kiyim.webp"
        store.full_clean()
        self.assertEqual(store.cover_url, "/static/img/cat/kiyim.webp")
        for floor in Floor.objects.all():
            floor.full_clean()

    def test_names_the_manifest_does_not_know_are_refused(self):
        for path in ["img//cat/kiyim.webp", "./img/cat/kiyim.webp", "img/cat", "../.env", "/etc/passwd",
                     "img\\cat\\kiyim.webp", "a\x00b"]:
            self.assertFalse(static_file_exists(path), path)


class ProductionStorageTests(TestCase):
    """M2: the pages stay up with a wrong name already in the database. The other tests use the plain storage,
    which never fails, so this one runs collectstatic and the strict storage of production."""
    fixtures = ["demo"]

    def test_pages_fall_back_instead_of_an_error(self):
        now = timezone.now()
        Store.objects.update(photo="img/nope.webp")
        Promotion.objects.create(title_uz="Sinov", image="img/nope.webp", starts_at=now, ends_at=now + timedelta(hours=1))
        manifest = {**settings.STORAGES,
                    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage"}}
        with tempfile.TemporaryDirectory() as folder, override_settings(STORAGES=manifest, STATIC_ROOT=folder):
            call_command("collectstatic", interactive=False, verbosity=0)
            for url in ["/", "/promos/", "/stores/", "/stores/nova-shoes/", "/map/", "/rent/"]:
                self.assertEqual(self.client.get(url).status_code, 200, url)


class OddAddressTests(TestCase):
    """L1: strange text in the address is an ordinary page, not an error 500."""
    fixtures = ["demo"]

    def test_odd_filters(self):
        for url in ["/stores/?floor=²", "/map/?floor=²", "/stores/?floor=" + "9" * 5000, "/map/?floor=" + "9" * 5000,
                    "/stores/?category=%00", "/stores/?q=kofe&category=%00", "/stores/?q=%00kofe", "/map/?store=%00",
                    "/map/?unit=%00", "/promos/?kind=%00"]:
            self.assertEqual(self.client.get(url).status_code, 200, url[:40])

    def test_beacon_refuses_a_store_that_is_not_a_slug(self):
        response = self.client.post("/e/", {"t": "call", "s": "\x00"}, HTTP_USER_AGENT=BROWSER)
        self.assertEqual(response.status_code, 400)

    def test_normal_filters_still_work(self):
        stores = self.client.get("/stores/?floor=2&category=kafe").context["result"].stores
        self.assertTrue(stores)
        self.assertEqual({(s.floor.number, s.category.slug) for s in stores}, {(2, "kafe")})


@override_settings(TELEGRAM_WEBHOOK_SECRET="test-secret-123")
class WebhookHeaderTests(SimpleTestCase):
    def test_a_secret_that_is_not_ascii_is_forbidden(self):
        response = self.client.post("/bot/webhook/", data="{}", content_type="application/json",
                                    headers={"X-Telegram-Bot-Api-Secret-Token": "é"})
        self.assertEqual(response.status_code, 403)


class BotEscapeTests(TestCase):
    """L6: Telegram refuses a message with a stray "<", so names from the admin are escaped too."""
    fixtures = ["demo"]

    def test_category_and_floor_names_are_escaped(self):
        Category.objects.update(name_uz="Kafe <3")
        Floor.objects.update(name="Qavat <1>")
        for text in ("kofe", str(replies.PROMOS), str(replies.RENT)):
            body = ask(text)["text"]
            self.assertNotIn("<3", body)
            self.assertNotIn("<1>", body)
        self.assertIn("Kafe &lt;3", ask("kofe")["text"])
