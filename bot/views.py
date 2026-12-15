import hmac
import json
import logging

from django.conf import settings
from django.http import HttpResponse, HttpResponseForbidden, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .replies import reply_to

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
    expected = settings.TELEGRAM_WEBHOOK_SECRET
    received = request.headers.get(SECRET_HEADER, "")
    if not expected or not hmac.compare_digest(received, expected):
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
