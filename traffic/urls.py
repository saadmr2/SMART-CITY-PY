from django.urls import path
from . import views

app_name = 'traffic'

urlpatterns = [
    # Routes
    path('routes/', views.route_list, name='route_list'),
    path('routes/add/', views.route_create, name='route_create'),
    path('routes/<int:pk>/', views.route_detail, name='route_detail'),
    path('routes/<int:pk>/edit/', views.route_edit, name='route_edit'),
    path('routes/<int:pk>/delete/', views.route_delete, name='route_delete'),
    # Intersections
    path('intersections/', views.intersection_list, name='intersection_list'),
    path('intersections/add/', views.intersection_create, name='intersection_create'),
    path('intersections/<int:pk>/', views.intersection_detail, name='intersection_detail'),
    path('intersections/<int:pk>/edit/', views.intersection_edit, name='intersection_edit'),
    path('intersections/<int:pk>/delete/', views.intersection_delete, name='intersection_delete'),
    # Lanes
    path('lanes/', views.lane_list, name='lane_list'),
    path('lanes/add/', views.lane_create, name='lane_create'),
    path('lanes/<int:pk>/', views.lane_detail, name='lane_detail'),
    path('lanes/<int:pk>/edit/', views.lane_edit, name='lane_edit'),
    path('lanes/<int:pk>/delete/', views.lane_delete, name='lane_delete'),
]
