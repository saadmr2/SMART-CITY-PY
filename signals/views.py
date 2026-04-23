from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from smartcity.permissions import admin_required
from .models import TrafficLight, TrafficLightHistory
from .forms import TrafficLightForm, TrafficLightHistoryForm


@login_required
def light_list(request):
    qs = TrafficLight.objects.select_related('intersection', 'lane').all()
    state = request.GET.get('state', '')
    mode = request.GET.get('mode', '')
    status = request.GET.get('status', '')
    if state:
        qs = qs.filter(current_state=state)
    if mode:
        qs = qs.filter(operation_mode=mode)
    if status:
        qs = qs.filter(status=status)
    return render(request, 'signals/light_list.html', {
        'lights': qs, 'state': state, 'mode': mode, 'status': status,
        'state_choices': TrafficLight.STATE_CHOICES,
        'mode_choices': TrafficLight.MODE_CHOICES,
        'status_choices': TrafficLight.STATUS_CHOICES,
    })


@login_required
def light_detail(request, pk):
    light = get_object_or_404(TrafficLight.objects.select_related('intersection', 'lane'), pk=pk)
    return render(request, 'signals/light_detail.html', {'light': light, 'history': light.history.all()[:20]})


@admin_required
def light_create(request):
    form = TrafficLightForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Traffic light added.')
        return redirect('signals:light_list')
    return render(request, 'signals/light_form.html', {'form': form, 'title': 'Add Traffic Light'})


@admin_required
def light_edit(request, pk):
    light = get_object_or_404(TrafficLight, pk=pk)
    old_state = light.current_state
    form = TrafficLightForm(request.POST or None, instance=light)
    if form.is_valid():
        new_light = form.save(commit=False)
        if new_light.current_state != old_state:
            TrafficLightHistory.objects.create(traffic_light=new_light, previous_state=old_state, new_state=new_light.current_state, changed_by=request.user.username)
        new_light.save()
        messages.success(request, 'Traffic light updated.')
        return redirect('signals:light_detail', pk=pk)
    return render(request, 'signals/light_form.html', {'form': form, 'title': 'Edit Traffic Light', 'object': light})


@admin_required
def light_delete(request, pk):
    light = get_object_or_404(TrafficLight, pk=pk)
    if request.method == 'POST':
        light.delete()
        messages.success(request, 'Traffic light removed.')
        return redirect('signals:light_list')
    return render(request, 'signals/confirm_delete.html', {'object': light, 'type': 'Traffic Light'})


@login_required
def history_list(request):
    return render(request, 'signals/history_list.html', {'history': TrafficLightHistory.objects.select_related('traffic_light').all()[:100]})


@admin_required
def history_create(request):
    form = TrafficLightHistoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'History entry added.')
        return redirect('signals:history_list')
    return render(request, 'signals/history_form.html', {'form': form, 'title': 'Add History Entry'})
