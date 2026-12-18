"""Stage 3-3, PRD F14: every admin change is in the audit log (who, when, what), and the log cannot be rewritten."""
from django.contrib.admin.models import ADDITION, CHANGE, DELETION, LogEntry
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.test import TestCase

from promos.models import Promotion
from stores.models import Store

User = get_user_model()
AUDIT = "/admin/admin/logentry/"


class AuditLogTests(TestCase):
    fixtures = ["demo"]

    def setUp(self):
        self.admin = User.objects.create_superuser("admin", "admin@example.com", "test-only-pass")
        self.client.force_login(self.admin)

    def change_store(self, **changes):
        store = Store.objects.get(slug="nova-shoes")
        data = {
            "slug": store.slug, "name": store.name, "floor": store.floor_id, "category": store.category_id,
            "zone_id": store.zone_id, "opens_at": "10:00", "closes_at": "22:00", "is_active": "on",
            "phone": store.phone, "telegram": store.telegram, "description_uz": store.description_uz,
            "description_ru": store.description_ru, "sells": store.sells, "sells_ru": store.sells_ru,
        }
        data.update(changes)
        response = self.client.post(f"/admin/stores/store/{store.pk}/change/", data)
        self.assertEqual(response.status_code, 302)  # 200 would be the form back with errors
        return store

    def test_change_is_logged_with_who_and_what(self):
        store = self.change_store(name="Nova Shoes Plus")
        entry = LogEntry.objects.get(object_id=str(store.pk), action_flag=CHANGE)
        self.assertEqual(entry.user, self.admin)
        self.assertEqual(entry.object_repr, "Nova Shoes Plus")
        self.assertIn('"fields": ["Name"]', entry.change_message)  # which field changed, and only that one

    def test_add_and_delete_are_logged(self):
        self.client.post("/admin/promos/promotion/add/", {
            "title_uz": "Audit test", "starts_at_0": "2026-12-01", "starts_at_1": "00:00:00",
            "ends_at_0": "2026-12-31", "ends_at_1": "23:59:59",
        })
        promo = Promotion.objects.get(title_uz="Audit test")
        self.client.post(f"/admin/promos/promotion/{promo.pk}/delete/", {"post": "yes"})
        flags = set(LogEntry.objects.filter(object_id=str(promo.pk)).values_list("action_flag", flat=True))
        self.assertEqual(flags, {ADDITION, DELETION})

    def test_audit_page_lists_the_change(self):
        self.change_store(name="Nova Shoes Plus")
        response = self.client.get(AUDIT)
        self.assertContains(response, "Nova Shoes Plus")
        self.assertContains(response, "O&#x27;zgartirildi")

    def test_deleted_object_keeps_its_name_without_a_broken_link(self):
        store = self.change_store(name="Nova Shoes Plus")
        LogEntry.objects.filter(object_id=str(store.pk)).update(action_flag=DELETION)
        table = self.client.get(AUDIT).content.decode().split('id="result_list"')[1]  # not the "saved" message
        self.assertIn("Nova Shoes Plus", table)
        self.assertNotIn(f'/admin/stores/store/{store.pk}/change/">Nova Shoes Plus', table)

    def test_history_cannot_be_added_changed_or_deleted(self):
        """Even a superuser cannot rewrite the log: a record its subject can edit proves nothing."""
        self.change_store(name="Nova Shoes Plus")
        entry = LogEntry.objects.latest("action_time")
        self.assertEqual(self.client.get(AUDIT + "add/").status_code, 403)
        self.assertEqual(self.client.post(f"{AUDIT}{entry.pk}/delete/", {"post": "yes"}).status_code, 403)
        self.client.post(f"{AUDIT}{entry.pk}/change/", {"object_repr": "rewritten"})
        entry.refresh_from_db()
        self.assertEqual(entry.object_repr, "Nova Shoes Plus")
        self.assertNotContains(self.client.get(AUDIT), 'name="action"')  # no bulk "delete selected"

    def test_staff_without_permission_does_not_see_the_log(self):
        clerk = User.objects.create_user("clerk", password="test-only-pass", is_staff=True)
        clerk.user_permissions.add(Permission.objects.get(codename="change_store"))
        self.client.force_login(clerk)
        self.assertEqual(self.client.get(AUDIT).status_code, 403)
