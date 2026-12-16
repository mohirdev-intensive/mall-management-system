"""Give the demo stores that share a category their own photo (static/img/store/).

The live database got its stores from fixtures/demo.json before these photos existed, and seed_demo
never reloads a filled table, so this sets them once. Only an empty photo is filled: a photo the admin
has set is kept. A fresh database gets the same paths from demo.json.
"""
from django.db import migrations

SLUGS = ["classic-men", "sport-step", "gadget-uy", "milliy-taom", "atir-dunyosi", "kichkintoy", "gulzor"]


def set_photos(apps, schema_editor):
    Store = apps.get_model("stores", "Store")
    for slug in SLUGS:
        Store.objects.filter(slug=slug, photo="").update(photo=f"img/store/{slug}.webp")


def unset_photos(apps, schema_editor):
    Store = apps.get_model("stores", "Store")
    for slug in SLUGS:
        Store.objects.filter(slug=slug, photo=f"img/store/{slug}.webp").update(photo="")


class Migration(migrations.Migration):
    dependencies = [("stores", "0001_initial")]
    operations = [migrations.RunPython(set_photos, unset_photos)]
