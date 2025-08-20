# api/admin.py
from django.contrib import admin
from django.db.models import Count, Max
from django.utils.html import format_html

from .models import PredictionRequest


@admin.register(PredictionRequest)
class PredictionRequestAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "requested_at", "lat", "lon", "date", "result_flag", "summary_short")
    list_filter = ("user", "requested_at", "date")
    search_fields = ("user__username",)
    ordering = ("-requested_at",)

    def result_flag(self, obj):
        try:
            return "Rain" if obj.prediction_result and obj.prediction_result.get("will_rain") else "No rain"
        except Exception:
            return "—"
    result_flag.short_description = "Result"

    def summary_short(self, obj):
        try:
            if isinstance(obj.prediction_result, dict):
                s = obj.prediction_result.get("summary")
                if s:
                    return (s[:60] + "…") if len(s) > 60 else s
            return str(obj.prediction_result)[:60]
        except Exception:
            return "—"
    summary_short.short_description = "Summary"

    # --- EXTRA: show a "User Stats" column right inside admin ---
    def changelist_view(self, request, extra_context=None):
        # Aggregate user stats for sidebar
        qs = (
            PredictionRequest.objects
            .values("user__username")
            .annotate(total=Count("id"), last=Max("requested_at"))
            .order_by("-total")
        )
        extra_context = extra_context or {}
        extra_context["user_stats"] = qs
        return super().changelist_view(request, extra_context=extra_context)

    def changelist_view_stats(self, request):
        """This method is optional if you want to render stats in the list display."""
        pass
