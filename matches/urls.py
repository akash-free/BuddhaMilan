"""
Matches App - URL Configuration
"""
from django.urls import path
from . import views

app_name = 'matches'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('list/', views.matches_list, name='matches_list'),
    path('recommendations/', views.recommendations, name='recommendations'),
]