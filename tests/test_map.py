import re

from django.test import SimpleTestCase, TestCase

from stores import floormap
from stores.models import Floor, Store


class FloorPlanContractTests(TestCase):
    """PRD F5: every store must be in the right place on the map. The plan SVG and the database meet at zone_id."""
    fixtures = ["demo"]

    def test_every_store_zone_exists_on_its_floor_plan(self):
        for store in Store.objects.select_related("floor"):
            plan = floormap.load(store.floor.svg)
            self.assertIn(store.zone_id, plan.zones, f"{store.slug}: {store.zone_id} missing in {store.floor.svg}")

    def test_no_two_stores_share_a_zone(self):
        zones = list(Store.objects.values_list("zone_id", flat=True))
        self.assertEqual(len(zones), len(set(zones)))

    def test_every_floor_plan_loads(self):
        for floor in Floor.objects.all():
            self.assertTrue(floormap.load(floor.svg).zones, floor.svg)


class PlanFileTests(SimpleTestCase):
    def test_plan_has_no_store_names(self):
        """Names come from the database: renaming a store must not need a new plan file."""
        markup = floormap.load("floors/floor-1.svg").markup
        self.assertNotIn("Nova", markup)
        self.assertIsNone(re.search(r"<text", markup))


class MapPageTests(TestCase):
    fixtures = ["demo"]

    def test_store_is_red_on_its_floor(self):
        """/map/?store=sport-step opens floor 2 with Sport Step marked (class hit = red)."""
        html = self.client.get("/map/", {"store": "sport-step"}).content.decode()
        self.assertIn('data-floor="2"', html)
        self.assertIn('data-target="f2-b3"', html)
        self.assertEqual(html.count('class="lab hit"'), 1)
        self.assertRegex(html, r'href="/stores/sport-step/" class="lab hit"')

    def test_every_zone_links_to_its_card(self):
        html = self.client.get("/map/", {"floor": "1"}).content.decode()
        for store in Store.objects.filter(floor__number=1):
            self.assertIn(f'href="/stores/{store.slug}/"', html)
        self.assertNotIn("/stores/sport-step/", html)  # floor 2 store

    def test_svg_numbers_use_a_dot(self):
        """Regression: the Uzbek locale printed x="20,0" and the browser dropped every label."""
        html = self.client.get("/map/", {"floor": "1"}).content.decode()
        self.assertNotRegex(html, r'(x|y|width|height)="\d+,\d')
        self.assertNotRegex(html, r'translate\(\d+,\d')
        self.assertIn('translate(64 48)', html)  # zone f1-a1: centre x 64, centre y 70 minus 22

    def test_switching_floor_drops_the_mark(self):
        html = self.client.get("/map/", {"store": "sport-step", "floor": "1"}).content.decode()
        self.assertIn('data-floor="1"', html)
        self.assertNotIn("lab hit", html)

    def test_unknown_store_or_junk_shows_first_floor(self):
        for params in ({"store": "nope"}, {"floor": "99"}, {"floor": "x"}, {}):
            response = self.client.get("/map/", params)
            self.assertEqual(response.status_code, 200, params)
            self.assertIn('data-floor="1"', response.content.decode())

    def test_card_has_show_on_map_button(self):
        self.assertContains(self.client.get("/stores/sport-step/"), 'href="/map/?store=sport-step"')

    def test_map_can_be_framed_by_telegram(self):
        self.assertIn("frame-ancestors", self.client.get("/map/")["Content-Security-Policy"])


class WayfindingTests(TestCase):
    """Developer report 2026-12-17: from a store card the map must show where to come in and go up, not only
    the store. No "you are here": indoors the phone does not know the position (QR navigation is TZ phase 2)."""
    fixtures = ["demo"]

    def test_plans_mark_entrance_and_escalator(self):
        first = floormap.load("floors/floor-1.svg").landmarks
        self.assertEqual({"entrance", "esc", "wc"}, set(first))
        self.assertNotIn("entrance", floormap.load("floors/floor-2.svg").landmarks)  # floor 2 is reached by escalator

    def test_landmarks_are_named_in_the_page_language(self):
        uz = self.client.get("/map/", {"floor": "1"}).content.decode()
        self.assertRegex(uz, r'<text class="lm lm-entrance"[^>]*>Kirish</text>')
        self.assertRegex(uz, r'<text class="lm lm-esc"[^>]*>Eskalator</text>')
        ru = self.client.get("/ru/map/", {"floor": "1"}).content.decode()
        self.assertRegex(ru, r'<text class="lm lm-entrance"[^>]*>Вход</text>')

    def test_route_to_a_second_floor_store_goes_by_escalator(self):
        html = self.client.get("/map/", {"store": "sport-step"}).content.decode()
        self.assertRegex(html, r'<ol class="route"[^>]*><li>Kirish · 1-qavat</li><li>Eskalator</li>'
                               r'<li>2-qavat</li><li>Sport Step</li></ol>')

    def test_route_on_the_entrance_floor_has_no_escalator(self):
        store = Store.objects.filter(floor__number=1).first()
        html = self.client.get("/map/", {"store": store.slug}).content.decode()
        self.assertIn(f"<li>Kirish · 1-qavat</li><li>{store.name}</li></ol>", html)

    def test_no_route_without_a_store(self):
        self.assertNotIn('class="route"', self.client.get("/map/").content.decode())
