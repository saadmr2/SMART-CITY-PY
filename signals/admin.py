from django.contrib import admin
from .models import TrafficLight, TrafficLightHistory


class HistoryInline(admin.TabularInline):
    model = TrafficLightHistory
    extra = 0
    readonly_fields = ['previous_state', 'new_state', 'changed_at', 'changed_by']
    can_delete = False


@admin.register(TrafficLight)
class TrafficLightAdmin(admin.ModelAdmin):
    list_display = ['intersection', 'lane', 'current_state', 'operation_mode', 'status', 'last_changed']
    list_filter = ['current_state', 'operation_mode', 'status']
    search_fields = ['intersection__name']
    inlines = [HistoryInline]


@admin.register(TrafficLightHistory)
class TrafficLightHistoryAdmin(admin.ModelAdmin):
    list_display = ['traffic_light', 'previous_state', 'new_state', 'changed_at', 'changed_by']
    list_filter = ['new_state']
    readonly_fields = ['changed_at']
