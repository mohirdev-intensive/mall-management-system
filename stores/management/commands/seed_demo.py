from django.core.management import call_command
from django.core.management.base import BaseCommand

from promos import demo as demo_promos
from promos.models import Promotion
from stores.models import Store


class Command(BaseCommand):
    help = ("Load the demo mall (fixtures/demo.json) and demo promotions, each only into an empty table. "
            "Safe to run on every deploy.")

    def handle(self, *args, **options):
        # Render free has no shell, so build.sh runs this. Loading only into an empty table means
        # a later deploy never overwrites what the admin (Stage 3) has changed.
        if Store.objects.exists():
            self.stdout.write("Stores exist, demo data not loaded")
        else:
            call_command("loaddata", "demo", verbosity=0)
            self.stdout.write(self.style.SUCCESS(f"Demo data loaded: {Store.objects.count()} stores"))
        # Checked separately: the live database already has stores (0.1.0) but no promotions yet.
        if Promotion.objects.exists():
            self.stdout.write("Promotions exist, demo promotions not loaded")
        else:
            self.stdout.write(self.style.SUCCESS(f"Demo promotions loaded: {demo_promos.load()}"))
