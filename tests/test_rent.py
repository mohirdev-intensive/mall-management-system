"""F18 (developer, 2026-12-20): a "for rent" section on the site and in the bot: free units and contacts."""
from unittest import mock

from django.test import TestCase, override_settings

from bot.replies import reply_to
from stores.mall import MALL
from stores.models import Store
from stores.rent import free_units


def ask(text, lang="uz"):
    return reply_to({"message": {"text": text, "chat": {"id": 42, "type": "private"}, "from": {"language_code": lang}}})


def take_every_unit():
    """Put a (hidden) store into every free unit."""
    sample = Store.objects.first()
    for n, unit in enumerate(free_units()):
        Store.objects.create(slug=f"new-{n}", name=f"New {n}", category=sample.category, floor=unit.floor,
                             zone_id=unit.id, opens_at=sample.opens_at, closes_at=sample.closes_at, is_active=False)


class FreeUnitTests(TestCase):
    fixtures = ["demo"]

    def test_only_units_without_a_store(self):
        self.assertEqual([(u.floor.number, u.code) for u in free_units()], [(1, "A8"), (2, "B8")])

    def test_a_hidden_store_keeps_its_unit_and_a_deleted_one_gives_it_back(self):
        Store.objects.filter(zone_id="f1-a1").update(is_active=False)
        self.assertNotIn("f1-a1", [u.id for u in free_units()])
        Store.objects.filter(zone_id="f1-a1").delete()
        self.assertIn("f1-a1", [u.id for u in free_units()])


class RentPageTests(TestCase):
    fixtures = ["demo"]

    def test_units_and_contacts_in_both_languages(self):
        uz, ru = (self.client.get(p).content.decode() for p in ("/rent/", "/ru/rent/"))
        for text in ("A8-joy", "B8-joy", 'href="/map/?unit=f1-a8"', 'href="tel:+998710000000"'):
            self.assertIn(text, uz)
        for text in ("Место A8", "Свободные места", 'href="/ru/map/?unit=f2-b8"'):
            self.assertIn(text, ru)

    def test_no_free_units_still_shows_the_contacts(self):
        take_every_unit()
        html = self.client.get("/rent/").content.decode()
        self.assertIn("Hozircha bo'sh joy yo'q", html.replace("&#x27;", "'"))
        self.assertIn('href="tel:', html)

    def test_telegram_button_only_when_the_username_is_set(self):
        with mock.patch.dict(MALL, admin_telegram=""):
            self.assertNotIn("data-tg-link", self.client.get("/rent/").content.decode())
        with mock.patch.dict(MALL, admin_telegram="demo_admin"):
            self.assertContains(self.client.get("/rent/"), 'href="https://t.me/demo_admin" data-tg-link')

    def test_people_can_find_it(self):
        self.assertGreaterEqual(self.client.get("/").content.decode().count('href="/rent/"'), 2)  # menu and phone card
        self.assertIn("/rent/</loc>", self.client.get("/sitemap.xml").content.decode())


class UnitOnMapTests(TestCase):
    fixtures = ["demo"]

    def test_the_unit_is_red_on_its_floor_with_the_way_to_it(self):
        html = self.client.get("/map/", {"unit": "f2-b8"}).content.decode()
        self.assertIn('data-floor="2"', html)
        self.assertEqual(html.count('class="vacant hit"'), 1)
        self.assertIn("<li>B8-joy</li>", html)

    def test_a_free_unit_on_the_map_links_to_the_rent_page(self):
        self.assertContains(self.client.get("/map/"), 'href="/rent/#f1-a8" class="vacant"')

    def test_taken_unknown_or_other_floor_is_not_marked(self):
        for params in ({"unit": "f1-a1"}, {"unit": "<b>"}, {"unit": "f2-b8", "floor": "1"}):
            response = self.client.get("/map/", params)
            self.assertEqual(response.status_code, 200)
            self.assertNotIn("vacant hit", response.content.decode(), params)


@override_settings(SITE_URL="https://goodbuy.example")
class BotRentTests(TestCase):
    fixtures = ["demo"]

    def test_button_lists_units_and_contacts(self):
        with mock.patch.dict(MALL, admin_telegram=""):
            data = ask("🏢 Ijara")
        for text in ("A8-joy", "B8-joy", MALL["phone"]):
            self.assertIn(text, data["text"])
        urls = [b["web_app"]["url"] for row in data["reply_markup"]["inline_keyboard"] for b in row]
        self.assertEqual(urls, [f"https://goodbuy.example/{p}" for p in ("map/?unit=f1-a8", "map/?unit=f2-b8", "rent/")])

    def test_russian(self):
        data = ask("🏢 Аренда", "ru")
        self.assertIn("Место A8", data["text"])
        self.assertIn("/ru/rent/", data["reply_markup"]["inline_keyboard"][-1][0]["web_app"]["url"])

    def test_telegram_contact_when_set_and_no_units(self):
        take_every_unit()
        with mock.patch.dict(MALL, admin_telegram="demo_admin"):
            data = ask("🏢 Ijara")
        self.assertIn("bo'sh joy yo'q", data["text"])
        self.assertEqual(data["reply_markup"]["inline_keyboard"][0][0]["url"], "https://t.me/demo_admin")
