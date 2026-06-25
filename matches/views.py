"""
Matches App - Views
Dashboard and match recommendations
"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from users.models import CustomUser

@login_required
def dashboard(request):
    """Main dashboard after login"""
    user = request.user
    
    # Get recent matches (placeholder)
    recent_matches = CustomUser.objects.filter(is_active=True).exclude(id=user.id)[:10]
    
    context = {
        'recent_matches': recent_matches,
        'user': user,
    }
    return render(request, 'matches/dashboard.html', context)

@login_required
def matches_list(request):
    """List of all matches"""
    user = request.user
    matches = CustomUser.objects.filter(is_active=True).exclude(id=user.id)
    return render(request, 'matches/list.html', {'matches': matches})

@login_required
def recommendations(request):
    """Match recommendations based on preferences"""
    user = request.user
    recommendations = CustomUser.objects.filter(is_active=True).exclude(id=user.id)[:20]
    return render(request, 'matches/recommendations.html', {'recommendations': recommendations})