"""Promotions (PRD F7): an expired promotion must never be shown; demo data must be valid."""
import io
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.management import call_command
from django.test import TestCase

from promos import demo
from promos.models import Promotion
from stores.models import Store

TZ = ZoneInfo("Asia/Tashkent")
NOW = datetime(2026, 12, 20, 12, 0, tzinfo=TZ)  # a fixed "today", so tests don't break when the demo dates pass


def make(store=None, start=-1, end=1, **kw):
    """A promotion running from NOW+start days to NOW+end days."""
    return Promotion.objects.create(store=store, title_uz=kw.pop("title", "Test"),
                                    starts_at=NOW + timedelta(days=start), ends_at=NOW + timedelta(days=end), **kw)


class CurrentTests(TestCase):
    fixtures = ["demo"]

    def setUp(self):
        self.nova = Store.objects.get(slug="nova-shoes")

    def test_running_promotion_is_shown(self):
        p = make(self.nova)
        self.assertIn(p, Promotion.objects.current(NOW))

    def test_expired_promotion_is_hidden(self):
        p = make(self.nova, start=-10, end=-1)
        self.assertNotIn(p, Promotion.objects.current(NOW))

    def test_future_promotion_is_hidden(self):
        p = make(self.nova, start=1, end=10)
        self.assertNotIn(p, Promotion.objects.current(NOW))

    def test_boundaries_are_inclusive(self):
        """Shown at the exact start and end second, hidden one second after the end."""
        p = make(self.nova)
        self.assertIn(p, Promotion.objects.current(p.starts_at))
        self.assertIn(p, Promotion.objects.current(p.ends_at))
        self.assertNotIn(p, Promotion.objects.current(p.ends_at + timedelta(seconds=1)))

    def test_promotion_of_a_hidden_store_is_hidden(self):
        p = make(self.nova)
        Store.objects.filter(pk=self.nova.pk).update(is_active=False)
        self.assertNotIn(p, Promotion.objects.current(NOW))

    def test_mall_wide_promotion_is_shown(self):
        p = make(None)
        self.assertTrue(p.is_mall_wide)
        self.assertIn(p, Promotion.objects.current(NOW))

    def test_end_before_start_is_rejected(self):
        p = Promotion(title_uz="X", starts_at=NOW, ends_at=NOW - timedelta(hours=1))
        with self.assertRaises(ValidationError):
            p.full_clean()

    def test_photo_falls_back_to_the_store_category(self):
        self.assertEqual(make(self.nova).photo_url, "/static/img/cat/oyoq-kiyim.webp")
        self.assertIsNone(make(None).photo_url)  # mall-wide, no image: the template shows an icon


class DemoPromotionTests(TestCase):
    fixtures = ["demo"]

    def test_every_demo_promotion_is_created_and_valid(self):
        self.assertEqual(demo.load(), len(demo.PROMOTIONS))  # every store slug exists
        for p in Promotion.objects.all():
            p.full_clean()

    def test_demo_has_running_and_ended_promotions(self):
        demo.load()
        self.assertEqual(Promotion.objects.current(NOW).count(), 5)
        self.assertEqual(Promotion.objects.filter(ends_at__lt=NOW).count(), 1)  # shows the admin the "ended" state


class SeedPromotionTests(TestCase):
    fixtures = ["demo"]  # like the live database: stores already there (0.1.0), no promotions yet

    def test_loads_promotions_when_stores_already_exist(self):
        call_command("seed_demo", stdout=io.StringIO())
        self.assertEqual(Promotion.objects.count(), len(demo.PROMOTIONS))
        self.assertEqual(Store.objects.count(), 14)  # stores untouched

    def test_does_not_overwrite_promotions_changed_by_admin(self):
        call_command("seed_demo", stdout=io.StringIO())
        Promotion.objects.filter(title_uz="Krossovkalarga −20%").update(title_uz="Changed by admin")
        call_command("seed_demo", stdout=io.StringIO())
        self.assertEqual(Promotion.objects.count(), len(demo.PROMOTIONS))
        self.assertTrue(Promotion.objects.filter(title_uz="Changed by admin").exists())


class PromotionAdminTests(TestCase):
    fixtures = ["demo"]

    def setUp(self):
        demo.load()
        admin = get_user_model().objects.create_superuser("admin", "admin@example.com", "test-only-pass")
        self.client.force_login(admin)

    def test_list_and_status_filters_open(self):
        for query in ["", "?holat=current", "?holat=future", "?holat=ended"]:
            self.assertEqual(self.client.get("/admin/promos/promotion/" + query).status_code, 200)

    def test_edit_page_opens(self):
        p = Promotion.objects.first()
        self.assertEqual(self.client.get(f"/admin/promos/promotion/{p.pk}/change/").status_code, 200)
