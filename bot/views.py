import hmac
import json
import logging

from django.conf import settings
from django.http import HttpResponse, HttpResponseForbidden, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from goodbuy.ratelimit import client_ip, hit

from .replies import reply_to
from .webapp import InvalidInitData, make_token, validate_init_data

log = logging.getLogger(__name__)
SECRET_HEADER = "X-Telegram-Bot-Api-Secret-Token"


@csrf_exempt  # Telegram cannot send a CSRF token; the secret header protects this view instead
@require_POST
def webhook(request):
    """Receive one update from Telegram.

    1. Reject anything without the secret we gave Telegram in setWebhook (403).
    2. Answer at once: the Bot API call goes back in the HTTP response body
       ("Making requests when getting updates" in the Bot API docs), so there is
       no second request and no slow work before Telegram gets its 200.
    """
    # compared as bytes: compare_digest raises TypeError for text that is not ASCII, and anyone can send that
    expected = settings.TELEGRAM_WEBHOOK_SECRET
    received = request.headers.get(SECRET_HEADER, "")
    if not expected or not hmac.compare_digest(received.encode(), expected.encode()):
        return HttpResponseForbidden()

    try:
        update = json.loads(request.body)
    except (ValueError, UnicodeDecodeError):
        log.warning("bot webhook: body is not JSON")
        return HttpResponse(status=200)  # a non-2XX answer would make Telegram resend it

    answer = reply_to(update) if isinstance(update, dict) else None
    if answer is None:
        return HttpResponse(status=200)
    return JsonResponse(answer)


# per address: a Mini App needs 1 call per session. 60/min because a whole mall Wi-Fi or a mobile
# carrier's NAT can share one address.
AUTH_LIMIT, AUTH_WINDOW = 60, 60


@csrf_exempt  # safe: sets no cookie and changes no session; the token goes back only to the calling page
@require_POST
def webapp_auth(request):
    """Mini App sends Telegram.WebApp.initData here once per visit (static/js/telegram.js).

    If Telegram signed it for our bot, the answer carries a signed token with the Telegram user id;
    later steps send it back in the X-GoodBuy-TG header (tenant flow F13a, "source: telegram" in
    analytics). No cookie is used, so it works inside the Telegram Web / Desktop iframe too
    (OPEN_QUESTIONS #27). Nothing is trusted before the signature check.
    """
    if not hit("webapp-auth", client_ip(request), AUTH_LIMIT, AUTH_WINDOW):
        return JsonResponse({"ok": False, "error": "too many requests"}, status=429)
    try:
        data = validate_init_data(request.POST.get("init_data", ""), settings.TELEGRAM_BOT_TOKEN)
    except InvalidInitData as exc:
        log.info("webapp auth refused: %s", exc)  # the reason only, never the data
        return JsonResponse({"ok": False}, status=403)
    return JsonResponse({"ok": True, "token": make_token(data["user"])})
