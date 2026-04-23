from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from smartcity.permissions import admin_required
from .models import Vehicle, PriorityVehicle
from .forms import VehicleForm, PriorityVehicleForm


@login_required
def vehicle_list(request):
    qs = Vehicle.objects.select_related('current_route').all()
    q = request.GET.get('q', '')
    vtype = request.GET.get('type', '')
    status = request.GET.get('status', '')
    if q:
        qs = qs.filter(Q(plate_number__icontains=q) | Q(owner_name__icontains=q) | Q(brand__icontains=q) | Q(model__icontains=q) | Q(destination__icontains=q))
    if vtype:
        qs = qs.filter(vehicle_type=vtype)
    if status:
        qs = qs.filter(operational_status=status)
    return render(request, 'vehicles/vehicle_list.html', {
        'vehicles': qs, 'q': q, 'vtype': vtype, 'status': status,
        'type_choices': Vehicle.TYPE_CHOICES, 'status_choices': Vehicle.STATUS_CHOICES,
    })


@login_required
def vehicle_detail(request, pk):
    return render(request, 'vehicles/vehicle_detail.html', {'vehicle': get_object_or_404(Vehicle.objects.select_related('current_route'), pk=pk)})


@admin_required
def vehicle_create(request):
    form = VehicleForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Vehicle registered successfully.')
        return redirect('vehicles:vehicle_list')
    return render(request, 'vehicles/vehicle_form.html', {'form': form, 'title': 'Register Vehicle'})


@admin_required
def vehicle_edit(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    form = VehicleForm(request.POST or None, instance=vehicle)
    if form.is_valid():
        form.save()
        messages.success(request, 'Vehicle updated.')
        return redirect('vehicles:vehicle_detail', pk=pk)
    return render(request, 'vehicles/vehicle_form.html', {'form': form, 'title': 'Edit Vehicle', 'object': vehicle})


@admin_required
def vehicle_delete(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == 'POST':
        vehicle.delete()
        messages.success(request, 'Vehicle removed.')
        return redirect('vehicles:vehicle_list')
    return render(request, 'vehicles/confirm_delete.html', {'object': vehicle, 'type': 'Vehicle'})


@login_required
def priority_list(request):
    qs = PriorityVehicle.objects.select_related('vehicle').all()
    ptype = request.GET.get('type', '')
    mission_status = request.GET.get('mission_status', '')
    if ptype:
        qs = qs.filter(priority_type=ptype)
    if mission_status:
        qs = qs.filter(mission_status=mission_status)
    return render(request, 'vehicles/priority_list.html', {
        'priorities': qs,
        'ptype': ptype,
        'mission_status': mission_status,
        'type_choices': PriorityVehicle.TYPE_CHOICES,
        'mission_status_choices': PriorityVehicle.MISSION_STATUS_CHOICES,
    })


@login_required
def priority_detail(request, pk):
    return render(request, 'vehicles/priority_detail.html', {'pv': get_object_or_404(PriorityVehicle.objects.select_related('vehicle'), pk=pk)})


@admin_required
def priority_create(request):
    form = PriorityVehicleForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Priority vehicle registered.')
        return redirect('vehicles:priority_list')
    return render(request, 'vehicles/priority_form.html', {'form': form, 'title': 'Add Priority Vehicle'})


@admin_required
def priority_edit(request, pk):
    pv = get_object_or_404(PriorityVehicle, pk=pk)
    form = PriorityVehicleForm(request.POST or None, instance=pv)
    if form.is_valid():
        form.save()
        messages.success(request, 'Priority vehicle updated.')
        return redirect('vehicles:priority_detail', pk=pk)
    return render(request, 'vehicles/priority_form.html', {'form': form, 'title': 'Edit Priority Vehicle', 'object': pv})


@admin_required
def priority_delete(request, pk):
    pv = get_object_or_404(PriorityVehicle, pk=pk)
    if request.method == 'POST':
        pv.delete()
        messages.success(request, 'Priority vehicle removed.')
        return redirect('vehicles:priority_list')
    return render(request, 'vehicles/confirm_delete.html', {'object': pv, 'type': 'Priority Vehicle'})
