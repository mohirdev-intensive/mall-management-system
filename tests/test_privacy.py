"""PRD F17, TZ §7: the privacy page tells the truth about what is stored, and people can delete their row."""
import io
from datetime import timedelta

from django.core.cache import cache
from django.core.management import call_command
from django.db import connection
from django.test import TestCase, override_settings
from django.utils import timezone

from analytics.management.commands.prune_events import KEEP_DAYS
from analytics.models import Event
from analytics.record import record
from bot.models import BotChat
from bot.replies import reply_to
from goodbuy import ratelimit


def update(text, chat_id=42, lang="uz"):
    return {"message": {"text": text, "chat": {"id": chat_id, "type": "private"}, "from": {"language_code": lang}}}


class PrivacyPageTests(TestCase):
    fixtures = ["demo"]

    def test_page_in_both_languages_with_the_real_retention_numbers(self):
        self.assertEqual((KEEP_DAYS, BotChat.KEEP_DAYS), (90, 365))  # changed? then the page text must change too
        uz = self.client.get("/privacy/").content.decode()
        ru = self.client.get("/ru/privacy/").content.decode()
        for text in ("<h1>Maxfiylik siyosati</h1>", "12 oy saqlanadi", "90 kun saqlanadi", "/delete", "yurist tekshirmagan"):
            self.assertIn(text, uz)
        for text in ("<h1>Политика конфиденциальности</h1>", "12 месяцев", "90 дней", "/delete", "не проверен юристом"):
            self.assertIn(text, ru)

    def test_public_pages_link_to_it_and_set_no_cookies(self):
        for url in ("/", "/stores/", "/stores/nova-shoes/", "/promos/", "/map/", "/privacy/"):
            response = self.client.get(url)
            self.assertIn('href="/privacy/"', response.content.decode(), url)
            self.assertFalse(response.cookies, url)  # the page promises: no tracking cookies

    def test_it_is_in_the_sitemap(self):
        self.assertIn("/ru/privacy/</loc>", self.client.get("/sitemap.xml").content.decode())


@override_settings(SITE_URL="https://goodbuy.example")
class BotPrivacyTests(TestCase):
    def test_delete_removes_only_the_senders_row(self):
        reply_to(update("🇷🇺 Русский", 42))
        reply_to(update("🇷🇺 Русский", 77))
        record("search", query="obuv", results=1)
        self.assertIn("удалены", reply_to(update("/delete 77", 42))["text"])   # another id in the text is ignored
        self.assertEqual(list(BotChat.objects.values_list("chat_id", flat=True)), [77])
        self.assertEqual(Event.objects.count(), 1)                              # statistics are not about a person
        self.assertIn("saqlangan ma'lumot yo'q", reply_to(update("/delete", 42))["text"])  # language: Telegram's again

    def test_delete_does_nothing_in_groups(self):
        reply_to(update("🇷🇺 Русский", 42))
        message = update("/delete", 42)
        message["message"]["chat"]["type"] = "group"
        self.assertIsNone(reply_to(message))
        self.assertEqual(BotChat.objects.count(), 1)

    def test_privacy_command_opens_the_page_in_the_chats_language(self):
        answer = reply_to(update("/privacy", lang="ru"))
        self.assertIn("/delete", answer["text"])
        self.assertEqual(answer["reply_markup"]["inline_keyboard"][0][0]["web_app"]["url"],
                         "https://goodbuy.example/ru/privacy/")

    def test_old_rows_are_pruned_and_choosing_again_restarts_the_year(self):
        for chat in (1, 2, 3):
            reply_to(update("🇷🇺 Русский", chat))
        BotChat.objects.filter(chat_id__in=(1, 2)).update(updated_at=timezone.now() - timedelta(days=366))
        reply_to(update("🇷🇺 Русский", 2))   # the same language again
        out = io.StringIO()
        call_command("prune_chats", stdout=out)
        self.assertEqual(set(BotChat.objects.values_list("chat_id", flat=True)), {2, 3})
        self.assertIn("1 chats", out.getvalue())


class AddressCounterTests(TestCase):
    """The page promises: the address itself is not written, and finished counters are deleted."""

    def setUp(self):
        cache.clear()

    def keys(self):
        with connection.cursor() as cursor:
            cursor.execute("SELECT cache_key FROM django_cache")
            return [row[0] for row in cursor.fetchall()]

    def test_the_address_is_not_in_the_key_and_addresses_count_apart(self):
        self.assertTrue(ratelimit.hit("t", "203.0.113.7", 1, 60))
        self.assertFalse(ratelimit.hit("t", "203.0.113.7", 1, 60))
        self.assertTrue(ratelimit.hit("t", "203.0.113.8", 1, 60))
        self.assertFalse([k for k in self.keys() if "203.0.113" in k])

    def test_finished_counters_are_deleted_and_running_ones_stay(self):
        ratelimit.hit("old", "a", 5, 60)
        ratelimit.hit("running", "b", 5, 60)
        with connection.cursor() as cursor:
            cursor.execute("UPDATE django_cache SET expires = now() - interval '1 hour' "
                           "WHERE cache_key LIKE '%%rl:old:%%' OR cache_key LIKE '%%rl-purged%%'", [])
        ratelimit.hit("new", "c", 5, 60)
        left = " ".join(self.keys())
        self.assertNotIn("rl:old:", left)
        self.assertIn("rl:running:", left)
        self.assertIn("rl:new:", left)
