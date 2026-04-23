from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from smartcity.permissions import admin_required
from .models import Route, Intersection, Lane
from .forms import RouteForm, IntersectionForm, LaneForm


# ── Routes ───────────────────────────────────────────────────────────────────

@login_required
def route_list(request):
    return render(request, 'traffic/route_list.html', {'routes': Route.objects.all()})


@login_required
def route_detail(request, pk):
    return render(request, 'traffic/route_detail.html', {'route': get_object_or_404(Route, pk=pk)})


@admin_required
def route_create(request):
    form = RouteForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Route created successfully.")
        return redirect('traffic:route_list')
    return render(request, 'traffic/route_form.html', {'form': form, 'title': 'Add Route'})


@admin_required
def route_edit(request, pk):
    route = get_object_or_404(Route, pk=pk)
    form = RouteForm(request.POST or None, instance=route)
    if form.is_valid():
        form.save()
        messages.success(request, "Route updated successfully.")
        return redirect('traffic:route_detail', pk=pk)
    return render(request, 'traffic/route_form.html', {'form': form, 'title': 'Edit Route', 'object': route})


@admin_required
def route_delete(request, pk):
    route = get_object_or_404(Route, pk=pk)
    if request.method == 'POST':
        route.delete()
        messages.success(request, "Route deleted.")
        return redirect('traffic:route_list')
    return render(request, 'traffic/confirm_delete.html', {'object': route, 'type': 'Route'})


# ── Intersections ─────────────────────────────────────────────────────────────

@login_required
def intersection_list(request):
    return render(request, 'traffic/intersection_list.html',
                  {'intersections': Intersection.objects.prefetch_related('routes').all()})


@login_required
def intersection_detail(request, pk):
    return render(request, 'traffic/intersection_detail.html',
                  {'intersection': get_object_or_404(Intersection, pk=pk)})


@admin_required
def intersection_create(request):
    form = IntersectionForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Intersection created successfully.")
        return redirect('traffic:intersection_list')
    return render(request, 'traffic/intersection_form.html', {'form': form, 'title': 'Add Intersection'})


@admin_required
def intersection_edit(request, pk):
    intersection = get_object_or_404(Intersection, pk=pk)
    form = IntersectionForm(request.POST or None, instance=intersection)
    if form.is_valid():
        form.save()
        messages.success(request, "Intersection updated.")
        return redirect('traffic:intersection_detail', pk=pk)
    return render(request, 'traffic/intersection_form.html',
                  {'form': form, 'title': 'Edit Intersection', 'object': intersection})


@admin_required
def intersection_delete(request, pk):
    intersection = get_object_or_404(Intersection, pk=pk)
    if request.method == 'POST':
        intersection.delete()
        messages.success(request, "Intersection deleted.")
        return redirect('traffic:intersection_list')
    return render(request, 'traffic/confirm_delete.html', {'object': intersection, 'type': 'Intersection'})


# ── Lanes ─────────────────────────────────────────────────────────────────────

@login_required
def lane_list(request):
    return render(request, 'traffic/lane_list.html',
                  {'lanes': Lane.objects.select_related('intersection').all()})


@login_required
def lane_detail(request, pk):
    return render(request, 'traffic/lane_detail.html', {'lane': get_object_or_404(Lane, pk=pk)})


@admin_required
def lane_create(request):
    form = LaneForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Lane created successfully.")
        return redirect('traffic:lane_list')
    return render(request, 'traffic/lane_form.html', {'form': form, 'title': 'Add Lane'})


@admin_required
def lane_edit(request, pk):
    lane = get_object_or_404(Lane, pk=pk)
    form = LaneForm(request.POST or None, instance=lane)
    if form.is_valid():
        form.save()
        messages.success(request, "Lane updated.")
        return redirect('traffic:lane_detail', pk=pk)
    return render(request, 'traffic/lane_form.html', {'form': form, 'title': 'Edit Lane', 'object': lane})


@admin_required
def lane_delete(request, pk):
    lane = get_object_or_404(Lane, pk=pk)
    if request.method == 'POST':
        lane.delete()
        messages.success(request, "Lane deleted.")
        return redirect('traffic:lane_list')
    return render(request, 'traffic/confirm_delete.html', {'object': lane, 'type': 'Lane'})
