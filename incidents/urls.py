from django.urls import path
from . import views

app_name = 'incidents'

urlpatterns = [
    # Incidents
    path('', views.incident_list, name='incident_list'),
    path('add/', views.incident_create, name='incident_create'),
    path('<int:pk>/', views.incident_detail, name='incident_detail'),
    path('<int:pk>/edit/', views.incident_edit, name='incident_edit'),
    path('<int:pk>/delete/', views.incident_delete, name='incident_delete'),
    # Reroutings
    path('reroutings/', views.rerouting_list, name='rerouting_list'),
    path('reroutings/add/', views.rerouting_create, name='rerouting_create'),
    path('reroutings/<int:pk>/', views.rerouting_detail, name='rerouting_detail'),
    path('reroutings/<int:pk>/edit/', views.rerouting_edit, name='rerouting_edit'),
    path('reroutings/<int:pk>/delete/', views.rerouting_delete, name='rerouting_delete'),
]
