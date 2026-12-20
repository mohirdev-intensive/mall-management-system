from datetime import datetime, time
from zoneinfo import ZoneInfo

from django.conf import settings
from django.test import SimpleTestCase, TestCase

from django.contrib.staticfiles import finders

from stores.hours import is_open
from stores.models import CATEGORY_PHOTOS, Category, Store

TASHKENT = ZoneInfo("Asia/Tashkent")


def at(hour, minute):
    return datetime(2026, 12, 17, hour, minute, tzinfo=TASHKENT)


class HealthTests(SimpleTestCase):
    """The platform and our deploy check rely on /health/ answering 200 with the version."""

    def test_health_returns_ok_and_version(self):
        response = self.client.get("/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok", "version": settings.APP_VERSION})

    def test_health_rejects_post(self):
        self.assertEqual(self.client.post("/health/").status_code, 405)


class HomeTests(TestCase):  # the home page reads categories from the database
    fixtures = ["demo"]

    def test_home_shows_brand_and_hours(self):
        response = self.client.get("/")
        self.assertContains(response, "GoodBuy")
        self.assertContains(response, "10:00–22:00")

    def test_home_has_banner_without_svg_text(self):
        """The banner is drawn with shapes only: <text> would depend on fonts the phone may not have."""
        html = self.client.get("/").content.decode()
        start = html.index('<svg class="gbb1"')
        banner = html[start:html.index("</svg>", start)]
        self.assertNotIn("<text", banner)
        self.assertIn("prefers-reduced-motion", banner)  # animation stops for people who turned motion off
        self.assertIn("Bir joyda — hammasi", html)

    def test_home_can_be_framed_only_by_telegram(self):
        """Telegram Web shows the Mini App in an iframe; other sites must not frame it (clickjacking)."""
        response = self.client.get("/")
        self.assertNotIn("X-Frame-Options", response.headers)
        self.assertIn("frame-ancestors 'self' https://web.telegram.org", response["Content-Security-Policy"])


class OpeningHoursTests(SimpleTestCase):
    """'Hozir ochiq/yopiq' must flip exactly at opening and closing time."""

    def test_normal_day(self):
        opens, closes = time(10, 0), time(22, 0)
        self.assertFalse(is_open(opens, closes, at(9, 59)))
        self.assertTrue(is_open(opens, closes, at(10, 0)))
        self.assertTrue(is_open(opens, closes, at(21, 59)))
        self.assertFalse(is_open(opens, closes, at(22, 0)))

    def test_hours_past_midnight(self):
        opens, closes = time(10, 0), time(2, 0)
        self.assertTrue(is_open(opens, closes, at(23, 30)))
        self.assertTrue(is_open(opens, closes, at(1, 59)))
        self.assertFalse(is_open(opens, closes, at(2, 0)))


class HomePhotoTests(TestCase):
    """Stage 1b-7: categories on the home page (TZ: 2–3 taps to a store) and demo photos."""
    fixtures = ["demo"]

    def test_every_category_links_to_its_filtered_catalog(self):
        html = self.client.get("/").content.decode()
        for slug in Category.objects.values_list("slug", flat=True):
            self.assertIn(f'href="/stores/?category={slug}"', html)

    def test_hero_photo_loads_first_and_other_photos_lazily(self):
        """The hero is the first-screen image (LCP): never lazy; the photos below the fold are."""
        html = self.client.get("/").content.decode()
        hero = html[html.index('<section class="hero hero-photo"'):html.index("</section>")]
        self.assertIn('fetchpriority="high"', hero)
        self.assertNotIn('loading="lazy"', hero)
        self.assertIn('rel="preload" as="image"', html)
        self.assertIn('mall-night-720.webp" width="720" height="450" loading="lazy"', html)

    def test_every_photo_file_exists(self):
        """A category in CATEGORY_PHOTOS without a file would show a broken image."""
        for slug in CATEGORY_PHOTOS:
            self.assertIsNotNone(finders.find(f"img/cat/{slug}.webp"), slug)
        for name in ("hero-inside-720", "hero-inside-1280", "mall-night-720"):
            self.assertIsNotNone(finders.find(f"img/photos/{name}.webp"), name)

    def test_new_category_without_photo_falls_back_to_icon(self):
        Category.objects.create(slug="yangi", name_uz="Yangi bo'lim", icon=Category.objects.first().icon, order=99)
        self.assertIsNone(Category.objects.get(slug="yangi").photo)
        html = self.client.get("/").content.decode()
        tile = html[html.index('href="/stores/?category=yangi"'):]
        tile = tile[:tile.index("</a>")]
        self.assertIn('class="cat-ic"', tile)
        self.assertNotIn("<img", tile)

    def test_store_card_uses_category_photo(self):
        store = Store.objects.select_related("category").get(slug="nova-shoes")
        html = self.client.get(f"/stores/{store.slug}/").content.decode()
        self.assertIn(f"img/cat/{store.category.slug}.webp", html)


class StorePhotoTests(TestCase):
    """Two stores of one category must not show the same picture (developer, 2026-12-16)."""
    fixtures = ["demo"]

    def test_stores_of_one_category_have_different_covers(self):
        by_category = {}
        for s in Store.objects.select_related("category"):
            by_category.setdefault(s.category.slug, []).append(s.cover_url)
        for slug, covers in by_category.items():
            self.assertEqual(len(covers), len(set(covers)), f"{slug}: {covers}")

    def test_every_store_cover_file_exists(self):
        for s in Store.objects.select_related("category"):
            self.assertIsNotNone(s.cover_url, s.slug)
            self.assertTrue(finders.find(s.cover_url.removeprefix("/static/")), s.cover_url)

    def test_card_uses_the_store_photo(self):
        self.assertContains(self.client.get("/stores/sport-step/"), "img/store/sport-step")
        self.assertContains(self.client.get("/stores/nova-shoes/"), "img/cat/oyoq-kiyim")

    def test_own_photo_wins_over_category_photo(self):
        s = Store.objects.get(slug="nova-shoes")
        self.assertEqual(s.cover_url, "/static/img/cat/oyoq-kiyim.webp")
        s.photo = "img/store/sport-step.webp"
        self.assertEqual(s.cover_url, "/static/img/store/sport-step.webp")


class HeadRequestTests(TestCase):
    """Uptime monitors and link checkers often send HEAD instead of GET; it must not look like an outage (405).
    Found in the 2-7 live check (2026-12-17): HEAD /health/ answered 405."""
    fixtures = ["demo"]

    def test_head_is_allowed_on_public_pages(self):
        for path in ["/health/", "/", "/ru/", "/stores/", "/stores/nova-shoes/", "/map/", "/promos/", "/robots.txt"]:
            with self.subTest(path=path):
                self.assertEqual(self.client.head(path).status_code, 200)

    def test_post_is_still_rejected(self):
        self.assertEqual(self.client.post("/").status_code, 405)
