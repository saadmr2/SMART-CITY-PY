"""
Seed script – run with:
  python manage.py shell < seed_data.py
"""

import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smartcity.settings')

from django.utils import timezone
from django.utils.timezone import now
import datetime

from traffic.models   import Route, Intersection, Lane
from vehicles.models  import Vehicle, PriorityVehicle
from signals.models   import TrafficLight, TrafficLightHistory
from incidents.models import Incident, Rerouting
from parking.models   import ParkingLot, EVChargingStation, ParkingRecord

print("\n══════════════════════════════════════════")
print("  SmartCity – Seed Data Loader")
print("══════════════════════════════════════════\n")

# ── 1. ROUTES ────────────────────────────────────────────────────────────────
print("▶  Routes…")

routes_data = [
    {
        "name": "Avenue Mohammed VI",
        "description": "Route principale reliant le centre-ville de Tanger au quartier Malabata",
        "total_distance_km": 12.5,
        "is_active": True,
    },
    {
        "name": "Avenue Hassan II",
        "description": "Route centrale du centre-ville",
        "total_distance_km": 8.5,
        "is_active": True,
    },
    {
        "name": "Boulevard Mohammed V",
        "description": "Route côtière vers le port",
        "total_distance_km": 15.2,
        "is_active": True,
    },
    {
        "name": "Route de Tétouan",
        "description": "Route nationale vers Tétouan",
        "total_distance_km": 45.0,
        "is_active": True,
    },
]

route_objs = {}
for d in routes_data:
    obj, created = Route.objects.get_or_create(name=d["name"], defaults=d)
    route_objs[d["name"]] = obj
    print(f"   {'Created' if created else 'Exists '} Route → {obj.name}")

# ── 2. INTERSECTIONS ─────────────────────────────────────────────────────────
print("\n▶  Intersections…")

intersections_data = [
    {
        "name": "Rond-point Ibn Batouta",
        "latitude": 35.7259,
        "longitude": -5.9012,
        "is_active": True,
        "routes": ["Avenue Mohammed VI"],
    },
    {
        "name": "Carrefour Hassan II",
        "latitude": 35.7895,
        "longitude": -5.8137,
        "is_active": True,
        "routes": ["Avenue Hassan II"],
    },
    {
        "name": "Place du Grand Socco",
        "latitude": 35.7833,
        "longitude": -5.8144,
        "is_active": True,
        "routes": ["Boulevard Mohammed V"],
    },
]

inter_objs = {}
for d in intersections_data:
    route_names = d.pop("routes")
    obj, created = Intersection.objects.get_or_create(name=d["name"], defaults=d)
    for rname in route_names:
        if rname in route_objs:
            obj.routes.add(route_objs[rname])
    inter_objs[obj.name] = obj
    print(f"   {'Created' if created else 'Exists '} Intersection → {obj.name}")

# ── 3. LANES ─────────────────────────────────────────────────────────────────
print("\n▶  Lanes…")

# Map human-readable directions to model choice codes
DIR_MAP = {
    "North-South": "S",   # traffic flowing southward
    "South-North": "N",   # traffic flowing northward
    "East-West":   "W",   # traffic flowing westward
    "West-East":   "E",   # traffic flowing eastward
}

lanes_data = [
    {"number": 1, "direction_label": "North-South", "intersection": "Rond-point Ibn Batouta",  "speed_limit_kmh": 50},
    {"number": 2, "direction_label": "South-North", "intersection": "Rond-point Ibn Batouta",  "speed_limit_kmh": 50},
    {"number": 1, "direction_label": "East-West",   "intersection": "Carrefour Hassan II",     "speed_limit_kmh": 60},
    {"number": 2, "direction_label": "West-East",   "intersection": "Carrefour Hassan II",     "speed_limit_kmh": 60},
]

lane_objs = {}
for d in lanes_data:
    inter = inter_objs[d["intersection"]]
    direction = DIR_MAP[d["direction_label"]]
    obj, created = Lane.objects.get_or_create(
        intersection=inter, number=d["number"],
        defaults={"direction": direction, "speed_limit_kmh": d["speed_limit_kmh"], "is_active": True},
    )
    lane_objs[f"{d['intersection']}-{d['number']}"] = obj
    print(f"   {'Created' if created else 'Exists '} Lane #{d['number']} ({d['direction_label']}) @ {inter.name}")

# ── 4. VEHICLES ──────────────────────────────────────────────────────────────
print("\n▶  Vehicles…")

TYPE_MAP = {
    "Car":              "car",
    "Bus":              "bus",
    "Truck":            "truck",
    "Motorcycle":       "motorcycle",
    "Electric Vehicle": "electric",
    "Priority Vehicle": "priority",
}

vehicles_data = [
    {"plate_number": "TNG-1234", "type_label": "Car",              "owner_name": "Karim Alaoui",    "brand": "Renault",  "model": "Clio",    "year": 2021, "color": "White"},
    {"plate_number": "TNG-5678", "type_label": "Bus",              "owner_name": "RATEC Tanger",    "brand": "Mercedes", "model": "Citaro",  "year": 2019, "color": "Blue"},
    {"plate_number": "TNG-9999", "type_label": "Truck",            "owner_name": "Transport Maroc", "brand": "Volvo",    "model": "FH16",    "year": 2020, "color": "Gray"},
    {"plate_number": "TNG-1111", "type_label": "Motorcycle",       "owner_name": "Youssef Brahim",  "brand": "Yamaha",   "model": "MT-07",   "year": 2022, "color": "Black"},
    {"plate_number": "TNG-EV01", "type_label": "Electric Vehicle", "owner_name": "Nadia Mansouri",  "brand": "Tesla",    "model": "Model 3", "year": 2023, "color": "Red"},
    {"plate_number": "TNG-PR01", "type_label": "Priority Vehicle", "owner_name": "CHU Ibn Rochd",   "brand": "Mercedes", "model": "Sprinter","year": 2022, "color": "White"},
]

vehicle_objs = {}
for d in vehicles_data:
    vtype = TYPE_MAP[d["type_label"]]
    obj, created = Vehicle.objects.get_or_create(
        plate_number=d["plate_number"],
        defaults={
            "vehicle_type": vtype,
            "owner_name":   d["owner_name"],
            "brand":        d["brand"],
            "model":        d["model"],
            "year":         d["year"],
            "color":        d["color"],
            "is_active":    True,
        },
    )
    vehicle_objs[d["plate_number"]] = obj
    print(f"   {'Created' if created else 'Exists '} Vehicle → {d['plate_number']} ({d['type_label']})")

# Priority vehicle detail for TNG-PR01
pv_vehicle = vehicle_objs["TNG-PR01"]
pv, created = PriorityVehicle.objects.get_or_create(
    vehicle=pv_vehicle,
    defaults={
        "priority_type": "ambulance",
        "department":    "CHU Ibn Rochd – SAMU",
        "badge_number":  "AMB-TNG-001",
        "contact_number": "+212539000001",
    },
)
print(f"   {'Created' if created else 'Exists '} PriorityVehicle → {pv.badge_number}")

# ── 5. TRAFFIC LIGHTS ────────────────────────────────────────────────────────
print("\n▶  Traffic Lights…")

lights_data = [
    {
        "intersection": "Rond-point Ibn Batouta",
        "current_state": "green",
        "status": "active",
        "green_duration_sec": 30,
        "yellow_duration_sec": 5,
        "red_duration_sec": 30,
        "installed_at": datetime.date(2022, 6, 1),
    },
    {
        "intersection": "Carrefour Hassan II",
        "current_state": "red",
        "status": "active",
        "green_duration_sec": 45,
        "yellow_duration_sec": 5,
        "red_duration_sec": 45,
        "installed_at": datetime.date(2021, 3, 15),
    },
    {
        "intersection": "Place du Grand Socco",
        "current_state": "yellow",
        "status": "active",
        "green_duration_sec": 60,
        "yellow_duration_sec": 5,
        "red_duration_sec": 60,
        "installed_at": datetime.date(2020, 9, 10),
    },
]

light_objs = []
for d in lights_data:
    inter = inter_objs[d.pop("intersection")]
    obj, created = TrafficLight.objects.get_or_create(
        intersection=inter,
        defaults=d,
    )
    light_objs.append(obj)
    if created:
        # Seed an initial history entry
        TrafficLightHistory.objects.create(
            traffic_light=obj,
            previous_state="red",
            new_state=obj.current_state,
            changed_by="seed_script",
        )
    print(f"   {'Created' if created else 'Exists '} TrafficLight @ {inter.name} [{obj.current_state.upper()}]")

# ── 6. INCIDENTS ─────────────────────────────────────────────────────────────
print("\n▶  Incidents…")

ITYPE_MAP = {
    "Accident":     "accident",
    "Congestion":   "other",
    "Construction": "roadwork",
}

incidents_data = [
    {
        "title":         "Accident – Avenue Mohammed VI",
        "incident_type": "Accident",
        "location":      "Avenue Mohammed VI, km 4",
        "severity":      "high",
        "status":        "open",
        "description":   "Collision entre deux véhicules, voie droite bloquée. Durée estimée : 2 heures.",
        "route_name":    "Avenue Mohammed VI",
    },
    {
        "title":         "Congestion – Avenue Hassan II",
        "incident_type": "Congestion",
        "location":      "Avenue Hassan II, centre-ville",
        "severity":      "medium",
        "status":        "in_progress",
        "description":   "Embouteillage important en direction du centre. Durée estimée : 1 heure.",
        "route_name":    "Avenue Hassan II",
    },
    {
        "title":         "Travaux – Route de Tétouan",
        "incident_type": "Construction",
        "location":      "Route de Tétouan, PK 12",
        "severity":      "low",
        "status":        "in_progress",
        "description":   "Travaux de réfection de chaussée. Durée estimée : 5 jours.",
        "route_name":    "Route de Tétouan",
    },
]

incident_objs = []
for d in incidents_data:
    route_name  = d.pop("route_name")
    type_label  = d.pop("incident_type")
    d["incident_type"] = ITYPE_MAP[type_label]
    d["route"] = route_objs.get(route_name)
    obj, created = Incident.objects.get_or_create(title=d["title"], defaults=d)
    incident_objs.append(obj)
    print(f"   {'Created' if created else 'Exists '} Incident → {obj.title}")

# Add a rerouting for the accident
if len(incident_objs) >= 1 and "Avenue Hassan II" in route_objs and "Avenue Mohammed VI" in route_objs:
    rer, created = Rerouting.objects.get_or_create(
        incident=incident_objs[0],
        original_route=route_objs["Avenue Mohammed VI"],
        defaults={
            "alternative_route": route_objs["Avenue Hassan II"],
            "reason":  "Accident bloquant la voie principale, déviation via Avenue Hassan II.",
            "is_active": True,
        },
    )
    print(f"   {'Created' if created else 'Exists '} Rerouting for accident")

# ── 7. PARKING LOTS ──────────────────────────────────────────────────────────
print("\n▶  Parking Lots…")

lots_data = [
    {
        "name":             "Parking Ibn Batouta",
        "location":         "Rond-point Ibn Batouta, Tanger",
        "total_spots":      200,
        "available_spots":  50,    # 200 - 150 occupied
        "has_ev_charging":  True,
        "hourly_rate":      5.00,
        "is_active":        True,
    },
    {
        "name":             "Parking Grand Socco",
        "location":         "Place du Grand Socco, Médina, Tanger",
        "total_spots":      100,
        "available_spots":  10,    # 100 - 90 occupied
        "has_ev_charging":  False,
        "hourly_rate":      3.00,
        "is_active":        True,
    },
    {
        "name":             "Parking Port Tanger",
        "location":         "Zone Portuaire, Tanger",
        "total_spots":      300,
        "available_spots":  100,   # 300 - 200 occupied
        "has_ev_charging":  True,
        "hourly_rate":      4.00,
        "is_active":        True,
    },
]

lot_objs = {}
for d in lots_data:
    obj, created = ParkingLot.objects.get_or_create(name=d["name"], defaults=d)
    lot_objs[d["name"]] = obj
    print(f"   {'Created' if created else 'Exists '} ParkingLot → {obj.name} ({obj.available_spots}/{obj.total_spots} free)")

# ── 8. EV CHARGING STATIONS ──────────────────────────────────────────────────
print("\n▶  EV Charging Stations…")

ev_data = [
    {"lot_name": "Parking Ibn Batouta", "station_number": 1, "power_kw": 50.0,  "status": "available", "connector_type": "CCS"},
    {"lot_name": "Parking Ibn Batouta", "station_number": 2, "power_kw": 22.0,  "status": "occupied",  "connector_type": "Type 2"},
    {"lot_name": "Parking Port Tanger", "station_number": 1, "power_kw": 100.0, "status": "available", "connector_type": "CCS"},
    {"lot_name": "Parking Port Tanger", "station_number": 2, "power_kw": 50.0,  "status": "available", "connector_type": "CHAdeMO"},
]

for d in ev_data:
    lot = lot_objs[d.pop("lot_name")]
    obj, created = EVChargingStation.objects.get_or_create(
        parking_lot=lot, station_number=d["station_number"],
        defaults={**d, "parking_lot": lot},
    )
    print(f"   {'Created' if created else 'Exists '} EV Station #{obj.station_number} @ {lot.name} [{obj.status}]")

# ── 9. PARKING RECORDS (sample) ──────────────────────────────────────────────
print("\n▶  Sample Parking Records…")

records_data = [
    {
        "plate":      "TNG-1234",
        "lot_name":   "Parking Ibn Batouta",
        "entry_time": now() - datetime.timedelta(hours=2),
        "exit_time":  now() - datetime.timedelta(minutes=30),
        "fee_paid":   10.00,
    },
    {
        "plate":    "TNG-EV01",
        "lot_name": "Parking Port Tanger",
        "entry_time": now() - datetime.timedelta(hours=1),
        "exit_time": None,
        "fee_paid": None,
    },
]

for d in records_data:
    plate    = d.pop("plate")
    lot_name = d.pop("lot_name")
    vehicle  = vehicle_objs.get(plate)
    lot      = lot_objs.get(lot_name)
    if vehicle and lot:
        rec, created = ParkingRecord.objects.get_or_create(
            vehicle=vehicle, parking_lot=lot, entry_time=d["entry_time"],
            defaults={**d, "vehicle": vehicle, "parking_lot": lot},
        )
        print(f"   {'Created' if created else 'Exists '} ParkingRecord → {plate} @ {lot_name}")

# ── SUMMARY ──────────────────────────────────────────────────────────────────
print("\n══════════════════════════════════════════")
print("  Seed complete – totals in DB:")
print(f"    Routes          : {Route.objects.count()}")
print(f"    Intersections   : {Intersection.objects.count()}")
print(f"    Lanes           : {Lane.objects.count()}")
print(f"    Vehicles        : {Vehicle.objects.count()}")
print(f"    Priority Veh.   : {PriorityVehicle.objects.count()}")
print(f"    Traffic Lights  : {TrafficLight.objects.count()}")
print(f"    Light History   : {TrafficLightHistory.objects.count()}")
print(f"    Incidents       : {Incident.objects.count()}")
print(f"    Reroutings      : {Rerouting.objects.count()}")
print(f"    Parking Lots    : {ParkingLot.objects.count()}")
print(f"    EV Stations     : {EVChargingStation.objects.count()}")
print(f"    Parking Records : {ParkingRecord.objects.count()}")
print("══════════════════════════════════════════\n")
