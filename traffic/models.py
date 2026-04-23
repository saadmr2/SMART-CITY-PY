from django.db import models


class Route(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    total_distance_km = models.DecimalField(max_digits=8, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Intersection(models.Model):
    name = models.CharField(max_length=200)
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    routes = models.ManyToManyField(Route, related_name='intersections', blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Lane(models.Model):
    DIRECTION_CHOICES = [
        ('N', 'North'), ('S', 'South'), ('E', 'East'), ('W', 'West'),
        ('NE', 'Northeast'), ('NW', 'Northwest'), ('SE', 'Southeast'), ('SW', 'Southwest'),
    ]

    intersection = models.ForeignKey(Intersection, on_delete=models.CASCADE, related_name='lanes')
    number = models.PositiveIntegerField()
    direction = models.CharField(max_length=2, choices=DIRECTION_CHOICES)
    speed_limit_kmh = models.PositiveIntegerField(default=50)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['intersection', 'number']
        unique_together = ['intersection', 'number']

    def __str__(self):
        return f"Lane {self.number} ({self.get_direction_display()}) @ {self.intersection}"
