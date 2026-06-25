"""
BuddhaMilan - Main URL Configuration
All app URLs are included here
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Admin panel
    path('admin/', admin.site.urls),
    
    # Homepage - Direct user to dashboard if logged in
    path('', include('users.urls')),
    
    # Users app (login, signup, logout, profile)
    path('', include('users.urls')),
    
    # Profiles app (view, edit, search)
    path('profiles/', include('profiles.urls')),
    
    # Matches app (dashboard, matches, recommendations)
    path('matches/', include('matches.urls')),
    
    # Connect app (send, accept, reject requests)
    path('connect/', include('connect.urls')),
    
    # Chat app (messages)
    path('chat/', include('chat.urls')),
    
    # Payments app (subscription)
    path('payments/', include('payments.urls')),
    
    # Notifications app
    path('notifications/', include('notifications.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)