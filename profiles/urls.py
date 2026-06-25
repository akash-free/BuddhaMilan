"""
Profiles App - URL Configuration
All URLs for profile viewing and management
"""
from django.urls import path
from . import views

app_name = 'profiles'

urlpatterns = [
    # Profile setup after registration
    path('setup/', views.setup_profile, name='setup_profile'),
    
    # View profile by ID
    path('view/<int:user_id>/', views.view_profile, name='view'),
    
    # Edit profile
    path('edit/', views.edit_profile, name='edit'),
    
    # Search profiles
    path('search/', views.search_profiles, name='search'),
    
    # Profile visitors
    path('visitors/', views.profile_visitors, name='visitors'),
    
    # Shortlist
    path('shortlist/', views.shortlist, name='shortlist'),
    path('shortlist/add/<int:user_id>/', views.add_to_shortlist, name='add_shortlist'),
    path('shortlist/remove/<int:user_id>/', views.remove_from_shortlist, name='remove_shortlist'),
]