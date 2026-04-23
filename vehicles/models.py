from django.db import models
from traffic.models import Route


class Vehicle(models.Model):
    TYPE_CHOICES = [
        ('car', 'Car'),
        ('bus', 'Bus'),
        ('truck', 'Truck'),
        ('motorcycle', 'Motorcycle'),
        ('electric', 'Electric Vehicle'),
        ('priority', 'Priority Vehicle'),
    ]
    STATUS_CHOICES = [
        ('idle', 'Idle'),
        ('in_transit', 'In Transit'),
        ('charging', 'Charging'),
        ('maintenance', 'Maintenance'),
        ('out_of_service', 'Out of Service'),
    ]

    plate_number = models.CharField(max_length=20, unique=True)
    vehicle_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='car')
    owner_name = models.CharField(max_length=200)
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    color = models.CharField(max_length=50)
    average_speed_kmh = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    operational_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='idle')
    current_route = models.ForeignKey(Route, on_delete=models.SET_NULL, null=True, blank=True, related_name='vehicles')
    start_point = models.CharField(max_length=200, blank=True)
    destination = models.CharField(max_length=200, blank=True)
    battery_level = models.PositiveIntegerField(null=True, blank=True, help_text='Only for electric or priority electric vehicles.')
    is_active = models.BooleanField(default=True)
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['plate_number']

    def __str__(self):
        return f"{self.plate_number} – {self.brand} {self.model} ({self.get_vehicle_type_display()})"


class PriorityVehicle(models.Model):
    TYPE_CHOICES = [
        ('ambulance', 'Ambulance'),
        ('police', 'Police'),
        ('firefighter', 'Firefighter'),
        ('military', 'Military'),
        ('government', 'Government'),
    ]
    LEVEL_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    MISSION_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('en_route', 'En Route'),
        ('on_site', 'On Site'),
        ('completed', 'Completed'),
    ]

    vehicle = models.OneToOneField(Vehicle, on_delete=models.CASCADE, related_name='priority_info')
    priority_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    department = models.CharField(max_length=200)
    badge_number = models.CharField(max_length=50, unique=True)
    contact_number = models.CharField(max_length=20, blank=True)
    mission_title = models.CharField(max_length=200, blank=True)
    mission_origin = models.CharField(max_length=200, blank=True)
    mission_destination = models.CharField(max_length=200, blank=True)
    priority_level = models.CharField(max_length=10, choices=LEVEL_CHOICES, default='medium')
    mission_status = models.CharField(max_length=20, choices=MISSION_STATUS_CHOICES, default='pending')
    traffic_impact = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ['badge_number']

    def __str__(self):
        return f"{self.get_priority_type_display()} – {self.badge_number} ({self.vehicle.plate_number})"
