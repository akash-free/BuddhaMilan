"""
Users App - URL Configuration
All URLs for user authentication and profile
"""
from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    # Homepage
    path('', views.home_page, name='home'),
    
    # Authentication
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Profile
    path('profile/', views.profile_view, name='profile'),
    path('profile/upload-photo/', views.upload_profile_photo, name='upload_photo'),
    path('profile/change-password/', views.change_password, name='change_password'),
    path('profile/delete-account/', views.delete_account, name='delete_account'),
]