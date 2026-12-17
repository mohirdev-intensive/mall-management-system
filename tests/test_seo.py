"""F10 SEO: search engines find every page in both languages and read the mall and stores as data.

PRD F10: "sitemap.xml ochiladi; har bir do'kon sahifasining o'z sarlavhasi va tavsifi bor."
"""
import json
import re

from django.test import TestCase, override_settings

from stores.models import Store

SITE = "https://goodbuy.example"


def jsonld(html):
    """The JSON-LD blocks of a page, parsed."""
    return [json.loads(m) for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]


@override_settings(SITE_URL=SITE)
class RobotsTests(TestCase):
    def test_robots_closes_admin_and_points_to_sitemap(self):
        response = self.client.get("/robots.txt")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response["Content-Type"].startswith("text/plain"))
        text = response.content.decode()
        for path in ("/admin/", "/bot/", "/tg/"):
            self.assertIn(f"Disallow: {path}", text)
        self.assertIn(f"Sitemap: {SITE}/sitemap.xml", text)
        self.assertNotIn("Disallow: /\n", text)  # one wrong line would hide the whole site


@override_settings(SITE_URL=SITE)
class SitemapTests(TestCase):
    fixtures = ["demo"]

    def setUp(self):
        response = self.client.get("/sitemap.xml")
        self.assertEqual(response.status_code, 200)
        self.xml = response.content.decode()

    def test_pages_in_both_languages(self):
        for path in ("/", "/stores/", "/map/", "/promos/"):
            self.assertIn(f"<loc>{SITE}{path}</loc>", self.xml)
            self.assertIn(f"<loc>{SITE}/ru{path}</loc>", self.xml)

    def test_every_active_store_and_no_hidden_one(self):
        store = Store.objects.active().first()
        self.assertIn(f"<loc>{SITE}/stores/{store.slug}/</loc>", self.xml)
        self.assertIn(f"<loc>{SITE}/ru/stores/{store.slug}/</loc>", self.xml)
        store.is_active = False
        store.save()
        self.assertNotIn(f"/stores/{store.slug}/", self.client.get("/sitemap.xml").content.decode())

    def test_hreflang_twins_and_lastmod(self):
        self.assertIn(f'hreflang="ru" href="{SITE}/ru/stores/"', self.xml)
        self.assertIn(f'hreflang="x-default" href="{SITE}/stores/"', self.xml)
        self.assertIn("<lastmod>", self.xml)  # stores: updated_at

    def test_uses_site_url_not_the_host_header(self):
        """A forged Host must not end up in the sitemap."""
        xml = self.client.get("/sitemap.xml", HTTP_HOST="localhost").content.decode()
        self.assertNotIn("http://localhost", xml)


@override_settings(SITE_URL=SITE)
class HeadTests(TestCase):
    fixtures = ["demo"]

    def test_canonical_drops_the_query(self):
        html = self.client.get("/stores/?q=obuv").content.decode()
        self.assertIn(f'<link rel="canonical" href="{SITE}/stores/">', html)

    def test_hreflang_links_on_a_russian_page(self):
        html = self.client.get("/ru/map/").content.decode()
        self.assertIn(f'<link rel="canonical" href="{SITE}/ru/map/">', html)
        self.assertIn(f'<link rel="alternate" hreflang="uz" href="{SITE}/map/">', html)
        self.assertIn(f'<link rel="alternate" hreflang="ru" href="{SITE}/ru/map/">', html)
        self.assertIn(f'<link rel="alternate" hreflang="x-default" href="{SITE}/map/">', html)
        self.assertIn('content="ru_RU"', html)

    def test_preview_image_is_absolute_jpeg(self):
        html = self.client.get("/").content.decode()
        self.assertRegex(html, rf'<meta property="og:image" content="{re.escape(SITE)}/static/img/og-default[^"]*\.jpg">')

    def test_store_page_has_own_title_and_description(self):
        """PRD F10 acceptance: each store page has its own title and description."""
        store = Store.objects.active().first()
        html = self.client.get(f"/stores/{store.slug}/").content.decode()
        self.assertIn(f"<title>{store.name} — GoodBuy</title>", html)
        self.assertRegex(html, rf'<meta name="description" content="{re.escape(store.name)}: ')


@override_settings(SITE_URL=SITE)
class JsonLdTests(TestCase):
    fixtures = ["demo"]

    def test_home_describes_the_mall(self):
        [data] = jsonld(self.client.get("/").content.decode())
        self.assertEqual(data["@type"], "ShoppingCenter")
        self.assertEqual(data["url"], f"{SITE}/")
        self.assertEqual(data["openingHoursSpecification"][0]["opens"], "10:00")
        self.assertEqual(data["address"]["addressCountry"], "UZ")

    def test_store_card_is_a_store_inside_the_mall(self):
        store = Store.objects.active().exclude(phone="").first()
        [data] = jsonld(self.client.get(f"/ru/stores/{store.slug}/").content.decode())
        self.assertEqual(data["@type"], "Store")
        self.assertEqual(data["name"], store.name)
        self.assertEqual(data["url"], f"{SITE}/ru/stores/{store.slug}/")
        self.assertEqual(data["telephone"], store.phone)
        self.assertEqual(data["containedInPlace"]["@type"], "ShoppingCenter")

    def test_text_cannot_close_the_script_tag(self):
        """Store text is typed in the admin; "</script>" in it must stay data, not end the JSON-LD block."""
        store = Store.objects.active().first()
        store.description_uz = 'Zo\'r </script><script>alert(1)</script> & "arzon"'
        store.save()
        html = self.client.get(f"/stores/{store.slug}/").content.decode()
        self.assertNotIn("<script>alert(1)", html)
        [data] = jsonld(html)
        self.assertEqual(data["description"], store.description_uz)
