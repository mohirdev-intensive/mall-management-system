from django.contrib import admin
from django.urls import path

from bot.views import webapp_auth, webhook
from promos.views import promo_list
from stores.views import catalog, floor_map, health, home, store_detail

urlpatterns = [
    path("", home, name="home"),
    path("stores/", catalog, name="catalog"),
    path("stores/<slug:slug>/", store_detail, name="store_detail"),
    path("map/", floor_map, name="map"),
    path("promos/", promo_list, name="promos"),
    path("health/", health, name="health"),
    path("bot/webhook/", webhook, name="bot-webhook"),
    path("tg/auth/", webapp_auth, name="webapp-auth"),
    path("admin/", admin.site.urls),
]
