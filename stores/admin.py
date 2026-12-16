from django.contrib import admin

from .models import Category, Floor, Store


@admin.register(Floor)
class FloorAdmin(admin.ModelAdmin):
    list_display = ["number", "name", "svg"]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name_uz", "name_ru", "icon", "order"]
    prepopulated_fields = {"slug": ["name_uz"]}


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "floor", "zone_id", "opens_at", "closes_at", "is_active"]
    list_filter = ["floor", "category", "is_active"]
    search_fields = ["name", "sells"]  # also used by the store autocomplete in promos admin
    prepopulated_fields = {"slug": ["name"]}
