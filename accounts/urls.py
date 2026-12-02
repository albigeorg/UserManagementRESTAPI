
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    home,
    register_user,
    UserLoginView,
    user_profile,
    update_profile,
    change_password,
    AdminLoginView,
    admin_list_users,
    admin_user_detail,
    admin_create_user,
    admin_update_user,
    toggle_user_status,
    admin_delete_user,
    admin_dashboard_stats,
    LogoutView,
)


urlpatterns = [

    # General
    path('', home, name='home'),

    # User authentication
    path('auth/register/', register_user, name='register_user'),
    path('auth/login/', UserLoginView.as_view(), name='user_login'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # User profile
    path('auth/profile/', user_profile, name='user_profile'),
    path('auth/profile/update/', update_profile, name='update_profile'),
    path('auth/change-password/', change_password, name='change_password'),

    # Admin authentication
    path('admin/login/', AdminLoginView.as_view(), name='admin_login'),

    # Admin user management
    path('admin/users/', admin_list_users, name='admin_list_users'),
    path('admin/users/create/', admin_create_user, name='admin_create_user'),
    path('admin/users/<int:user_id>/', admin_user_detail, name='admin_user_detail'),
    path('admin/users/<int:user_id>/update/', admin_update_user, name='admin_update_user'),
    path('admin/users/<int:user_id>/status/', toggle_user_status, name='toggle_user_status'),
    path('admin/users/<int:user_id>/delete/', admin_delete_user, name='admin_delete_user'),

    # Admin dashboard
    path('admin/dashboard/stats/', admin_dashboard_stats, name='admin_dashboard_stats'),

    #Logout
    path('auth/logout/',LogoutView.as_view(),name='user_logout'),

]
