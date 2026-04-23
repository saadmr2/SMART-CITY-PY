from django import forms
from django.utils import timezone
from .models import Vehicle, PriorityVehicle


class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = [
            'plate_number', 'vehicle_type', 'owner_name', 'brand', 'model', 'year', 'color',
            'average_speed_kmh', 'operational_status', 'current_route', 'start_point',
            'destination', 'battery_level', 'is_active'
        ]
        widgets = {
            'plate_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. AB-123-CD'}),
            'vehicle_type': forms.Select(attrs={'class': 'form-select'}),
            'owner_name': forms.TextInput(attrs={'class': 'form-control'}),
            'brand': forms.TextInput(attrs={'class': 'form-control'}),
            'model': forms.TextInput(attrs={'class': 'form-control'}),
            'year': forms.NumberInput(attrs={'class': 'form-control', 'min': '1900'}),
            'color': forms.TextInput(attrs={'class': 'form-control'}),
            'average_speed_kmh': forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'step': '0.01'}),
            'operational_status': forms.Select(attrs={'class': 'form-select'}),
            'current_route': forms.Select(attrs={'class': 'form-select'}),
            'start_point': forms.TextInput(attrs={'class': 'form-control'}),
            'destination': forms.TextInput(attrs={'class': 'form-control'}),
            'battery_level': forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'max': '100'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean_year(self):
        year = self.cleaned_data.get('year')
        current_year = timezone.now().year
        if year and not (1900 <= year <= current_year + 1):
            raise forms.ValidationError(f"Year must be between 1900 and {current_year + 1}.")
        return year

    def clean_plate_number(self):
        plate = self.cleaned_data.get('plate_number', '').strip().upper()
        if not plate:
            raise forms.ValidationError('Plate number is required.')
        return plate

    def clean_battery_level(self):
        battery = self.cleaned_data.get('battery_level')
        if battery is not None and not (0 <= battery <= 100):
            raise forms.ValidationError('Battery level must be between 0 and 100.')
        return battery


class PriorityVehicleForm(forms.ModelForm):
    class Meta:
        model = PriorityVehicle
        fields = [
            'vehicle', 'priority_type', 'department', 'badge_number', 'contact_number',
            'mission_title', 'mission_origin', 'mission_destination', 'priority_level',
            'mission_status', 'traffic_impact'
        ]
        widgets = {
            'vehicle': forms.Select(attrs={'class': 'form-select'}),
            'priority_type': forms.Select(attrs={'class': 'form-select'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
            'badge_number': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+1234567890'}),
            'mission_title': forms.TextInput(attrs={'class': 'form-control'}),
            'mission_origin': forms.TextInput(attrs={'class': 'form-control'}),
            'mission_destination': forms.TextInput(attrs={'class': 'form-control'}),
            'priority_level': forms.Select(attrs={'class': 'form-select'}),
            'mission_status': forms.Select(attrs={'class': 'form-select'}),
            'traffic_impact': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['vehicle'].queryset = Vehicle.objects.filter(vehicle_type='priority')
