from django.test import TestCase, override_settings

from stores.models import Store


class CatalogTests(TestCase):
    fixtures = ["demo"]

    def test_lists_all_active_stores(self):
        response = self.client.get("/stores/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode().count('class="row"'), 14)

    def test_search_in_the_url(self):
        """A shared link /stores/?q=obuv must open the same results."""
        html = self.client.get("/stores/", {"q": "obuv"}).content.decode()
        self.assertIn("Nova Shoes", html)
        self.assertIn("Sport Step", html)
        self.assertNotIn("Urban Look", html)

    def test_filters(self):
        html = self.client.get("/stores/", {"category": "oyoq-kiyim", "floor": "2"}).content.decode()
        self.assertEqual(html.count('class="row"'), 1)
        self.assertIn("Sport Step", html)

    def test_htmx_gets_only_the_results(self):
        """While typing, HTMX swaps only the list; the whole page would be sent for nothing."""
        response = self.client.get("/stores/", {"q": "obuv"}, headers={"HX-Request": "true"})
        html = response.content.decode()
        self.assertNotIn("<html", html)
        self.assertIn("Nova Shoes", html)
        self.assertIn("HX-Request", response["Vary"])  # caches must keep the two answers apart

    def test_not_found_shows_categories(self):
        """PRD F3: nothing found -> "Topilmadi" and the categories."""
        html = self.client.get("/stores/", {"q": "xyzqw"}).content.decode()
        self.assertIn("Topilmadi", html)
        self.assertIn("?category=oyoq-kiyim", html)

    def test_query_is_escaped(self):
        html = self.client.get("/stores/", {"q": "<script>alert(1)</script>"}).content.decode()
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertIn("&lt;script&gt;", html)

    def test_page_can_be_framed_by_telegram(self):
        response = self.client.get("/stores/")
        self.assertIn("frame-ancestors", response["Content-Security-Policy"])

    def test_htmx_is_served_from_our_site(self):
        """No third-party CDN: the file is in static/ (a CDN could change or block it)."""
        self.assertIn("/static/js/htmx.min.js", self.client.get("/stores/").content.decode())


class StoreDetailTests(TestCase):
    fixtures = ["demo"]

    def test_card_opens(self):
        response = self.client.get("/stores/nova-shoes/")
        self.assertContains(response, "Nova Shoes")
        self.assertContains(response, "10:00–22:00")

    def test_call_link(self):
        """PRD F4: tapping the phone starts a call; spaces are removed for the tel: link."""
        self.assertContains(self.client.get("/stores/nova-shoes/"), 'class="act" href="tel:+998710000101"')

    def test_telegram_link(self):
        # the store's own button; the footer links to the mall bot too, so match the button class
        self.assertContains(self.client.get("/stores/nova-shoes/"), 'class="act" href="https://t.me/GoodBuyMallBot"')

    def test_buttons_hidden_without_contacts(self):
        Store.objects.filter(slug="nova-shoes").update(phone="", telegram="")
        html = self.client.get("/stores/nova-shoes/").content.decode()
        # the store's buttons are gone; the mall's phone and bot stay in the laptop header and footer
        self.assertNotIn('class="act" href="tel:', html)
        self.assertNotIn('class="act" href="https://t.me/', html)
        self.assertIn("data-share", html)  # sharing works without contacts

    @override_settings(SITE_URL="https://goodbuy.example")
    def test_share_link_uses_the_public_address(self):
        """A forged Host header must not end up in a link people forward to friends."""
        response = self.client.get("/stores/nova-shoes/", HTTP_HOST="localhost")
        self.assertContains(response, 'data-url="https://goodbuy.example/stores/nova-shoes/"')

    def test_inactive_or_unknown_store_is_404(self):
        Store.objects.filter(slug="nova-shoes").update(is_active=False)
        self.assertEqual(self.client.get("/stores/nova-shoes/").status_code, 404)
        self.assertEqual(self.client.get("/stores/no-such-store/").status_code, 404)


class HomeSearchTests(TestCase):
    fixtures = ["demo"]

    def test_home_search_goes_to_catalog(self):
        html = self.client.get("/").content.decode()
        self.assertIn('action="/stores/"', html)
