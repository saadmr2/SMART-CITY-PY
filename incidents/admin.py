from django.contrib import admin
from .models import Incident, Rerouting


@admin.register(Incident)
class IncidentAdmin(admin.ModelAdmin):
    list_display = ['title', 'incident_type', 'severity', 'status', 'route', 'estimated_duration_minutes', 'reported_at']
    list_filter = ['incident_type', 'severity', 'status']
    search_fields = ['title', 'location', 'description']
    filter_horizontal = ['affected_routes', 'impacted_vehicles']


@admin.register(Rerouting)
class ReroutingAdmin(admin.ModelAdmin):
    list_display = ['incident', 'original_route', 'alternative_route', 'is_active', 'created_at']
    list_filter = ['is_active']
    search_fields = ['incident__title', 'original_route__name', 'alternative_route__name']
