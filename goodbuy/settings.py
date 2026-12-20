"""Django settings for GoodBuy.

Every secret and every value that differs between a laptop and production comes from
environment variables (locally from `.env`, on Render from the service's Environment settings).
See `.env.example` for the full list.
"""
import os
import sys
from pathlib import Path

import dj_database_url
from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

from .hosting import allowed_hosts, site_url, unquoted

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def env(name, default=""):
    return os.environ.get(name, default).strip()


APP_VERSION = (BASE_DIR / "VERSION").read_text(encoding="utf-8").strip()

DEBUG = env("DJANGO_DEBUG", "0") == "1"

SECRET_KEY = env("DJANGO_SECRET_KEY")
if not SECRET_KEY:
    if not DEBUG:
        raise ImproperlyConfigured("DJANGO_SECRET_KEY is not set (see .env.example)")
    SECRET_KEY = "dev-only-insecure-key"  # never used when DEBUG is off

ALLOWED_HOSTS = allowed_hosts(os.environ)  # + RENDER_EXTERNAL_HOSTNAME on Render
CSRF_TRUSTED_ORIGINS = [f"https://{host}" for host in ALLOWED_HOSTS if host not in ("localhost", "127.0.0.1")]

# Public https address of the site; the bot's "open GoodBuy" button points here.
SITE_URL = site_url(os.environ)  # SITE_URL, else RENDER_EXTERNAL_URL on Render

# Telegram (Stage 1a). Both are secrets: .env locally, Render environment in production.
TELEGRAM_BOT_TOKEN = env("TELEGRAM_BOT_TOKEN")
TELEGRAM_WEBHOOK_SECRET = env("TELEGRAM_WEBHOOK_SECRET")

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.postgres",  # pg_trgm lookups (search, Stage 1b)
    "django.contrib.sitemaps",  # sitemap.xml template (F10)
    "stores",
    "promos",
    "bot",
    "analytics",  # F15: events and the daily report (v0.3.0)
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",  # language from the URL prefix (/ru/...), F9
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "goodbuy.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "goodbuy.context.site",
                "goodbuy.context.languages",
                "goodbuy.context.seo",
            ],
        },
    },
]

WSGI_APPLICATION = "goodbuy.wsgi.application"

# DATABASE_URL, e.g. postgresql://user:pass@host/db?sslmode=require (Neon).
# Without it (local quick start) SQLite is used; Stage 1b needs PostgreSQL for pg_trgm.
DATABASES = {
    "default": dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=600,
        conn_health_checks=True,
    )
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# F9 / TZ §6: interface in Uzbek (Latin, default, no URL prefix) and Russian (/ru/...). Uzbek Cyrillic is
# handled by search only, as the TZ asks (docs/decisions.md 2026-12-16). Source strings in the code are Uzbek;
# Russian lives in locale/ru/LC_MESSAGES/django.po (compiled by scripts/compile_messages.py).
LANGUAGE_CODE = "uz"
LANGUAGES = [("uz", "O'zbekcha"), ("ru", "Русский")]
LOCALE_PATHS = [BASE_DIR / "locale"]
TIME_ZONE = "Asia/Tashkent"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]
TESTING = sys.argv[1:2] == ["test"]
# Pictures uploaded in the admin (stores/storage.py). The AWS_ names are the standard of S3 libraries; the bucket is
# Neon Object Storage. Not set = uploads are refused with a message, the rest of the site works.
# unquoted: Neon copies the values as NAME="value". A .env file drops the quotes, Render's form keeps them.
MEDIA_ENDPOINT = unquoted(env("AWS_ENDPOINT_URL_S3")).rstrip("/")
MEDIA_REGION = unquoted(env("AWS_REGION"))
MEDIA_KEY_ID = unquoted(env("AWS_ACCESS_KEY_ID"))
MEDIA_SECRET = unquoted(env("AWS_SECRET_ACCESS_KEY"))
MEDIA_BUCKET = unquoted(env("MEDIA_BUCKET"))
STORAGES = {
    # tests keep files in memory and never touch the real bucket
    "default": {"BACKEND": "django.core.files.storage.InMemoryStorage" if TESTING else "stores.storage.BucketStorage"},
    # Production: hashed file names (safe long caching) + compression. Needs `collectstatic`,
    # which the test runner does not run, so tests use the plain storage.
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage" if TESTING
                    else "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Telegram opens the Mini App inside its own frame, so the site must allow being framed by Telegram.
# Stage 1a keeps Django's default (DENY) for the admin; pages that Telegram shows set their own header.
X_FRAME_OPTIONS = "DENY"

# Shared by both gunicorn workers (render.yaml): the rate limit counts once, not once per process.
# The table is made by `createcachetable` in build.sh (and by the test runner).
# MAX_ENTRIES: the default 300 makes Django delete a third of the rows once there are more, rate-limit
# counters included, mid-window (review 2026-12-18). The rows are tiny; 100 000 is a few MB in Neon.
CACHES = {"default": {"BACKEND": "django.core.cache.backends.db.DatabaseCache", "LOCATION": "django_cache",
                      "OPTIONS": {"MAX_ENTRIES": 100_000}}}

if not DEBUG:
    # Render ends HTTPS at its proxy and passes the original scheme in X-Forwarded-Proto
    # (assumed; checked after the first deploy: /health/ over https must not redirect-loop).
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_SSL_REDIRECT = env("DJANGO_SSL_REDIRECT", "1") == "1"
    SECURE_REDIRECT_EXEMPT = [r"^health/$"]  # the platform health check calls plain http
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_HSTS_SECONDS = 3600  # raise after the first stable deploy
    SECURE_CONTENT_TYPE_NOSNIFF = True

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "INFO"},
}
