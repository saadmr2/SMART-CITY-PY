from django.db import models
from traffic.models import Route
from vehicles.models import Vehicle


class Incident(models.Model):
    TYPE_CHOICES = [
        ('accident', 'Accident'),
        ('breakdown', 'Vehicle Breakdown'),
        ('roadwork', 'Roadwork'),
        ('flooding', 'Flooding'),
        ('fire', 'Fire'),
        ('police', 'Police Operation'),
        ('protest', 'Protest / Blockade'),
        ('other', 'Other'),
    ]
    SEVERITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    incident_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='other')
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES, default='medium')
    location = models.CharField(max_length=300)
    route = models.ForeignKey(Route, on_delete=models.SET_NULL, null=True, blank=True, related_name='incidents')
    affected_routes = models.ManyToManyField(Route, related_name='affected_incidents', blank=True)
    impacted_vehicles = models.ManyToManyField(Vehicle, related_name='impacted_incidents', blank=True)
    estimated_duration_minutes = models.PositiveIntegerField(null=True, blank=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='open')
    reported_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-reported_at']

    def __str__(self):
        return f"[{self.severity.upper()}] {self.title}"


class Rerouting(models.Model):
    incident = models.ForeignKey(Incident, on_delete=models.CASCADE, related_name='reroutings')
    original_route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='original_reroutings')
    alternative_route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='alternative_reroutings')
    reason = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Rerouting: {self.original_route} → {self.alternative_route} (Incident: {self.incident})"
