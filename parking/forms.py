from django import forms
from .models import ParkingLot, EVChargingStation, ParkingRecord


class ParkingLotForm(forms.ModelForm):
    class Meta:
        model = ParkingLot
        fields = ['name', 'location', 'total_spots', 'available_spots', 'has_ev_charging', 'hourly_rate', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'total_spots': forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
            'available_spots': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'has_ev_charging': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'hourly_rate': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean(self):
        cleaned = super().clean()
        total = cleaned.get('total_spots')
        available = cleaned.get('available_spots')
        if total is not None and available is not None and available > total:
            self.add_error('available_spots', "Available spots cannot exceed total spots.")
        return cleaned


class EVChargingStationForm(forms.ModelForm):
    class Meta:
        model = EVChargingStation
        fields = ['parking_lot', 'station_number', 'status', 'power_kw', 'connector_type']
        widgets = {
            'parking_lot': forms.Select(attrs={'class': 'form-select'}),
            'station_number': forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'power_kw': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '1'}),
            'connector_type': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def clean_power_kw(self):
        power = self.cleaned_data.get('power_kw')
        if power and power <= 0:
            raise forms.ValidationError("Power must be a positive value.")
        return power


class ParkingRecordForm(forms.ModelForm):
    class Meta:
        model = ParkingRecord
        fields = ['vehicle', 'parking_lot', 'entry_time', 'exit_time', 'fee_paid']
        widgets = {
            'vehicle': forms.Select(attrs={'class': 'form-select'}),
            'parking_lot': forms.Select(attrs={'class': 'form-select'}),
            'entry_time': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'exit_time': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'fee_paid': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
        }

    def clean(self):
        cleaned = super().clean()
        entry = cleaned.get('entry_time')
        exit_ = cleaned.get('exit_time')
        if entry and exit_ and exit_ <= entry:
            self.add_error('exit_time', "Exit time must be after entry time.")
        return cleaned
