from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from smartcity.permissions import admin_required
from .models import Incident, Rerouting
from .forms import IncidentForm, ReroutingForm


@login_required
def incident_list(request):
    qs = Incident.objects.select_related('route').prefetch_related('affected_routes', 'impacted_vehicles').all()
    q = request.GET.get('q', '')
    severity = request.GET.get('severity', '')
    status = request.GET.get('status', '')
    itype = request.GET.get('type', '')
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(location__icontains=q) | Q(description__icontains=q))
    if severity:
        qs = qs.filter(severity=severity)
    if status:
        qs = qs.filter(status=status)
    if itype:
        qs = qs.filter(incident_type=itype)
    return render(request, 'incidents/incident_list.html', {
        'incidents': qs,
        'q': q, 'severity': severity, 'status': status, 'itype': itype,
        'severity_choices': Incident.SEVERITY_CHOICES,
        'status_choices': Incident.STATUS_CHOICES,
        'type_choices': Incident.TYPE_CHOICES,
    })


@login_required
def incident_detail(request, pk):
    return render(request, 'incidents/incident_detail.html', {'incident': get_object_or_404(Incident.objects.select_related('route').prefetch_related('affected_routes', 'impacted_vehicles'), pk=pk)})


@admin_required
def incident_create(request):
    form = IncidentForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Incident reported.')
        return redirect('incidents:incident_list')
    return render(request, 'incidents/incident_form.html', {'form': form, 'title': 'Report Incident'})


@admin_required
def incident_edit(request, pk):
    incident = get_object_or_404(Incident, pk=pk)
    form = IncidentForm(request.POST or None, instance=incident)
    if form.is_valid():
        form.save()
        messages.success(request, 'Incident updated.')
        return redirect('incidents:incident_detail', pk=pk)
    return render(request, 'incidents/incident_form.html', {'form': form, 'title': 'Edit Incident', 'object': incident})


@admin_required
def incident_delete(request, pk):
    incident = get_object_or_404(Incident, pk=pk)
    if request.method == 'POST':
        incident.delete()
        messages.success(request, 'Incident deleted.')
        return redirect('incidents:incident_list')
    return render(request, 'incidents/confirm_delete.html', {'object': incident, 'type': 'Incident'})


@login_required
def rerouting_list(request):
    return render(request, 'incidents/rerouting_list.html', {'reroutings': Rerouting.objects.select_related('incident', 'original_route', 'alternative_route').all()})


@login_required
def rerouting_detail(request, pk):
    return render(request, 'incidents/rerouting_detail.html', {'rerouting': get_object_or_404(Rerouting, pk=pk)})


@admin_required
def rerouting_create(request):
    form = ReroutingForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Rerouting created.')
        return redirect('incidents:rerouting_list')
    return render(request, 'incidents/rerouting_form.html', {'form': form, 'title': 'Create Rerouting'})


@admin_required
def rerouting_edit(request, pk):
    rerouting = get_object_or_404(Rerouting, pk=pk)
    form = ReroutingForm(request.POST or None, instance=rerouting)
    if form.is_valid():
        form.save()
        messages.success(request, 'Rerouting updated.')
        return redirect('incidents:rerouting_detail', pk=pk)
    return render(request, 'incidents/rerouting_form.html', {'form': form, 'title': 'Edit Rerouting', 'object': rerouting})


@admin_required
def rerouting_delete(request, pk):
    rerouting = get_object_or_404(Rerouting, pk=pk)
    if request.method == 'POST':
        rerouting.delete()
        messages.success(request, 'Rerouting removed.')
        return redirect('incidents:rerouting_list')
    return render(request, 'incidents/confirm_delete.html', {'object': rerouting, 'type': 'Rerouting'})
