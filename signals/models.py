from django.db import models
from traffic.models import Intersection, Lane


class TrafficLight(models.Model):
    STATE_CHOICES = [
        ('red', 'Red'),
        ('yellow', 'Yellow'),
        ('green', 'Green'),
    ]
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('maintenance', 'Under Maintenance'),
        ('fault', 'Fault'),
    ]
    MODE_CHOICES = [
        ('fixed', 'Fixed'),
        ('adaptive', 'Adaptive'),
    ]

    intersection = models.ForeignKey(Intersection, on_delete=models.CASCADE, related_name='traffic_lights')
    lane = models.ForeignKey(Lane, on_delete=models.SET_NULL, null=True, blank=True, related_name='traffic_lights')
    current_state = models.CharField(max_length=10, choices=STATE_CHOICES, default='red')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='active')
    operation_mode = models.CharField(max_length=10, choices=MODE_CHOICES, default='fixed')
    green_duration_sec = models.PositiveIntegerField(default=30)
    yellow_duration_sec = models.PositiveIntegerField(default=5)
    red_duration_sec = models.PositiveIntegerField(default=30)
    last_changed = models.DateTimeField(auto_now=True)
    installed_at = models.DateField()

    class Meta:
        ordering = ['intersection', 'lane']

    def __str__(self):
        lane_label = self.lane.number if self.lane else 'All'
        return f"Light @ {self.intersection} – Lane {lane_label} [{self.current_state.upper()}]"

    @property
    def cycle_duration_sec(self):
        return self.green_duration_sec + self.yellow_duration_sec + self.red_duration_sec


class TrafficLightHistory(models.Model):
    traffic_light = models.ForeignKey(TrafficLight, on_delete=models.CASCADE, related_name='history')
    previous_state = models.CharField(max_length=10)
    new_state = models.CharField(max_length=10)
    changed_at = models.DateTimeField(auto_now_add=True)
    changed_by = models.CharField(max_length=100, blank=True, default='system')

    class Meta:
        ordering = ['-changed_at']

    def __str__(self):
        return f"{self.traffic_light} – {self.previous_state}→{self.new_state} at {self.changed_at:%Y-%m-%d %H:%M}"
