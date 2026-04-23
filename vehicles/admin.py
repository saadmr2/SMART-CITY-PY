from django.contrib import admin
from .models import Vehicle, PriorityVehicle


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ['plate_number', 'vehicle_type', 'operational_status', 'owner_name', 'brand', 'model', 'year', 'current_route', 'battery_level', 'is_active']
    list_filter = ['vehicle_type', 'operational_status', 'is_active', 'year']
    search_fields = ['plate_number', 'owner_name', 'brand', 'model', 'destination', 'start_point']


@admin.register(PriorityVehicle)
class PriorityVehicleAdmin(admin.ModelAdmin):
    list_display = ['badge_number', 'priority_type', 'department', 'priority_level', 'mission_status', 'vehicle']
    list_filter = ['priority_type', 'priority_level', 'mission_status']
    search_fields = ['badge_number', 'department', 'vehicle__plate_number', 'mission_title']
