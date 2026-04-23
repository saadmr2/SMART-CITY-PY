from django.urls import path
from . import views

app_name = 'parking'

urlpatterns = [
    # Parking lots
    path('', views.lot_list, name='lot_list'),
    path('add/', views.lot_create, name='lot_create'),
    path('<int:pk>/', views.lot_detail, name='lot_detail'),
    path('<int:pk>/edit/', views.lot_edit, name='lot_edit'),
    path('<int:pk>/delete/', views.lot_delete, name='lot_delete'),
    # EV stations
    path('ev/', views.ev_list, name='ev_list'),
    path('ev/add/', views.ev_create, name='ev_create'),
    path('ev/<int:pk>/', views.ev_detail, name='ev_detail'),
    path('ev/<int:pk>/edit/', views.ev_edit, name='ev_edit'),
    path('ev/<int:pk>/delete/', views.ev_delete, name='ev_delete'),
    # Records
    path('records/', views.record_list, name='record_list'),
    path('records/add/', views.record_create, name='record_create'),
    path('records/<int:pk>/', views.record_detail, name='record_detail'),
    path('records/<int:pk>/edit/', views.record_edit, name='record_edit'),
    path('records/<int:pk>/delete/', views.record_delete, name='record_delete'),
]
