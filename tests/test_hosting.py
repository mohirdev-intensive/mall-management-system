from django.test import SimpleTestCase

from goodbuy.hosting import allowed_hosts, site_url


class RenderHostTests(SimpleTestCase):
    """On Render we set no host names by hand: Django must accept the onrender.com name Render gives us,
    otherwise every request fails with 400 Bad Request (DisallowedHost)."""

    def test_render_hostname_is_added(self):
        env = {"RENDER_EXTERNAL_HOSTNAME": "goodbuy.onrender.com"}
        self.assertEqual(allowed_hosts(env), ["localhost", "127.0.0.1", "goodbuy.onrender.com"])

    def test_explicit_hosts_and_no_duplicates(self):
        env = {"DJANGO_ALLOWED_HOSTS": "goodbuy.uz, goodbuy.onrender.com", "RENDER_EXTERNAL_HOSTNAME": "goodbuy.onrender.com"}
        self.assertEqual(allowed_hosts(env), ["goodbuy.uz", "goodbuy.onrender.com"])

    def test_local_default(self):
        self.assertEqual(allowed_hosts({}), ["localhost", "127.0.0.1"])


class SiteUrlTests(SimpleTestCase):
    """The bot's "open GoodBuy" button must point at the live https address."""

    def test_render_url_is_used_when_site_url_missing(self):
        self.assertEqual(site_url({"RENDER_EXTERNAL_URL": "https://goodbuy.onrender.com"}), "https://goodbuy.onrender.com")

    def test_site_url_wins_and_trailing_slash_is_removed(self):
        env = {"SITE_URL": "https://goodbuy.uz/", "RENDER_EXTERNAL_URL": "https://goodbuy.onrender.com"}
        self.assertEqual(site_url(env), "https://goodbuy.uz")

    def test_local_default(self):
        self.assertEqual(site_url({}), "http://localhost:8000")
