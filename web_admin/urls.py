from django.urls import path
from .views import dashboard_view, login_view, logout_view, toggle_user_status

urlpatterns = [
    path('', dashboard_view, name='admin_dashboard'),
    path('login/', login_view, name='admin_login'),        
    path('logout/', logout_view, name='admin_logout'),
    path('users/<int:user_id>/toggle/', toggle_user_status, name='toggle_user_status'),
]