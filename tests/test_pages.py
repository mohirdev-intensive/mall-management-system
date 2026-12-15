from datetime import datetime, time
from zoneinfo import ZoneInfo

from django.conf import settings
from django.test import SimpleTestCase

from stores.hours import is_open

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


class HomeTests(SimpleTestCase):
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
