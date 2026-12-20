from django.contrib import admin
from django.utils import timezone

from stores.pictures import PictureAdminMixin

from .models import Promotion


class StatusFilter(admin.SimpleListFilter):
    title = "holat"
    parameter_name = "holat"

    def lookups(self, request, model_admin):
        return [("current", "Hozir ko'rinadi"), ("future", "Hali boshlanmagan"), ("ended", "Tugagan")]

    def queryset(self, request, queryset):
        now = timezone.now()
        if self.value() == "current":
            return queryset.filter(starts_at__lte=now, ends_at__gte=now)
        if self.value() == "future":
            return queryset.filter(starts_at__gt=now)
        if self.value() == "ended":
            return queryset.filter(ends_at__lt=now)
        return queryset


@admin.register(Promotion)
class PromotionAdmin(PictureAdminMixin, admin.ModelAdmin):
    list_display = ["title_uz", "store", "starts_at", "ends_at", "is_visible"]
    list_filter = [StatusFilter, "store"]
    search_fields = ["title_uz", "title_ru", "store__name"]
    autocomplete_fields = ["store"]

    @admin.display(boolean=True, description="Ko'rinadi")
    def is_visible(self, obj):
        return obj.is_current()
