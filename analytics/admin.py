from django.contrib import admin
from django.core.exceptions import PermissionDenied
from django.template.response import TemplateResponse

from . import report
from .models import Event


@admin.register(Event)
class StatisticsAdmin(admin.ModelAdmin):
    """F15: the "Statistika" page in the admin. Instead of a list of raw rows it shows the report:
    totals per day and the top-10 search words. Rows are written only by the site and the bot; nobody adds,
    edits or deletes them here (old rows go by `prune_events`)."""

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        if not self.has_view_permission(request):
            raise PermissionDenied
        try:
            days = int(request.GET.get("days", report.PERIODS[0]))
        except ValueError:
            days = report.PERIODS[0]
        if days not in report.PERIODS:
            days = report.PERIODS[0]
        rows, totals = report.daily(days)
        context = {
            **self.admin_site.each_context(request),
            "opts": self.model._meta,
            "title": "Statistika",
            "days": days,
            "periods": report.PERIODS,
            "columns": [Event.Type(c).label for c in report.COLUMNS],
            "rows": rows,
            "totals": totals,
            "top": report.top_queries(days),
            **(extra_context or {}),
        }
        return TemplateResponse(request, "admin/analytics/report.html", context)
