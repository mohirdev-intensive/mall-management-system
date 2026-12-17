"""Stage 3-1: the admin (PRD F11, F12).

F12: only staff get in. F11: a store the admin saves sits in a real zone of its own floor and shows on the site at once.
"""
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase

from stores.admin import StoreAdminForm, zone_choices
from stores.models import Category, Floor, Store

User = get_user_model()


class AdminAccessTests(TestCase):
    """F12: without a staff account nobody reads or changes mall data."""

    def test_anonymous_is_sent_to_login(self):
        for url in ["/admin/", "/admin/stores/store/", "/admin/promos/promotion/"]:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302, url)
            self.assertIn("/admin/login/", response["Location"], url)

    def test_logged_in_non_staff_is_sent_to_login(self):
        """A Django user who is not staff (e.g. made by mistake) must not see the admin either."""
        self.client.force_login(User.objects.create_user("visitor", password="test-only-pass"))
        response = self.client.get("/admin/stores/store/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response["Location"])

    def test_wrong_password_does_not_sign_in(self):
        User.objects.create_superuser("admin", "admin@example.com", "test-only-pass")
        response = self.client.post("/admin/login/?next=/admin/", {"username": "admin", "password": "wrong"})
        self.assertEqual(response.status_code, 200)  # the form again, with an error
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_staff_sees_the_uzbek_admin(self):
        self.client.force_login(User.objects.create_superuser("admin", "admin@example.com", "test-only-pass"))
        response = self.client.get("/admin/")
        self.assertContains(response, "GoodBuy boshqaruvi")


class StoreZoneTests(TestCase):
    """F11: zone_id is where the plan SVG and the database meet; a wrong one breaks "show on map"."""
    fixtures = ["demo"]

    def setUp(self):
        self.store = Store.objects.get(slug="nova-shoes")
        self.other_floor = Floor.objects.exclude(pk=self.store.floor_id).get()

    def test_zone_from_another_floor_is_refused(self):
        self.store.floor = self.other_floor
        with self.assertRaises(ValidationError) as ctx:
            self.store.full_clean()
        self.assertIn("zone_id", ctx.exception.message_dict)

    def test_zone_missing_on_the_plan_is_refused(self):
        self.store.zone_id = f"f{self.store.floor.number}-zz9"  # right format, no such rect
        with self.assertRaises(ValidationError) as ctx:
            self.store.full_clean()
        self.assertIn("zone_id", ctx.exception.message_dict)

    def test_missing_plan_file_is_reported_on_the_floor(self):
        Floor.objects.filter(pk=self.store.floor_id).update(svg="floors/no-such-floor.svg")
        self.store.refresh_from_db()
        with self.assertRaises(ValidationError) as ctx:
            self.store.full_clean()
        self.assertIn("floor", ctx.exception.message_dict)

    def test_choices_offer_free_zones_and_the_stores_own(self):
        offered = {z for _, group in zone_choices(self.store.zone_id)[1:] for z, _ in group}
        self.assertEqual(offered, {self.store.zone_id, "f1-a8", "f2-b8"})  # the demo plan's two free units

    def test_new_store_gets_only_free_zones(self):
        offered = {z for _, group in zone_choices()[1:] for z, _ in group}
        self.assertEqual(offered, {"f1-a8", "f2-b8"})


class AddStoreTests(TestCase):
    """F11 end to end: the admin adds a store into a free zone and the catalog shows it on the next request."""
    fixtures = ["demo"]

    def setUp(self):
        self.client.force_login(User.objects.create_superuser("admin", "admin@example.com", "test-only-pass"))
        self.zone, self.floor = "f1-a8", Floor.objects.get(number=1)  # a free unit of the demo plan

    def form_data(self, **changes):
        data = {
            "slug": "yangi-dokon", "name": "Yangi Butik", "floor": self.floor.pk,
            "category": Category.objects.first().pk, "zone_id": self.zone,
            "opens_at": "10:00", "closes_at": "22:00", "is_active": "on",
        }
        data.update(changes)
        return data

    def test_new_store_appears_in_the_catalog(self):
        response = self.client.post("/admin/stores/store/add/", self.form_data())
        self.assertEqual(response.status_code, 302)  # 200 would mean the form came back with errors
        self.assertEqual(Store.objects.get(slug="yangi-dokon").zone_id, self.zone)
        self.assertContains(self.client.get("/stores/?q=yangi"), "Yangi Butik")

    def test_taken_zone_is_not_offered(self):
        taken = Store.objects.first().zone_id
        form = StoreAdminForm(data=self.form_data(zone_id=taken))
        self.assertFalse(form.is_valid())
        self.assertIn("zone_id", form.errors)

    def test_free_zone_on_the_wrong_floor_is_refused(self):
        other = Floor.objects.exclude(pk=self.floor.pk).get()
        form = StoreAdminForm(data=self.form_data(floor=other.pk))
        self.assertFalse(form.is_valid())
        self.assertIn("zone_id", form.errors)

    def test_other_fields_still_validate(self):
        """The custom form only replaces zone_id; the model's own checks still run."""
        form = StoreAdminForm(data=self.form_data(opens_at="25:00", phone="call me"))
        self.assertFalse(form.is_valid())
        self.assertEqual(set(form.errors), {"opens_at", "phone"})
