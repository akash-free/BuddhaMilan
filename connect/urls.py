"""
Connect App - URL Configuration
"""
from django.urls import path
from . import views

app_name = 'connect'

urlpatterns = [
    path('requests/', views.connect_requests, name='requests'),
    path('send/<int:user_id>/', views.send_request, name='send'),
    path('accept/<int:request_id>/', views.accept_request, name='accept'),
    path('reject/<int:request_id>/', views.reject_request, name='reject'),
    path('connections/', views.connections, name='connections'),
]