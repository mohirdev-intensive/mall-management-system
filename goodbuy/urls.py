from django.contrib import admin
from django.urls import path

from bot.views import webhook
from stores.views import health, home

urlpatterns = [
    path("", home, name="home"),
    path("health/", health, name="health"),
    path("bot/webhook/", webhook, name="bot-webhook"),
    path("admin/", admin.site.urls),
]
