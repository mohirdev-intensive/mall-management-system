from django.conf.urls.i18n import i18n_patterns
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import path

from analytics.views import beacon
from bot.views import webapp_auth, webhook
from goodbuy import adminlogin
from goodbuy.seo import SITEMAPS, robots_txt
from promos.views import promo_list
from stores.views import catalog, floor_map, health, home, privacy, rent, store_detail

# Pages for people: Uzbek without a prefix (/stores/), Russian under /ru/ (/ru/stores/). The language lives
# in the URL, not in a cookie: Telegram Web/Desktop show the Mini App in an iframe where cookies are blocked
# (OPEN_QUESTIONS #27), and a shared link keeps its language (docs/decisions.md 2026-12-16).
urlpatterns = i18n_patterns(
    path("", home, name="home"),
    path("stores/", catalog, name="catalog"),
    path("stores/<slug:slug>/", store_detail, name="store_detail"),
    path("map/", floor_map, name="map"),
    path("promos/", promo_list, name="promos"),
    path("rent/", rent, name="rent"),
    path("privacy/", privacy, name="privacy"),
    prefix_default_language=False,
)

# Machine endpoints and the admin keep one address.
urlpatterns += [
    path("health/", health, name="health"),
    path("robots.txt", robots_txt, name="robots"),
    path("sitemap.xml", sitemap, {"sitemaps": SITEMAPS}, name="sitemap"),
    path("bot/webhook/", webhook, name="bot-webhook"),
    path("tg/auth/", webapp_auth, name="webapp-auth"),
    path("e/", beacon, name="beacon"),  # analytics from static/js/stats.js (F15)
    path("admin/login/", adminlogin.login, name="admin-login"),  # before admin/: rate limited login (F16)
    path("admin/", admin.site.urls),
]
