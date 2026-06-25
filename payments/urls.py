"""
Payments App - URL Configuration
"""
from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('plans/', views.premium_plans, name='plans'),
    path('subscribe/<str:plan>/', views.subscribe, name='subscribe'),
    path('success/', views.payment_success, name='success'),
    path('cancel/', views.payment_cancel, name='cancel'),
]