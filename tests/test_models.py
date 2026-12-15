import io
import re
from datetime import datetime
from unittest import skipUnless

from django.core.exceptions import ValidationError
from django.core.management import call_command
from django.db import connection
from django.test import TestCase

from stores.models import Category, Floor, Store

CYRILLIC = re.compile("[а-яА-ЯёЁўқғҳЎҚҒҲ]")


class DemoDataTests(TestCase):
    """The demo mall (stores/fixtures/demo.json) is what the client sees; it must be complete and safe."""
    fixtures = ["demo"]

    def test_counts_match_the_prd(self):
        self.assertEqual(Floor.objects.count(), 2)
        self.assertEqual(Category.objects.count(), 8)
        self.assertEqual(Store.objects.active().count(), 14)  # PRD: 10–15 stores

    def test_every_store_passes_validation(self):
        for store in Store.objects.all():
            store.full_clean()

    def test_zone_belongs_to_the_stores_floor(self):
        """f2-b3 must be on floor 2, otherwise "show on map" opens the wrong floor."""
        for store in Store.objects.select_related("floor"):
            self.assertTrue(store.zone_id.startswith(f"f{store.floor.number}-"), store.slug)

    def test_demo_contacts_reach_no_real_person(self):
        for store in Store.objects.all():
            self.assertIn(" 000 ", store.phone, store.slug)
            self.assertEqual(store.telegram, "GoodBuyMallBot", store.slug)

    def test_store_texts_are_latin(self):
        """Uzbek Cyrillic is derived from Latin, never stored (ARCHITECTURE.md §3)."""
        for s in Store.objects.all():
            self.assertIsNone(CYRILLIC.search(" ".join([s.name, s.description_uz, s.sells])), s.slug)

    def test_open_status_uses_store_hours(self):
        cafe = Store.objects.get(slug="kofe-burchak")  # 09:00–23:30
        self.assertTrue(cafe.is_open(datetime(2026, 12, 16, 23, 29)))
        self.assertFalse(cafe.is_open(datetime(2026, 12, 16, 23, 31)))

    def test_synonyms_are_split(self):
        shoes = Category.objects.get(slug="oyoq-kiyim")
        self.assertIn("obuv", shoes.synonym_list())
        self.assertIn("обувь", shoes.synonym_list())


class ValidatorTests(TestCase):
    fixtures = ["demo"]

    def _store(self, **changes):
        store = Store.objects.get(slug="nova-shoes")
        for k, v in changes.items():
            setattr(store, k, v)
        return store

    def test_bad_zone_id_rejected(self):
        with self.assertRaises(ValidationError):
            self._store(zone_id="A12").full_clean()

    def test_telegram_with_at_sign_rejected(self):
        with self.assertRaises(ValidationError):
            self._store(telegram="@nova_shoes").full_clean()

    def test_bad_phone_rejected(self):
        with self.assertRaises(ValidationError):
            self._store(phone="call me").full_clean()


@skipUnless(connection.vendor == "postgresql", "pg_trgm exists only in PostgreSQL")
class TrigramTests(TestCase):
    fixtures = ["demo"]

    def test_pg_trgm_finds_a_misspelled_name(self):
        """The migration installs pg_trgm; "nova shos" (typo) still finds Nova Shoes."""
        found = Store.objects.filter(name__trigram_similar="nova shos")
        self.assertEqual([s.slug for s in found], ["nova-shoes"])


class SeedDemoTests(TestCase):
    """build.sh runs seed_demo on every deploy: it must fill an empty database and never touch a filled one."""

    def test_loads_into_empty_database(self):
        call_command("seed_demo", stdout=io.StringIO())
        self.assertEqual(Store.objects.count(), 14)

    def test_does_not_overwrite_existing_data(self):
        call_command("seed_demo", stdout=io.StringIO())
        Store.objects.filter(slug="nova-shoes").update(name="Changed by admin")
        call_command("seed_demo", stdout=io.StringIO())
        self.assertEqual(Store.objects.get(slug="nova-shoes").name, "Changed by admin")
