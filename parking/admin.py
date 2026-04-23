from django.contrib import admin
from .models import ParkingLot, EVChargingStation, ParkingRecord


class EVStationInline(admin.TabularInline):
    model = EVChargingStation
    extra = 1


@admin.register(ParkingLot)
class ParkingLotAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'total_spots', 'available_spots', 'has_ev_charging', 'is_active']
    list_filter = ['has_ev_charging', 'is_active']
    search_fields = ['name', 'location']
    inlines = [EVStationInline]


@admin.register(EVChargingStation)
class EVChargingStationAdmin(admin.ModelAdmin):
    list_display = ['parking_lot', 'station_number', 'status', 'power_kw', 'connector_type']
    list_filter = ['status', 'connector_type']


@admin.register(ParkingRecord)
class ParkingRecordAdmin(admin.ModelAdmin):
    list_display = ['vehicle', 'parking_lot', 'entry_time', 'exit_time', 'fee_paid']
    list_filter = ['parking_lot']
    search_fields = ['vehicle__plate_number']
