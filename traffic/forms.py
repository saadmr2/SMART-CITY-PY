from django import forms
from .models import Route, Intersection, Lane


class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = ['name', 'description', 'total_distance_km', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Route name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'total_distance_km': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean_total_distance_km(self):
        val = self.cleaned_data.get('total_distance_km')
        if val is not None and val <= 0:
            raise forms.ValidationError("Distance must be greater than 0.")
        return val


class IntersectionForm(forms.ModelForm):
    class Meta:
        model = Intersection
        fields = ['name', 'latitude', 'longitude', 'routes', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'latitude': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.000001'}),
            'longitude': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.000001'}),
            'routes': forms.SelectMultiple(attrs={'class': 'form-select', 'size': '5'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean_latitude(self):
        val = self.cleaned_data.get('latitude')
        if val is not None and not (-90 <= val <= 90):
            raise forms.ValidationError("Latitude must be between -90 and 90.")
        return val

    def clean_longitude(self):
        val = self.cleaned_data.get('longitude')
        if val is not None and not (-180 <= val <= 180):
            raise forms.ValidationError("Longitude must be between -180 and 180.")
        return val


class LaneForm(forms.ModelForm):
    class Meta:
        model = Lane
        fields = ['intersection', 'number', 'direction', 'speed_limit_kmh', 'is_active']
        widgets = {
            'intersection': forms.Select(attrs={'class': 'form-select'}),
            'number': forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
            'direction': forms.Select(attrs={'class': 'form-select'}),
            'speed_limit_kmh': forms.NumberInput(attrs={'class': 'form-control', 'min': '10', 'max': '200'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean_speed_limit_kmh(self):
        val = self.cleaned_data.get('speed_limit_kmh')
        if val is not None and not (10 <= val <= 200):
            raise forms.ValidationError("Speed limit must be between 10 and 200 km/h.")
        return val
