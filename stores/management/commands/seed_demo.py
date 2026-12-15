from django.core.management import call_command
from django.core.management.base import BaseCommand

from stores.models import Store


class Command(BaseCommand):
    help = "Load the demo mall (fixtures/demo.json) only if there are no stores yet. Safe to run on every deploy."

    def handle(self, *args, **options):
        # Render free has no shell, so build.sh runs this. Loading only into an empty table means
        # a later deploy never overwrites what the admin (Stage 3) has changed.
        if Store.objects.exists():
            self.stdout.write("Stores exist, demo data not loaded")
            return
        call_command("loaddata", "demo", verbosity=0)
        self.stdout.write(self.style.SUCCESS(f"Demo data loaded: {Store.objects.count()} stores"))
