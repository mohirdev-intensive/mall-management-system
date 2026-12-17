from django.shortcuts import render
from django.utils.translation import gettext_lazy as _
from django.views.decorators.http import require_safe

from stores.telegram_frame import telegram_frame

from .models import Promotion

KINDS = {"mall": _("Savdo markazi"), "store": _("Do'konlar")}


@require_safe
@telegram_frame
def promo_list(request):
    """PRD F7: running promotions only, the one ending soonest first; filter mall-wide / store."""
    kind = request.GET.get("kind", "")
    promos = Promotion.objects.current().select_related("store__category", "store__floor")
    if kind == "mall":
        promos = promos.filter(store__isnull=True)
    elif kind == "store":
        promos = promos.filter(store__isnull=False)
    else:
        kind = ""
    return render(request, "promos/list.html", {"promos": promos, "kind": kind, "kinds": KINDS})
