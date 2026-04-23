from django.urls import path
from . import views

app_name = 'vehicles'

urlpatterns = [
    # Vehicles
    path('', views.vehicle_list, name='vehicle_list'),
    path('add/', views.vehicle_create, name='vehicle_create'),
    path('<int:pk>/', views.vehicle_detail, name='vehicle_detail'),
    path('<int:pk>/edit/', views.vehicle_edit, name='vehicle_edit'),
    path('<int:pk>/delete/', views.vehicle_delete, name='vehicle_delete'),
    # Priority vehicles
    path('priority/', views.priority_list, name='priority_list'),
    path('priority/add/', views.priority_create, name='priority_create'),
    path('priority/<int:pk>/', views.priority_detail, name='priority_detail'),
    path('priority/<int:pk>/edit/', views.priority_edit, name='priority_edit'),
    path('priority/<int:pk>/delete/', views.priority_delete, name='priority_delete'),
]
