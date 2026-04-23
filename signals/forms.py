from django import forms
from .models import TrafficLight, TrafficLightHistory


class TrafficLightForm(forms.ModelForm):
    class Meta:
        model = TrafficLight
        fields = [
            'intersection', 'lane', 'current_state', 'status', 'operation_mode',
            'green_duration_sec', 'yellow_duration_sec', 'red_duration_sec', 'installed_at'
        ]
        widgets = {
            'intersection': forms.Select(attrs={'class': 'form-select'}),
            'lane': forms.Select(attrs={'class': 'form-select'}),
            'current_state': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'operation_mode': forms.Select(attrs={'class': 'form-select'}),
            'green_duration_sec': forms.NumberInput(attrs={'class': 'form-control', 'min': '5'}),
            'yellow_duration_sec': forms.NumberInput(attrs={'class': 'form-control', 'min': '3'}),
            'red_duration_sec': forms.NumberInput(attrs={'class': 'form-control', 'min': '5'}),
            'installed_at': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

    def clean(self):
        cleaned = super().clean()
        green = cleaned.get('green_duration_sec')
        yellow = cleaned.get('yellow_duration_sec')
        red = cleaned.get('red_duration_sec')
        if green and green < 5:
            self.add_error('green_duration_sec', 'Green phase must be at least 5 seconds.')
        if yellow and yellow < 3:
            self.add_error('yellow_duration_sec', 'Yellow phase must be at least 3 seconds.')
        if red and red < 5:
            self.add_error('red_duration_sec', 'Red phase must be at least 5 seconds.')
        return cleaned


class TrafficLightHistoryForm(forms.ModelForm):
    class Meta:
        model = TrafficLightHistory
        fields = ['traffic_light', 'previous_state', 'new_state', 'changed_by']
        widgets = {
            'traffic_light': forms.Select(attrs={'class': 'form-select'}),
            'previous_state': forms.TextInput(attrs={'class': 'form-control'}),
            'new_state': forms.TextInput(attrs={'class': 'form-control'}),
            'changed_by': forms.TextInput(attrs={'class': 'form-control'}),
        }
