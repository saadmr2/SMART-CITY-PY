from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('dashboard.urls')),
    path('accounts/', include('accounts.urls')),
    path('traffic/', include('traffic.urls')),
    path('vehicles/', include('vehicles.urls')),
    path('signals/', include('signals.urls')),
    path('incidents/', include('incidents.urls')),
    path('parking/', include('parking.urls')),
]
