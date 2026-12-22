"""Promotion pages (PRD F7): an expired promotion is not shown on /promos/, the home page or the store card.

Dates here are relative to the real "now", because the views use the current time.
"""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from django.test import SimpleTestCase, TestCase
from django.utils import timezone

from promos.models import Promotion
from promos.templatetags.promos_tags import days_left, uzdate
from stores.models import Store

TZ = ZoneInfo("Asia/Tashkent")


def make(title, store=None, start=-1, end=5):
    now = timezone.now()
    return Promotion.objects.create(store=store, title_uz=title, conditions_uz=f"{title} shartlari",
                                    starts_at=now + timedelta(days=start), ends_at=now + timedelta(days=end))


class PromoPageTests(TestCase):
    fixtures = ["demo"]

    def setUp(self):
        self.nova = Store.objects.get(slug="nova-shoes")
        make("Running store promo", self.nova)
        make("Running mall promo")
        make("Expired promo", self.nova, start=-10, end=-1)
        make("Future promo", self.nova, start=2, end=9)

    def test_shows_only_running_promotions(self):
        html = self.client.get("/promos/").content.decode()
        self.assertIn("Running store promo", html)
        self.assertIn("Running mall promo", html)
        self.assertNotIn("Expired promo", html)
        self.assertNotIn("Future promo", html)

    def test_kind_filter(self):
        mall = self.client.get("/promos/?kind=mall").content.decode()
        self.assertIn("Running mall promo", mall)
        self.assertNotIn("Running store promo", mall)
        store = self.client.get("/promos/?kind=store").content.decode()
        self.assertIn("Running store promo", store)
        self.assertNotIn("Running mall promo", store)
        self.assertEqual(self.client.get("/promos/?kind=<script>").status_code, 200)  # unknown kind = all

    def test_store_promo_links_to_its_card(self):
        self.assertContains(self.client.get("/promos/"), 'href="/stores/nova-shoes/"')

    def test_empty_state(self):
        Promotion.objects.all().delete()
        self.assertContains(self.client.get("/promos/"), "Hozircha aksiya yo'q")

    def test_home_block_shows_running_only(self):
        html = self.client.get("/").content.decode()
        self.assertIn("Aksiyalar", html)
        self.assertIn('href="/promos/"', html)
        self.assertIn("Running store promo", html)
        self.assertNotIn("Expired promo", html)

    def test_home_block_hidden_without_promotions(self):
        Promotion.objects.all().delete()
        r = self.client.get("/")
        self.assertNotContains(r, "hot-promos")
        self.assertNotContains(r, 'class="pcards"')

    def test_home_shows_at_most_four_cards(self):
        for i in range(4):
            make(f"Extra {i}", self.nova)
        r = self.client.get("/")
        self.assertEqual(len(r.context["promo_cards"]), 4)
        # the same four cards twice: the phone row and the laptop grid (CSS shows one of them)
        self.assertEqual(r.content.decode().count('class="pcard"'), 8)

    def test_phone_sees_promotions_before_the_categories(self):
        html = self.client.get("/").content.decode()
        block = html.index('class="m-only hot-promos"')
        self.assertLess(block, html.index("Kategoriyalar"))
        self.assertIn('class="band"', html[block:])  # the mall band, without "wide"
        self.assertIn('class="pcards"', html[block:])

    def test_promos_page_shows_sticker_time_bar_and_days_left(self):
        make("Krossovkalarga −20%", self.nova, end=2)
        html = self.client.get("/promos/").content.decode()
        self.assertIn('class="sticker"', html)
        self.assertIn(">−20%<", html)
        self.assertIn('class="tbar"', html)
        self.assertIn('class="hot"', html)  # 2 days left: red
        self.assertIn("kun qoldi", html)

    def test_store_card_shows_its_own_running_promotion(self):
        other = make("Other store promo", Store.objects.get(slug="techpoint"))
        html = self.client.get("/stores/nova-shoes/").content.decode()
        self.assertIn("Running store promo", html)
        self.assertNotIn("Expired promo", html)
        self.assertNotIn(other.title_uz, html)
        self.assertNotIn("Running mall promo", html)

    def test_page_is_framed_by_telegram_only(self):
        self.assertIn("frame-ancestors", self.client.get("/promos/")["Content-Security-Policy"])


class DateFilterTests(SimpleTestCase):
    def test_uzdate(self):
        self.assertEqual(uzdate(datetime(2026, 12, 31, 23, 59, tzinfo=TZ)), "31-dek")
        self.assertEqual(uzdate(datetime(2027, 1, 7, tzinfo=TZ)), "7-yan")

    def test_full_month_for_the_gacha_suffix(self):
        """"7-yangacha" is wrong Uzbek; with a suffix the month is written in full: "7-yanvargacha"."""
        self.assertEqual(uzdate(datetime(2027, 1, 7, tzinfo=TZ), "full"), "7-yanvar")
        self.assertEqual(uzdate(datetime(2026, 12, 31, tzinfo=TZ), "full"), "31-dekabr")

    def test_home_line_uses_full_month(self):
        from django.template.loader import render_to_string
        p = Promotion(title_uz="X", starts_at=datetime(2027, 1, 1, tzinfo=TZ), ends_at=datetime(2027, 1, 7, tzinfo=TZ))
        p.pk = 1
        html = render_to_string("promos/_mini.html", {"p": p})
        self.assertIn("7-yanvargacha", html)
        self.assertNotIn("7-yangacha", html)

    def test_uzdate_uses_tashkent_time(self):
        """22:00 UTC on 31 Dec is already 1 Jan in Tashkent (UTC+5)."""
        self.assertEqual(uzdate(datetime(2026, 12, 31, 22, 0, tzinfo=ZoneInfo("UTC"))), "1-yan")

    def test_days_left(self):
        now = datetime(2026, 12, 20, 10, 0, tzinfo=TZ)
        self.assertEqual(days_left(datetime(2026, 12, 20, 23, 59, tzinfo=TZ), now), 0)
        self.assertEqual(days_left(datetime(2026, 12, 23, 0, 1, tzinfo=TZ), now), 3)


class DesignCTests(TestCase):
    """Laptop design C (2026-12-17): promotion band with a countdown, promotion cards, store photos, similar stores."""
    fixtures = ["demo"]

    def test_badge_only_from_a_percent_in_the_title(self):
        # the round sticker shows a number only when the admin wrote one; never an invented discount
        self.assertEqual(Promotion(title_uz="Krossovkalarga −20%").badge, "−20%")
        self.assertEqual(Promotion(title_uz="Hammasiga -15 %").badge, "−15%")
        self.assertIsNone(Promotion(title_uz="Yangi kolleksiya").badge)

    def test_progress_and_time_left(self):
        now = timezone.now()
        p = Promotion(starts_at=now - timedelta(days=1), ends_at=now + timedelta(days=3, hours=2, minutes=5))
        self.assertEqual(p.progress(now), 24)  # 1 day of 4 days 2 h 5 min
        self.assertEqual(p.time_left(now), (3, 2, 5))
        self.assertEqual(Promotion(starts_at=now - timedelta(days=2), ends_at=now - timedelta(days=1)).time_left(now),
                         (0, 0, 0))

    def test_home_band_is_the_mall_promo_and_cards_are_the_others(self):
        nova = Store.objects.get(slug="nova-shoes")
        mall = make("Yarmarka")
        shop = make("Nova −30%", nova)
        r = self.client.get("/")
        self.assertEqual(r.context["featured"], mall)
        self.assertEqual(r.context["promo_cards"], [shop])
        self.assertContains(r, 'class="band wide"')
        self.assertContains(r, "−30%")

    def test_no_band_without_a_mall_promo(self):
        make("Nova only", Store.objects.get(slug="nova-shoes"))
        r = self.client.get("/")
        self.assertIsNone(r.context["featured"])
        self.assertNotContains(r, 'class="band wide"')

    def test_store_page_similar_stores_exclude_itself_and_hidden_ones(self):
        nova = Store.objects.get(slug="nova-shoes")
        r = self.client.get(nova.get_absolute_url())
        similar = r.context["similar"]
        self.assertTrue(similar)
        self.assertNotIn(nova, similar)
        self.assertTrue(all(s.is_active for s in similar))
        self.assertLessEqual(len(similar), 4)
        self.assertEqual(similar[0].category_id, nova.category_id)

    def test_store_page_photo_strip_cover_then_gallery(self):
        # every demo store has 2 gallery photos in static/img/store/gallery/ (CREDITS.md)
        nova = Store.objects.get(slug="nova-shoes")
        r = self.client.get(nova.get_absolute_url())
        self.assertEqual(r.context["photos"], [nova.cover_url, "/static/img/store/gallery/nova-shoes-1.webp",
                                               "/static/img/store/gallery/nova-shoes-2.webp"])
        self.assertContains(r, 'class="strip"')

    def test_every_demo_store_has_its_gallery(self):
        from stores.views import _gallery
        for slug in Store.objects.values_list("slug", flat=True):
            self.assertEqual(len(_gallery(slug)), 2, slug)
