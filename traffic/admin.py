from django.contrib import admin
from .models import Route, Intersection, Lane


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ['name', 'total_distance_km', 'is_active', 'created_at']
    list_filter = ['is_active']
    search_fields = ['name', 'description']


class LaneInline(admin.TabularInline):
    model = Lane
    extra = 1


@admin.register(Intersection)
class IntersectionAdmin(admin.ModelAdmin):
    list_display = ['name', 'latitude', 'longitude', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name']
    filter_horizontal = ['routes']
    inlines = [LaneInline]


@admin.register(Lane)
class LaneAdmin(admin.ModelAdmin):
    list_display = ['intersection', 'number', 'direction', 'speed_limit_kmh', 'is_active']
    list_filter = ['direction', 'is_active']
    search_fields = ['intersection__name']
