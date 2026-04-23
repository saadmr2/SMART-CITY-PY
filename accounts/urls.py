from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/',    views.login_view,    name='login'),
    path('logout/',   views.logout_view,   name='logout'),
    path('register/', views.register_view, name='register'),
    # User management (admin only)
    path('users/',                      views.user_list,        name='user_list'),
    path('users/<int:pk>/toggle-role/', views.user_toggle_role, name='user_toggle_role'),
    path('users/<int:pk>/delete/',      views.user_delete,      name='user_delete'),
]
