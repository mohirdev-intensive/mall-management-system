"""Create the first admin (superuser) from environment variables, once (Stage 3, F12).

Render's free plan has no Shell, so `createsuperuser` cannot be typed on the server. build.sh runs this
command on every deploy instead:

    DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_PASSWORD  (DJANGO_SUPERUSER_EMAIL optional)

- both empty: nothing happens (the normal case after the first admin exists);
- the user already exists: nothing happens, with or without a password set; the password is NOT changed (an env var left behind must not
  overwrite a password the admin changed in the admin later);
- another active superuser exists: nothing happens, unless DJANGO_SUPERUSER_RECOVER=1. Without this rule, renaming
  the admin would stop the next deploy, or create a second superuser with the old password left on Render
  (independent review 2026-12-20). RECOVER is the way back in when the password is forgotten (docs/DEPLOY.md);
- no such user and only one of the two is set: an error, the build stops (a half-done setup);
- otherwise the superuser is created; the password must pass Django's password validators.
The password is never printed. Remove DJANGO_SUPERUSER_PASSWORD from Render once the admin can log in.
"""
import os

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Create the superuser from DJANGO_SUPERUSER_* environment variables if it does not exist yet."

    def handle(self, *args, **options):
        username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "").strip()
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD", "")
        email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "").strip()
        if not username and not password:
            self.stdout.write("ensure_admin: no DJANGO_SUPERUSER_* set, skipped")
            return

        # Before the "both are needed" check: docs/DEPLOY.md says to delete only the password after the first login
        User = get_user_model()
        if username and User.objects.filter(username=username).exists():
            self.stdout.write(f"ensure_admin: user {username!r} exists, nothing changed")
            return
        if (User.objects.filter(is_superuser=True, is_active=True).exists()
                and os.environ.get("DJANGO_SUPERUSER_RECOVER", "").strip() != "1"):
            self.stdout.write("ensure_admin: another superuser exists, nothing changed "
                              "(forgotten password: set DJANGO_SUPERUSER_RECOVER=1, docs/DEPLOY.md)")
            return
        if not username or not password:
            raise CommandError("ensure_admin: set both DJANGO_SUPERUSER_USERNAME and DJANGO_SUPERUSER_PASSWORD")
        user = User(username=username, email=email)
        try:
            validate_password(password, user)
        except ValidationError as e:
            raise CommandError("ensure_admin: password rejected: " + " ".join(e.messages)) from None
        User.objects.create_superuser(username=username, email=email, password=password)
        self.stdout.write(f"ensure_admin: superuser {username!r} created")
