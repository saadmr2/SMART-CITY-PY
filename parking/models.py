from django.db import models
from vehicles.models import Vehicle


class ParkingLot(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=300)
    total_spots = models.PositiveIntegerField()
    available_spots = models.PositiveIntegerField()
    has_ev_charging = models.BooleanField(default=False)
    hourly_rate = models.DecimalField(max_digits=6, decimal_places=2, default=0.00)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.available_spots}/{self.total_spots} free)"

    @property
    def occupancy_percent(self):
        if self.total_spots == 0:
            return 0
        used = self.total_spots - self.available_spots
        return round((used / self.total_spots) * 100, 1)


class EVChargingStation(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('occupied', 'Occupied'),
        ('maintenance', 'Maintenance'),
        ('fault', 'Fault'),
    ]

    parking_lot = models.ForeignKey(ParkingLot, on_delete=models.CASCADE, related_name='ev_stations')
    station_number = models.PositiveIntegerField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='available')
    power_kw = models.DecimalField(max_digits=6, decimal_places=2, default=22.0)
    connector_type = models.CharField(max_length=50, default='Type 2')

    class Meta:
        ordering = ['parking_lot', 'station_number']
        unique_together = ['parking_lot', 'station_number']

    def __str__(self):
        return f"EV Station #{self.station_number} @ {self.parking_lot.name} [{self.status}]"


class ParkingRecord(models.Model):
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='parking_records')
    parking_lot = models.ForeignKey(ParkingLot, on_delete=models.CASCADE, related_name='records')
    entry_time = models.DateTimeField()
    exit_time = models.DateTimeField(null=True, blank=True)
    fee_paid = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)

    class Meta:
        ordering = ['-entry_time']

    def __str__(self):
        return f"{self.vehicle.plate_number} @ {self.parking_lot.name} – {self.entry_time:%Y-%m-%d %H:%M}"
