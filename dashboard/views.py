from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from traffic.models import Route, Intersection, Lane
from vehicles.models import Vehicle, PriorityVehicle
from signals.models import TrafficLight
from incidents.models import Incident, Rerouting
from parking.models import ParkingLot, EVChargingStation


@login_required
def dashboard(request):
    parking_lots = list(ParkingLot.objects.all())
    context = {
        'route_count': Route.objects.count(),
        'active_route_count': Route.objects.filter(is_active=True).count(),
        'intersection_count': Intersection.objects.count(),
        'lane_count': Lane.objects.count(),
        'vehicle_count': Vehicle.objects.count(),
        'active_vehicle_count': Vehicle.objects.filter(is_active=True).count(),
        'priority_count': PriorityVehicle.objects.count(),
        'charging_vehicle_count': Vehicle.objects.filter(operational_status='charging').count(),
        'vehicle_type_counts': {vt[1]: Vehicle.objects.filter(vehicle_type=vt[0]).count() for vt in Vehicle.TYPE_CHOICES},
        'light_count': TrafficLight.objects.count(),
        'green_lights': TrafficLight.objects.filter(current_state='green').count(),
        'red_lights': TrafficLight.objects.filter(current_state='red').count(),
        'yellow_lights': TrafficLight.objects.filter(current_state='yellow').count(),
        'adaptive_lights': TrafficLight.objects.filter(operation_mode='adaptive').count(),
        'fault_lights': TrafficLight.objects.filter(status='fault').count(),
        'incident_count': Incident.objects.count(),
        'open_incidents': Incident.objects.filter(status='open').count(),
        'critical_incidents': Incident.objects.filter(severity='critical', status__in=['open', 'in_progress']).count(),
        'recent_incidents': Incident.objects.select_related('route').order_by('-reported_at')[:5],
        'active_reroutings': Rerouting.objects.filter(is_active=True).count(),
        'parking_lot_count': len(parking_lots),
        'parking_saturated_count': sum(1 for p in parking_lots if p.available_spots == 0),
        'total_spots': sum(p.total_spots for p in parking_lots),
        'available_spots': sum(p.available_spots for p in parking_lots),
        'ev_station_count': EVChargingStation.objects.count(),
        'ev_available': EVChargingStation.objects.filter(status='available').count(),
    }
    return render(request, 'dashboard/index.html', context)
