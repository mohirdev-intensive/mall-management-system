"""ensure_admin: the first admin on Render, where the free plan has no Shell for createsuperuser."""
import io
import os
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase

User = get_user_model()
GOOD = "Kuchli-Parol-2026!"


def run(**env):
    clean = {k: v for k, v in os.environ.items() if not k.startswith("DJANGO_SUPERUSER_")}
    out = io.StringIO()
    with mock.patch.dict(os.environ, {**clean, **env}, clear=True):
        call_command("ensure_admin", stdout=out)
    return out.getvalue()


class EnsureAdminTests(TestCase):
    def test_creates_a_superuser_that_can_log_in(self):
        out = run(DJANGO_SUPERUSER_USERNAME="mall-admin", DJANGO_SUPERUSER_PASSWORD=GOOD)
        user = User.objects.get(username="mall-admin")
        self.assertTrue(user.is_superuser and user.is_staff)
        self.assertTrue(self.client.login(username="mall-admin", password=GOOD))
        self.assertNotIn(GOOD, out)  # the password never reaches the build log

    def test_without_variables_nothing_happens(self):
        self.assertIn("skipped", run())
        self.assertFalse(User.objects.exists())

    def test_existing_admin_keeps_its_password(self):
        """A password left on Render must not undo a password the admin changed later."""
        User.objects.create_superuser("mall-admin", "", "Changed-Later-2026!")
        run(DJANGO_SUPERUSER_USERNAME="mall-admin", DJANGO_SUPERUSER_PASSWORD=GOOD)
        self.assertTrue(self.client.login(username="mall-admin", password="Changed-Later-2026!"))

    def test_weak_password_stops_the_build(self):
        with self.assertRaises(CommandError) as ctx:
            run(DJANGO_SUPERUSER_USERNAME="mall-admin", DJANGO_SUPERUSER_PASSWORD="12345678")
        self.assertNotIn("12345678", str(ctx.exception))
        self.assertFalse(User.objects.exists())

    def test_password_removed_after_the_first_login_does_not_stop_the_build(self):
        """docs/DEPLOY.md tells the developer to delete only the password; this broke the deploys of 2026-12-19/20."""
        User.objects.create_superuser("mall-admin", "", GOOD)
        self.assertIn("exists, nothing changed", run(DJANGO_SUPERUSER_USERNAME="mall-admin"))
        self.assertTrue(self.client.login(username="mall-admin", password=GOOD))

    def test_only_one_of_the_two_is_an_error_while_there_is_no_such_admin(self):
        for env in ({"DJANGO_SUPERUSER_USERNAME": "mall-admin"}, {"DJANGO_SUPERUSER_PASSWORD": GOOD}):
            with self.assertRaises(CommandError) as ctx:
                run(**env)
            self.assertNotIn(GOOD, str(ctx.exception))
        self.assertFalse(User.objects.exists())

    def test_a_renamed_admin_is_not_created_again_and_does_not_stop_the_build(self):
        """Independent review 2026-12-20: the variables on Render still name the old username."""
        User.objects.create_superuser("new-name", "", "Changed-Later-2026!")
        for env in ({"DJANGO_SUPERUSER_USERNAME": "mall-admin"},
                    {"DJANGO_SUPERUSER_USERNAME": "mall-admin", "DJANGO_SUPERUSER_PASSWORD": GOOD}):
            self.assertIn("another superuser exists", run(**env))
        self.assertEqual(User.objects.count(), 1)

    def test_recover_creates_a_second_admin_when_the_password_is_forgotten(self):
        User.objects.create_superuser("mall-admin", "", "Forgotten-2026!")
        run(DJANGO_SUPERUSER_USERNAME="rescue", DJANGO_SUPERUSER_PASSWORD=GOOD, DJANGO_SUPERUSER_RECOVER="1")
        self.assertTrue(self.client.login(username="rescue", password=GOOD))
