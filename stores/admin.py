from xml.etree.ElementTree import ParseError

from django import forms
from django.contrib import admin
from django.contrib.admin.models import ADDITION, CHANGE, DELETION, LogEntry
from django.utils.html import format_html

from .floormap import load as load_plan
from .models import Category, Floor, Store
from .pictures import PictureAdminMixin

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
class StoreAdmin(PictureAdminMixin, admin.ModelAdmin):
    form = StoreAdminForm
    list_display = ["name", "category", "floor", "zone_id", "opens_at", "closes_at", "is_active"]
    list_filter = ["floor", "category", "is_active"]
    search_fields = ["name", "sells"]  # also used by the store autocomplete in promos admin
    prepopulated_fields = {"slug": ["name"]}


@admin.register(LogEntry)
class AuditLogAdmin(admin.ModelAdmin):
    """F14 audit log: who changed what and when. Django's admin writes a LogEntry on every add, change and
    delete; this page only shows them. Nobody edits or deletes history, not even a superuser: a log the
    person it records can rewrite proves nothing."""
    list_display = ["action_time", "user", "action", "content_type", "object_link", "change_message_text"]
    list_filter = ["action_flag", "content_type", "user"]
    search_fields = ["object_repr", "change_message", "user__username"]
    date_hierarchy = "action_time"
    list_select_related = ["user", "content_type"]
    ordering = ["-action_time"]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    @admin.display(description="Amal", ordering="action_flag")
    def action(self, obj):
        return {ADDITION: "Qo'shildi", CHANGE: "O'zgartirildi", DELETION: "O'chirildi"}.get(obj.action_flag, "?")

    @admin.display(description="Obyekt", ordering="object_repr")
    def object_link(self, obj):
        """A link to the object while it still exists; a deleted one keeps only its name."""
        if obj.action_flag != DELETION and obj.get_admin_url():
            return format_html('<a href="{}">{}</a>', obj.get_admin_url(), obj.object_repr)
        return obj.object_repr

    @admin.display(description="Nima o'zgardi")
    def change_message_text(self, obj):
        return obj.get_change_message()
