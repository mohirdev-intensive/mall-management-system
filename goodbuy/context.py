from django.conf import settings


def site(request):
    """Values every template may use."""
    return {"APP_VERSION": settings.APP_VERSION}
