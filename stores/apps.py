from django.apps import AppConfig


class StoresConfig(AppConfig):
    name = 'stores'

    def ready(self):
        # Registers the admin-login rate limit's signal receivers at startup, not only when urls.py happens to be
        # imported first (independent review 2026-12-18). goodbuy is the project package, not an app.
        from goodbuy import adminlogin  # noqa: F401
