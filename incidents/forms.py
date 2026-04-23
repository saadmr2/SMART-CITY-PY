from django import forms
from .models import Incident, Rerouting


class IncidentForm(forms.ModelForm):
    class Meta:
        model = Incident
        fields = [
            'title', 'description', 'incident_type', 'severity', 'location', 'route',
            'affected_routes', 'impacted_vehicles', 'estimated_duration_minutes', 'status', 'resolved_at'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Brief incident title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'incident_type': forms.Select(attrs={'class': 'form-select'}),
            'severity': forms.Select(attrs={'class': 'form-select'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Street / area description'}),
            'route': forms.Select(attrs={'class': 'form-select'}),
            'affected_routes': forms.SelectMultiple(attrs={'class': 'form-select', 'size': '5'}),
            'impacted_vehicles': forms.SelectMultiple(attrs={'class': 'form-select', 'size': '5'}),
            'estimated_duration_minutes': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'resolved_at': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }

    def clean(self):
        cleaned = super().clean()
        status = cleaned.get('status')
        resolved_at = cleaned.get('resolved_at')
        duration = cleaned.get('estimated_duration_minutes')
        if status == 'resolved' and not resolved_at:
            self.add_error('resolved_at', 'Please provide the resolution time when marking as resolved.')
        if duration is not None and duration < 0:
            self.add_error('estimated_duration_minutes', 'Estimated duration cannot be negative.')
        return cleaned


class ReroutingForm(forms.ModelForm):
    class Meta:
        model = Rerouting
        fields = ['incident', 'original_route', 'alternative_route', 'reason', 'is_active']
        widgets = {
            'incident': forms.Select(attrs={'class': 'form-select'}),
            'original_route': forms.Select(attrs={'class': 'form-select'}),
            'alternative_route': forms.Select(attrs={'class': 'form-select'}),
            'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean(self):
        cleaned = super().clean()
        orig = cleaned.get('original_route')
        alt = cleaned.get('alternative_route')
        if orig and alt and orig == alt:
            raise forms.ValidationError('Original and alternative routes must be different.')
        return cleaned
