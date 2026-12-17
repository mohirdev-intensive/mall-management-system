"""Stage 3-2, PRD F16: many wrong passwords in a row block the admin login for a while."""
import time
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase

from goodbuy import adminlogin, ratelimit

LOGIN = "/admin/login/"
ATTACKER, ADMIN_HOME = "203.0.113.7", "198.51.100.20"


class AdminLoginLimitTests(TestCase):
    def setUp(self):
        cache.clear()
        get_user_model().objects.create_superuser("admin", "admin@example.com", "right-pass-123")

    def post(self, password, username="admin", ip=ATTACKER):
        return self.client.post(LOGIN, {"username": username, "password": password}, REMOTE_ADDR=ip)

    def fail(self, times, **kw):
        for _ in range(times):
            self.assertEqual(self.post("wrong", **kw).status_code, 200)  # the form again, with an error

    def test_sixth_try_is_blocked_even_with_the_right_password(self):
        """If the right password still worked, the attacker would learn which guess was right."""
        self.fail(adminlogin.PER_USER)
        response = self.post("right-pass-123")
        self.assertEqual(response.status_code, 429)
        self.assertContains(response, "Juda ko'p urinish", status_code=429)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_blocked_attacker_does_not_lock_out_the_admin(self):
        """Keyed on address + username: typing the admin's name 5 times blocks only the typist."""
        self.fail(adminlogin.PER_USER)
        response = self.post("right-pass-123", ip=ADMIN_HOME)
        self.assertEqual(response.status_code, 302)
        self.assertIn("_auth_user_id", self.client.session)

    def test_many_usernames_from_one_address_are_blocked(self):
        for i in range(adminlogin.PER_IP):
            self.assertEqual(self.post("wrong", username=f"user{i}").status_code, 200)
        self.assertEqual(self.post("wrong", username="someone-new").status_code, 429)

    def test_block_ends_after_the_window(self):
        self.fail(adminlogin.PER_USER)
        later = time.time() + adminlogin.WINDOW + 1
        with mock.patch("goodbuy.ratelimit.time.time", return_value=later):
            self.assertEqual(self.post("right-pass-123").status_code, 302)

    def test_right_password_clears_the_count(self):
        self.fail(adminlogin.PER_USER - 1)
        self.assertEqual(self.post("right-pass-123").status_code, 302)
        self.client.logout()
        self.fail(adminlogin.PER_USER - 1)  # would be 8 failures without the reset
        self.assertEqual(self.post("right-pass-123").status_code, 302)

    def test_opening_the_login_page_is_not_counted(self):
        for _ in range(adminlogin.PER_USER + 1):
            self.assertEqual(self.client.get(LOGIN, REMOTE_ADDR=ATTACKER).status_code, 200)
        self.assertEqual(self.post("right-pass-123").status_code, 302)

    def test_username_case_does_not_give_new_tries(self):
        for name in ["admin", "Admin", "ADMIN", " admin", "aDmin"]:
            self.assertEqual(self.post("wrong", username=name).status_code, 200)
        self.assertEqual(self.post("wrong", username="admin").status_code, 429)

    def test_lookalike_letters_do_not_give_new_tries(self):
        """Review finding: Django turns fullwidth "ａdmin" into "admin" (NFKC); our key must do the same."""
        for _ in range(adminlogin.PER_USER):
            self.assertEqual(self.post("wrong", username="ａdmin").status_code, 200)
        self.assertEqual(self.post("wrong", username="ａdmin").status_code, 429)
        self.assertEqual(self.post("right-pass-123", username="admin").status_code, 429)

    def test_block_is_logged_without_the_password(self):
        self.fail(adminlogin.PER_USER)
        with self.assertLogs("goodbuy.adminlogin", "WARNING") as logs:
            self.post("secret-guess-42")
        self.assertIn(ATTACKER, logs.output[0])
        self.assertNotIn("secret-guess-42", logs.output[0])


class CacheSizeTests(TestCase):
    def test_counters_are_not_culled_at_300_entries(self):
        """Review finding: DatabaseCache deletes a third of its rows past MAX_ENTRIES (default 300)."""
        self.assertGreaterEqual(cache._max_entries, 100_000)


class WindowTests(TestCase):
    """Regression: cache.incr() reset the timeout to 300 s, so a 15 min window shrank to 5 min after the last hit."""

    def setUp(self):
        cache.clear()

    def test_count_survives_past_five_minutes_inside_the_window(self):
        now = time.time()
        with mock.patch("goodbuy.ratelimit.time.time", return_value=now):
            ratelimit.hit("t", "k", 2, 900)
            ratelimit.hit("t", "k", 2, 900)
        with mock.patch("goodbuy.ratelimit.time.time", return_value=now + 400):
            self.assertTrue(ratelimit.is_blocked("t", "k", 2))
            self.assertFalse(ratelimit.hit("t", "k", 2, 900))

    def test_window_does_not_slide(self):
        """Fixed window: hits late in the window do not push its end further."""
        now = time.time()
        with mock.patch("goodbuy.ratelimit.time.time", return_value=now):
            ratelimit.hit("t", "k", 1, 60)
        with mock.patch("goodbuy.ratelimit.time.time", return_value=now + 59):
            self.assertFalse(ratelimit.hit("t", "k", 1, 60))
        with mock.patch("goodbuy.ratelimit.time.time", return_value=now + 61):
            self.assertTrue(ratelimit.hit("t", "k", 1, 60))
