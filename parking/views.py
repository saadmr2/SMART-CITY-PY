from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from smartcity.permissions import admin_required
from .models import ParkingLot, EVChargingStation, ParkingRecord
from .forms import ParkingLotForm, EVChargingStationForm, ParkingRecordForm


# ── Parking Lots ──────────────────────────────────────────────────────────────

@login_required
def lot_list(request):
    return render(request, 'parking/lot_list.html', {'lots': ParkingLot.objects.all()})


@login_required
def lot_detail(request, pk):
    lot = get_object_or_404(ParkingLot, pk=pk)
    return render(request, 'parking/lot_detail.html', {
        'lot':      lot,
        'stations': lot.ev_stations.all(),
        'records':  lot.records.select_related('vehicle').all()[:10],
    })


@admin_required
def lot_create(request):
    form = ParkingLotForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Parking lot created.")
        return redirect('parking:lot_list')
    return render(request, 'parking/lot_form.html', {'form': form, 'title': 'Add Parking Lot'})


@admin_required
def lot_edit(request, pk):
    lot = get_object_or_404(ParkingLot, pk=pk)
    form = ParkingLotForm(request.POST or None, instance=lot)
    if form.is_valid():
        form.save()
        messages.success(request, "Parking lot updated.")
        return redirect('parking:lot_detail', pk=pk)
    return render(request, 'parking/lot_form.html', {'form': form, 'title': 'Edit Parking Lot', 'object': lot})


@admin_required
def lot_delete(request, pk):
    lot = get_object_or_404(ParkingLot, pk=pk)
    if request.method == 'POST':
        lot.delete()
        messages.success(request, "Parking lot deleted.")
        return redirect('parking:lot_list')
    return render(request, 'parking/confirm_delete.html', {'object': lot, 'type': 'Parking Lot'})


# ── EV Charging Stations ──────────────────────────────────────────────────────

@login_required
def ev_list(request):
    return render(request, 'parking/ev_list.html',
                  {'stations': EVChargingStation.objects.select_related('parking_lot').all()})


@login_required
def ev_detail(request, pk):
    return render(request, 'parking/ev_detail.html',
                  {'station': get_object_or_404(EVChargingStation, pk=pk)})


@admin_required
def ev_create(request):
    form = EVChargingStationForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "EV charging station added.")
        return redirect('parking:ev_list')
    return render(request, 'parking/ev_form.html', {'form': form, 'title': 'Add EV Charging Station'})


@admin_required
def ev_edit(request, pk):
    station = get_object_or_404(EVChargingStation, pk=pk)
    form = EVChargingStationForm(request.POST or None, instance=station)
    if form.is_valid():
        form.save()
        messages.success(request, "EV station updated.")
        return redirect('parking:ev_detail', pk=pk)
    return render(request, 'parking/ev_form.html',
                  {'form': form, 'title': 'Edit EV Station', 'object': station})


@admin_required
def ev_delete(request, pk):
    station = get_object_or_404(EVChargingStation, pk=pk)
    if request.method == 'POST':
        station.delete()
        messages.success(request, "EV station removed.")
        return redirect('parking:ev_list')
    return render(request, 'parking/confirm_delete.html', {'object': station, 'type': 'EV Station'})


# ── Parking Records ───────────────────────────────────────────────────────────

@login_required
def record_list(request):
    return render(request, 'parking/record_list.html', {
        'records': ParkingRecord.objects.select_related('vehicle', 'parking_lot').all()
    })


@login_required
def record_detail(request, pk):
    return render(request, 'parking/record_detail.html',
                  {'record': get_object_or_404(ParkingRecord, pk=pk)})


@admin_required
def record_create(request):
    form = ParkingRecordForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Parking record added.")
        return redirect('parking:record_list')
    return render(request, 'parking/record_form.html', {'form': form, 'title': 'Add Parking Record'})


@admin_required
def record_edit(request, pk):
    record = get_object_or_404(ParkingRecord, pk=pk)
    form = ParkingRecordForm(request.POST or None, instance=record)
    if form.is_valid():
        form.save()
        messages.success(request, "Record updated.")
        return redirect('parking:record_detail', pk=pk)
    return render(request, 'parking/record_form.html',
                  {'form': form, 'title': 'Edit Record', 'object': record})


@admin_required
def record_delete(request, pk):
    record = get_object_or_404(ParkingRecord, pk=pk)
    if request.method == 'POST':
        record.delete()
        messages.success(request, "Record deleted.")
        return redirect('parking:record_list')
    return render(request, 'parking/confirm_delete.html', {'object': record, 'type': 'Parking Record'})
