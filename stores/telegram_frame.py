from functools import wraps

from django.views.decorators.clickjacking import xframe_options_exempt

# Telegram Web (web.telegram.org) shows Mini Apps inside an iframe; phones use a webview.
FRAME_ANCESTORS = "frame-ancestors 'self' https://web.telegram.org https://*.telegram.org"


def telegram_frame(view):
    """Allow this page to be framed by Telegram only (not by any other site)."""

    @wraps(view)
    def wrapper(request, *args, **kwargs):
        response = view(request, *args, **kwargs)
        response["Content-Security-Policy"] = FRAME_ANCESTORS
        return response

    return xframe_options_exempt(wrapper)
