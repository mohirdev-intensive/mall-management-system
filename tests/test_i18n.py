"""F9 / TZ §6: interface in Uzbek (default, no prefix) and Russian (/ru/); search understands Uzbek Latin and
Cyrillic; the bot speaks the chat's language. TZ §8 asks to test "two languages"."""
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from django.test import SimpleTestCase, TestCase, override_settings
from django.utils import timezone, translation
from django.utils.translation import ngettext

from bot import replies
from bot.models import BotChat
from promos.models import Promotion
from promos.templatetags.promos_tags import localdate
from stores.models import Store

TZ = ZoneInfo("Asia/Tashkent")
SECRET = "test-secret-123"


class SitePagesTests(TestCase):
    fixtures = ["demo"]

    def test_uzbek_is_the_default_without_prefix(self):
        response = self.client.get("/")
        self.assertContains(response, '<html lang="uz">')
        self.assertContains(response, "Kategoriyalar")

    def test_russian_under_ru_prefix(self):
        response = self.client.get("/ru/")
        self.assertContains(response, '<html lang="ru">')
        self.assertContains(response, "Категории")
        self.assertContains(response, "Одежда")            # category name from the database (name_ru)
        self.assertContains(response, "г. Ташкент")        # mall address
        self.assertNotContains(response, "Kategoriyalar")

    def test_every_page_exists_in_both_languages(self):
        for path in ["/", "/stores/", "/stores/nova-shoes/", "/map/", "/promos/"]:
            for prefix in ["", "/ru"]:
                with self.subTest(url=prefix + path):
                    self.assertEqual(self.client.get(prefix + path).status_code, 200)

    def test_machine_endpoints_have_no_language_prefix(self):
        self.assertEqual(self.client.get("/health/").status_code, 200)
        self.assertEqual(self.client.get("/ru/health/").status_code, 404)

    def test_switcher_keeps_the_page_and_the_query(self):
        response = self.client.get("/stores/?q=obuv")
        self.assertContains(response, 'href="/ru/stores/?q=obuv"')
        self.assertContains(self.client.get("/ru/stores/?q=obuv"), 'href="/stores/?q=obuv"')

    def test_links_stay_in_the_chosen_language(self):
        """PRD F9: after switching, the page stays in that language (links carry the /ru/ prefix)."""
        response = self.client.get("/ru/")
        self.assertContains(response, 'href="/ru/stores/"')
        self.assertContains(response, 'href="/ru/map/"')
        card = self.client.get("/ru/stores/?q=obuv")
        self.assertContains(card, 'href="/ru/stores/nova-shoes/"')

    def test_store_card_in_russian(self):
        response = self.client.get("/ru/stores/nova-shoes/")
        self.assertContains(response, "Повседневная и спортивная обувь")
        self.assertContains(response, "1-й этаж")
        self.assertContains(response, "Показать на карте")
        self.assertContains(response, 'href="/ru/map/?store=nova-shoes"')

    def test_empty_russian_text_falls_back_to_uzbek(self):
        Store.objects.filter(slug="nova-shoes").update(description_ru="")
        self.assertContains(self.client.get("/ru/stores/nova-shoes/"), "Kundalik va sport poyabzali")

    def test_results_count_uses_russian_plural(self):
        response = self.client.get("/ru/stores/?q=obuv", headers={"HX-Request": "true"})
        self.assertContains(response, "2 магазина")

    def test_search_finds_the_same_in_latin_and_cyrillic(self):
        """PRD F9 acceptance: "кийим" and "kiyim" give the same result, in both languages."""
        def names(url):
            return [s.name for s in self.client.get(url).context["result"].stores]
        latin = names("/stores/?q=kiyim")
        self.assertTrue(latin)
        self.assertEqual(names("/stores/?q=кийим"), latin)
        self.assertEqual(names("/ru/stores/?q=кийим"), latin)

    def test_map_in_russian(self):
        response = self.client.get("/ru/map/?store=nova-shoes")
        self.assertContains(response, "отмечен красным")
        self.assertContains(response, "1-й этаж")


class PromotionLanguageTests(TestCase):
    fixtures = ["demo"]

    def setUp(self):
        now = timezone.now()
        Promotion.objects.create(title_uz="Chegirma", title_ru="Скидка", conditions_uz="Shart", conditions_ru="Условие",
                                 starts_at=now - timedelta(days=1), ends_at=now + timedelta(days=2))

    def test_promotions_page_in_russian(self):
        response = self.client.get("/ru/promos/")
        self.assertContains(response, "Скидка")
        self.assertContains(response, "Условие")
        self.assertContains(response, "осталось 2 дня")
        self.assertNotContains(response, "Chegirma")

    def test_home_block_says_do_date_in_russian(self):
        # the "until <date>" line is on the store promotion cards; a mall-wide one gets the countdown band instead
        Promotion.objects.update(store=Store.objects.get(slug="nova-shoes"))
        self.assertContains(self.client.get("/ru/"), "до ")
        self.assertContains(self.client.get("/"), "gacha")


class DateAndPluralTests(SimpleTestCase):
    def test_localdate_follows_the_language(self):
        day = datetime(2027, 1, 7, tzinfo=TZ)
        self.assertEqual(localdate(day, "full"), "7-yanvar")
        with translation.override("ru"):
            self.assertEqual(localdate(day, "full"), "7 января")
            self.assertEqual(localdate(day), "7 янв")

    def test_russian_plural_forms(self):
        with translation.override("ru"):
            forms = [ngettext("%(count)s ta do'kon", "%(count)s ta do'kon", n) % {"count": n} for n in (1, 3, 5, 11, 21)]
        self.assertEqual(forms, ["1 магазин", "3 магазина", "5 магазинов", "11 магазинов", "21 магазин"])


class TranslationFileTests(SimpleTestCase):
    def test_every_text_has_russian_and_the_mo_is_fresh(self):
        """Same check as CI: a new Uzbek text without Russian, or a forgotten `compile`, fails here."""
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
        import i18n
        self.assertEqual(i18n.check(), 0)


def update(text, language_code=None, chat_id=42):
    sender = {"id": chat_id, "first_name": "T"}
    if language_code:
        sender["language_code"] = language_code
    return {"update_id": 1, "message": {"message_id": 5, "text": text, "from": sender,
                                        "chat": {"id": chat_id, "type": "private"}}}


@override_settings(TELEGRAM_WEBHOOK_SECRET=SECRET, SITE_URL="https://goodbuy.example")
class BotLanguageTests(TestCase):
    fixtures = ["demo"]

    def ask(self, text, language_code=None):
        return self.client.post("/bot/webhook/", data=json.dumps(update(text, language_code)),
                                content_type="application/json",
                                headers={"X-Telegram-Bot-Api-Secret-Token": SECRET}).json()

    def test_telegram_language_ru_gets_russian(self):
        data = self.ask("/start", language_code="ru")
        self.assertIn("Здравствуйте", data["text"])
        labels = [b["text"] for row in data["reply_markup"]["keyboard"] for b in row]
        self.assertIn("🔍 Найти магазин", labels)
        self.assertEqual(data["reply_markup"]["keyboard"][0][0]["web_app"]["url"], "https://goodbuy.example/ru/")

    def test_other_telegram_languages_get_uzbek(self):
        self.assertIn("Assalomu alaykum", self.ask("/start", language_code="en")["text"])

    def test_russian_menu_button_works(self):
        data = self.ask("🗺 Карта этажей", language_code="ru")
        urls = [b["web_app"]["url"] for row in data["reply_markup"]["inline_keyboard"] for b in row]
        self.assertEqual(urls, ["https://goodbuy.example/ru/map/?floor=1", "https://goodbuy.example/ru/map/?floor=2"])

    def test_language_button_offers_both_languages(self):
        data = self.ask(replies.LANGUAGE)
        labels = [b["text"] for row in data["reply_markup"]["keyboard"] for b in row]
        self.assertEqual(labels, list(replies.LANGUAGE_BUTTONS))

    def test_choice_is_remembered_over_telegram_language(self):
        data = self.ask("🇷🇺 Русский", language_code="uz")
        self.assertIn("Здравствуйте", data["text"])
        self.assertEqual(BotChat.objects.get(chat_id=42).language, "ru")
        result = self.ask("obuv", language_code="uz")
        self.assertIn("2 магазина", result["text"])
        urls = [b["web_app"]["url"] for row in result["reply_markup"]["inline_keyboard"] for b in row]
        self.assertIn("https://goodbuy.example/ru/stores/nova-shoes/", urls)
        self.ask("🇺🇿 O'zbekcha", language_code="ru")
        self.assertIn("Assalomu alaykum", self.ask("/start", language_code="ru")["text"])

    def test_only_chat_id_and_language_are_stored(self):
        self.ask("🇷🇺 Русский")
        self.assertEqual([f.name for f in BotChat._meta.get_fields()], ["id", "chat_id", "language", "updated_at"])
