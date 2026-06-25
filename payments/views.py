"""
Payments App - Views
Subscription plans and payment processing
"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.conf import settings

@login_required
def premium_plans(request):
    """Show subscription plans"""
    plans = settings.PREMIUM_PRICES
    return render(request, 'payments/plans.html', {'plans': plans})

@login_required
def subscribe(request, plan):
    """Subscribe to a premium plan"""
    return render(request, 'payments/subscribe.html', {'plan': plan})

@login_required
def payment_success(request):
    """Payment success page"""
    return render(request, 'payments/success.html')

@login_required
def payment_cancel(request):
    """Payment canceled page"""
    return render(request, 'payments/cancel.html')