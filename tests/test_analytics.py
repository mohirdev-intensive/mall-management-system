"""Stage 3-4, PRD F15: events are written (site and bot), robots and floods are not, the report counts right,
and no personal data is stored."""
import io
from datetime import datetime, timedelta, timezone as dt_timezone
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.db import DatabaseError
from django.test import TestCase
from django.utils import timezone

from analytics import record as record_module
from analytics.models import Event
from analytics.record import record
from analytics.report import daily, top_queries
from bot import replies
from stores.models import Store
from stores.search import search

User = get_user_model()
BROWSER = "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/131.0 Mobile Safari/537.36"
REPORT = "/admin/analytics/event/"


def update(text):
    return {"update_id": 1, "message": {"message_id": 5, "text": text, "chat": {"id": 42, "type": "private"}}}


class PageViewTests(TestCase):
    """Card views, the promotions page and the map are counted on the server."""
    fixtures = ["demo"]

    def get(self, url, agent=BROWSER, **extra):
        return self.client.get(url, HTTP_USER_AGENT=agent, **extra)

    def test_store_card_view_is_counted_with_store_and_language(self):
        self.get("/stores/nova-shoes/")
        self.get("/ru/stores/nova-shoes/")
        events = list(Event.objects.order_by("id"))
        self.assertEqual([(e.type, e.store.slug, e.lang, e.source) for e in events],
                         [("store_view", "nova-shoes", "uz", "site"), ("store_view", "nova-shoes", "ru", "site")])

    def test_promotions_page_and_map_are_counted_once_per_open(self):
        self.get("/promos/")
        self.get("/promos/?kind=mall")                       # a filter chip, not a new open
        self.get("/map/?store=nova-shoes")
        self.get("/map/")
        self.get("/map/?floor=2")                            # a floor tab, not a new open
        self.get("/map/?floor=1&store=nova-shoes")
        self.assertEqual(Event.objects.filter(type="promo_view").count(), 1)
        maps = Event.objects.filter(type="map_open").order_by("id")
        self.assertEqual([m.store.slug if m.store else None for m in maps], ["nova-shoes", None])

    def test_robots_and_head_requests_are_not_counted(self):
        for agent in ["Mozilla/5.0 (compatible; Googlebot/2.1)", "TelegramBot (like TwitterBot)",
                      "Mozilla/5.0 Chrome-Lighthouse", "curl/8.4.0", ""]:
            self.get("/stores/nova-shoes/", agent=agent)
        self.client.head("/stores/nova-shoes/", HTTP_USER_AGENT=BROWSER)
        self.assertEqual(Event.objects.count(), 0)

    def test_missing_store_counts_nothing(self):
        self.assertEqual(self.get("/stores/no-such-store/").status_code, 404)
        self.assertEqual(Event.objects.count(), 0)

    def test_one_address_cannot_flood_the_table(self):
        with mock.patch.object(record_module, "RATE_LIMIT", 3):
            for _ in range(5):
                self.assertEqual(self.get("/promos/").status_code, 200)  # the page itself is never refused
        self.assertEqual(Event.objects.count(), 3)

    def test_a_broken_table_does_not_break_the_page(self):
        with mock.patch.object(Event.objects, "create", side_effect=DatabaseError("boom")):
            with self.assertLogs("analytics.record", "ERROR"):
                self.assertEqual(self.get("/stores/nova-shoes/").status_code, 200)

    def test_a_broken_cache_does_not_break_the_page(self):
        with mock.patch.object(record_module, "hit", side_effect=DatabaseError("no cache table")):
            with self.assertLogs("analytics.record", "ERROR"):
                for url in ["/stores/nova-shoes/", "/promos/", "/map/"]:
                    self.assertEqual(self.get(url).status_code, 200, url)
        self.assertEqual(Event.objects.count(), 0)

    def test_site_wide_limit_stops_a_flood_from_many_addresses(self):
        with mock.patch.object(record_module, "SITE_MINUTE_LIMIT", 3):
            for i in range(5):
                self.get("/promos/", REMOTE_ADDR=f"10.0.0.{i}")
        self.assertEqual(Event.objects.count(), 3)

    def test_ipv6_addresses_of_one_network_share_a_limit(self):
        self.assertEqual(record_module.address_key("2001:db8:1:2:aaaa::1"), "2001:db8:1:2::/64")
        self.assertEqual(record_module.address_key("203.0.113.7"), "203.0.113.7")
        with mock.patch.object(record_module, "RATE_LIMIT", 2):
            for i in range(4):
                self.get("/promos/", REMOTE_ADDR=f"2001:db8:1:2::{i + 1}")
        self.assertEqual(Event.objects.count(), 2)

    def test_pages_load_the_stats_script_and_mark_the_store(self):
        body = self.get("/stores/nova-shoes/").content.decode()
        self.assertIn("js/stats.js", body)
        self.assertIn('data-store="nova-shoes"', body)


class BeaconTests(TestCase):
    """POST /e/: only the final search word and contact clicks, every field checked on the server."""
    fixtures = ["demo"]

    def post(self, agent=BROWSER, **data):
        return self.client.post("/e/", data, HTTP_USER_AGENT=agent)

    def test_search_word_is_normalized_and_checked_on_the_server(self):
        self.assertEqual(self.post(t="search", q="  ОБУВЬ ", l="ru").status_code, 204)
        self.assertEqual(self.post(t="search", q="qwertyzzz").status_code, 204)
        hit, miss = Event.objects.order_by("id")
        self.assertEqual((hit.query, hit.lang), ("obuv", "ru"))
        self.assertEqual(hit.results, len(search("obuv").stores))
        self.assertGreater(hit.results, 0)
        self.assertEqual((miss.query, miss.results, miss.lang), ("qwertyzzz", 0, "uz"))

    def test_contact_clicks_with_and_without_a_store(self):
        for kind in ("call", "telegram", "share"):
            self.assertEqual(self.post(t=kind, s="nova-shoes").status_code, 204)
        self.assertEqual(self.post(t="call").status_code, 204)  # the mall's own phone in the header
        self.assertEqual(sorted(Event.objects.values_list("type", flat=True)), ["call", "call", "share", "telegram"])
        self.assertEqual(Event.objects.filter(store__slug="nova-shoes").count(), 3)

    def test_bad_input_is_refused(self):
        hidden = Store.objects.get(slug="nova-shoes")
        Store.objects.filter(pk=hidden.pk).update(is_active=False)
        cases = [
            {"t": "store_view", "s": "milano"},     # page views come only from the server
            {"t": "nonsense"},
            {"t": "call", "s": "no-such-store"},
            {"t": "call", "s": "nova-shoes"},       # hidden store
            {"t": "search", "q": "a"},              # too short to be a search
            {"t": "search"},
        ]
        for data in cases:
            self.assertEqual(self.post(**data).status_code, 400, data)
        self.assertEqual(Event.objects.count(), 0)

    def test_big_body_get_and_robots(self):
        self.assertEqual(self.post(t="search", q="x" * 2000).status_code, 413)
        self.assertEqual(self.client.get("/e/", HTTP_USER_AGENT=BROWSER).status_code, 405)
        self.assertEqual(self.post(agent="Googlebot", t="call").status_code, 204)  # dropped silently
        self.assertEqual(Event.objects.count(), 0)

    def test_other_websites_cannot_send_events(self):
        cross = self.client.post("/e/", {"t": "call"}, HTTP_USER_AGENT=BROWSER, HTTP_SEC_FETCH_SITE="cross-site")
        foreign = self.client.post("/e/", {"t": "call"}, HTTP_USER_AGENT=BROWSER, HTTP_ORIGIN="https://evil.example")
        ours = self.client.post("/e/", {"t": "call"}, HTTP_USER_AGENT=BROWSER, HTTP_ORIGIN="http://testserver",
                                HTTP_SEC_FETCH_SITE="same-origin")
        self.assertEqual((cross.status_code, foreign.status_code, ours.status_code), (403, 403, 204))
        self.assertEqual(Event.objects.count(), 1)

    def test_language_is_one_of_ours(self):
        self.post(t="call", l="<script>")
        self.assertEqual(Event.objects.get().lang, "uz")

    def test_rate_limit_drops_extra_events(self):
        with mock.patch.object(record_module, "RATE_LIMIT", 2):
            for _ in range(4):
                self.assertEqual(self.post(t="call").status_code, 204)
        self.assertEqual(Event.objects.count(), 2)

    def test_nothing_personal_is_stored(self):
        fields = {f.name for f in Event._meta.get_fields()}
        self.assertEqual(fields, {"id", "type", "store", "query", "results", "source", "lang", "created_at"})


class BotEventTests(TestCase):
    fixtures = ["demo"]

    def test_bot_search_promotions_and_map_are_counted_as_bot(self):
        replies.reply_to(update("kofe"))
        replies.reply_to(update("qwertyzzz"))
        replies.reply_to(update(str(replies.PROMOS)))
        replies.reply_to(update(str(replies.MAP)))
        replies.reply_to(update(str(replies.ABOUT)))   # not a counted page
        replies.reply_to(update("/start"))
        rows = list(Event.objects.order_by("id").values_list("type", "query", "results", "source"))
        self.assertEqual(rows, [("search", "kofe", len(search("kofe").stores), "bot"), ("search", "qwertyzzz", 0, "bot"),
                                ("promo_view", "", None, "bot"), ("map_open", "", None, "bot")])


def at(year, month, day, hour, minute=0):
    return datetime(year, month, day, hour, minute, tzinfo=dt_timezone.utc)


class ReportTests(TestCase):
    """Counting by day in Tashkent time (UTC+5) and the top words."""

    def add(self, type, when, query="", results=None):
        record(type, query=query, results=results)
        Event.objects.filter(pk=Event.objects.latest("id").pk).update(created_at=when)

    def test_days_follow_tashkent_time_and_empty_days_show_zero(self):
        today = timezone.localdate()
        base = datetime.combine(today, datetime.min.time())
        # 20:00 UTC yesterday = 01:00 today in Tashkent; 18:00 UTC two days ago = 23:00 that day in Tashkent
        self.add("store_view", (base - timedelta(hours=4)).replace(tzinfo=dt_timezone.utc))
        self.add("store_view", (base - timedelta(days=1, hours=6)).replace(tzinfo=dt_timezone.utc))
        self.add("call", (base - timedelta(days=1, hours=6)).replace(tzinfo=dt_timezone.utc))
        self.add("store_view", timezone.now() - timedelta(days=40))   # outside 7 days
        rows, totals = daily(7, today)
        self.assertEqual(len(rows), 7)
        self.assertEqual([r["day"] for r in rows[:3]], [today, today - timedelta(days=1), today - timedelta(days=2)])
        self.assertEqual(rows[0]["counts"][1], 1)                 # card views today
        self.assertEqual(rows[1]["counts"], [0] * 7)              # yesterday: nothing
        self.assertEqual(rows[2]["counts"][1], 1)                 # two days ago
        self.assertEqual(rows[2]["counts"][4], 1)                 # its call
        self.assertEqual(totals[1], 2)

    def test_top_words_most_first_ten_at_most_with_or_without_results(self):
        now = timezone.now()

        def searches(word, count, results, when=now):
            return [Event(type="search", query=word, results=results, created_at=when) for _ in range(count)]

        rows = [e for i in range(12) for e in searches(f"word{i:02d}", i + 1, 2)]
        rows += searches("nimadir", 20, 0) + searches("eski", 30, 1, now - timedelta(days=10))  # eski: outside 7 days
        Event.objects.bulk_create(rows)   # one query: the test database is remote
        top = top_queries(7)
        self.assertEqual(len(top), 10)
        self.assertEqual(top[:2], [("nimadir", 20), ("word11", 12)])
        self.assertNotIn("eski", [w for w, _ in top])


class ReportPageTests(TestCase):
    fixtures = ["demo"]

    def test_superuser_sees_the_report(self):
        record("search", query="obuv", results=3)
        record("search", query="lyustra", results=0)
        self.client.force_login(User.objects.create_superuser("admin", "a@example.com", "test-only-pass"))
        response = self.client.get(REPORT + "?days=30")
        self.assertEqual(response.status_code, 200)
        body = response.content.decode()
        for text in ["Statistika", "Kartochka ko&#x27;rish", "Top-10 qidiruv so'zi", "obuv — 1", "lyustra — 1",
                     "<b>30 kun</b>"]:
            self.assertIn(text, body)
        self.assertEqual(len(response.context["rows"]), 30)

    def test_bad_period_falls_back_to_seven_days(self):
        self.client.force_login(User.objects.create_superuser("admin", "a@example.com", "test-only-pass"))
        for days in ["abc", "100000", "-1"]:
            self.assertEqual(len(self.client.get(REPORT, {"days": days}).context["rows"]), 7)

    def test_others_cannot_see_or_change_it(self):
        self.assertEqual(self.client.get(REPORT).status_code, 302)   # anonymous: to the login page
        staff = User.objects.create_user("staff", password="test-only-pass", is_staff=True)
        self.client.force_login(staff)
        self.assertEqual(self.client.get(REPORT).status_code, 403)   # staff without the permission
        self.client.force_login(User.objects.create_superuser("admin", "a@example.com", "test-only-pass"))
        self.assertEqual(self.client.get(REPORT + "add/").status_code, 403)


class PruneTests(TestCase):
    def test_old_events_are_deleted_recent_kept(self):
        record("call")
        record("call")
        Event.objects.filter(pk=Event.objects.earliest("id").pk).update(created_at=timezone.now() - timedelta(days=91))
        out = io.StringIO()
        call_command("prune_events", stdout=out)
        self.assertEqual(Event.objects.count(), 1)
        self.assertIn("1 events", out.getvalue())
