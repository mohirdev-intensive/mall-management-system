from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET

from .hours import is_open
from .mall import MALL
from .telegram_frame import telegram_frame


@require_GET
def health(request):
    """Liveness check for the hosting platform and for humans after a deploy.

    It does not touch the database on purpose: the platform calls it every few
    seconds, and a database query would keep the free Neon database awake.
    """
    return JsonResponse({"status": "ok", "version": settings.APP_VERSION})


@require_GET
@telegram_frame
def home(request):
    return render(request, "stores/home.html", {"mall": MALL, "open_now": is_open(MALL["opens_at"], MALL["closes_at"])})
