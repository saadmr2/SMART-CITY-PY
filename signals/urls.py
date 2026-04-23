from django.urls import path
from . import views

app_name = 'signals'

urlpatterns = [
    path('', views.light_list, name='light_list'),
    path('add/', views.light_create, name='light_create'),
    path('<int:pk>/', views.light_detail, name='light_detail'),
    path('<int:pk>/edit/', views.light_edit, name='light_edit'),
    path('<int:pk>/delete/', views.light_delete, name='light_delete'),
    path('history/', views.history_list, name='history_list'),
    path('history/add/', views.history_create, name='history_create'),
]
