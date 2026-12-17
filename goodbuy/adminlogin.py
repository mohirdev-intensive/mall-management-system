"""PRD F16: the admin login is rate limited, so a password cannot be guessed by trying many (Stage 3-2).

Two counters of FAILED logins, both in a 15 minute window (goodbuy/ratelimit.py):
- address + username: 5. Keyed on the address too, so a stranger who types the admin's username five times
  blocks only himself, not the real admin (a lockout by username alone would let anyone lock the admin out);
- address alone: 20, so one address cannot try many usernames instead.
The check runs BEFORE Django looks at the password: once blocked, even the right password gets the 429 page,
otherwise the attacker would still learn when a guess was right.
"""
import hashlib
import logging
import unicodedata

from django.contrib import admin
from django.contrib.auth.signals import user_logged_in, user_login_failed
from django.dispatch import receiver
from django.shortcuts import render

from .ratelimit import client_ip, hit, is_blocked, reset

log = logging.getLogger(__name__)

WINDOW = 15 * 60
PER_USER, PER_IP = 5, 20
SCOPE_USER, SCOPE_IP = "admin-login", "admin-login-ip"


def _user_key(request, username):
    """Address + username; the username is hashed so any text the visitor types makes a short, safe key.

    NFKC + casefold like Django's login form (UsernameField normalizes NFKC): otherwise "ａdmin" (fullwidth a)
    would be checked under its own empty counter while Django counts the failure as "admin" (review 2026-12-18).
    """
    name = unicodedata.normalize("NFKC", username).strip().casefold()
    digest = hashlib.sha256(name.encode()).hexdigest()[:16]
    return f"{client_ip(request)}:{digest}"


def _is_admin_login(request):
    return request is not None and request.path.startswith("/admin/")


def login(request, extra_context=None):
    """admin.site.login, refused with 429 while this address (or this address + username) is blocked."""
    if request.method == "POST":
        username = request.POST.get("username", "")
        if is_blocked(SCOPE_IP, client_ip(request), PER_IP) or \
                is_blocked(SCOPE_USER, _user_key(request, username), PER_USER):
            log.warning("admin login blocked ip=%s user=%r", client_ip(request), username[:40])
            context = {**admin.site.each_context(request), "minutes": WINDOW // 60, "is_nav_sidebar_enabled": False}
            return render(request, "admin/too_many_attempts.html", context, status=429)
    return admin.site.login(request, extra_context)


@receiver(user_login_failed)
def count_failure(sender, credentials, request=None, **kwargs):
    if _is_admin_login(request):
        hit(SCOPE_IP, client_ip(request), PER_IP, WINDOW)
        hit(SCOPE_USER, _user_key(request, credentials.get("username", "")), PER_USER, WINDOW)


@receiver(user_logged_in)
def clear_on_success(sender, request=None, user=None, **kwargs):
    """The right password clears this username's count (not the address's: that one guards other names)."""
    if _is_admin_login(request) and user is not None:
        reset(SCOPE_USER, _user_key(request, user.get_username()))
