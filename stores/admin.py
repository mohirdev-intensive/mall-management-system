from xml.etree.ElementTree import ParseError

from django import forms
from django.contrib import admin

from .floormap import load as load_plan
from .models import Category, Floor, Store

# F11/F12: one admin, Uzbek labels (the mall's staff read Uzbek; the public site has its own languages)
admin.site.site_header = "GoodBuy boshqaruvi"
admin.site.site_title = "GoodBuy admin"
admin.site.index_title = "Ma'lumotlar"


def zone_choices(current=None):
    """Free shop zones of every floor plan, grouped by floor, plus the store's own zone.

    Taken zones are left out, so the admin cannot pick one by mistake; the unique zone_id still guards it.
    """
    taken = set(Store.objects.values_list("zone_id", flat=True)) - {current}
    groups = [("", "— zonani tanlang —")]
    for floor in Floor.objects.all():
        try:
            zones = load_plan(floor.svg).zones
        except (OSError, ParseError):
            continue  # Store.clean() reports the broken floor
        free = [(z, z) for z in sorted(zones) if z not in taken]
        if free:
            groups.append((str(floor), free))
    return groups


class StoreAdminForm(forms.ModelForm):
    zone_id = forms.ChoiceField(label="Zona", help_text="Xaritadagi bo'sh do'kon joyi. Zona tanlangan qavatda bo'lishi kerak.")

    class Meta:
        model = Store
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["zone_id"].choices = zone_choices(self.instance.zone_id or None)


@admin.register(Floor)
class FloorAdmin(admin.ModelAdmin):
    list_display = ["number", "name", "svg"]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name_uz", "name_ru", "icon", "order"]
    prepopulated_fields = {"slug": ["name_uz"]}


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    form = StoreAdminForm
    list_display = ["name", "category", "floor", "zone_id", "opens_at", "closes_at", "is_active"]
    list_filter = ["floor", "category", "is_active"]
    search_fields = ["name", "sells"]  # also used by the store autocomplete in promos admin
    prepopulated_fields = {"slug": ["name"]}
