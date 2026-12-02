from django.urls import path
from .views import *
from rest_framework_simplejwt.views import TokenRefreshView



urlpatterns = [

    path('',home,name='home'),

    path('auth/register/',register_user,name='register_user'),

    path('auth/login/',UserLoginView.as_view(),name='user_login'),

    path('auth/profile/',user_profile,name='user_profile'),

    path('auth/token/refresh/',TokenRefreshView.as_view(),name='token_refresh'),

    path('auth/profile/update/',update_profile,name='update_profile'),

    path('auth/change-password/',change_password,name='change_password'),

    path('admin/login/',AdminLoginView.as_view(),name='admin_login'),

    path('admin/users/',admin_list_users,name='admin_list_users'),

    path('admin/users/<int:user_id>/',admin_user_detail,name='admin_user_details'),

    path('admin/users/create/',admin_create_user,name='admin_create_user'),

    path('admin/users/create/',admin_create_user,name='admin_create_user'),

    path('admin/users/<int:user_id>/',admin_user_detail,name='admin_user_detail'),

    path('admin/users/<int:user_id>/update/',admin_update_user,name='admin_update_user'),

    path('admin/users/<int:user_id>/status/',toggle_user_status,name='toggle_user_status'),

    path('admin/users/<int:user_id>/delete/',admin_delete_user,name='admin_delete_user'),

    path('admin/dashboard/stats/',admin_dashboard_stats,name='admin_dashboard_stats'),
]