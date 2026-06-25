"""
Profiles App - Views
Handles profile viewing, editing, and search
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from users.models import CustomUser
from users.forms import UserProfileForm
from datetime import datetime, timedelta
import json

@login_required
def setup_profile(request):
    """
    Profile setup after registration
    First time users fill their profile details
    """
    user = request.user
    
    # Check if profile already has basic info
    if user.date_of_birth and user.gender:
        messages.info(request, 'Your profile is already set up.')
        return redirect('matches:dashboard')
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile setup complete! Now find your match.')
            return redirect('matches:dashboard')
    else:
        form = UserProfileForm(instance=user)
    
    return render(request, 'profiles/setup.html', {'form': form})


@login_required
def view_profile(request, user_id):
    """
    View another user's profile
    """
    profile_user = get_object_or_404(CustomUser, id=user_id, is_active=True)
    current_user = request.user
    
    # Don't allow viewing own profile here
    if profile_user.id == current_user.id:
        return redirect('users:profile')
    
    # Check if current user can view this profile (premium check)
    can_view_full = False
    if current_user.is_premium_active:
        can_view_full = True
    else:
        # Free users can see limited info
        # Count how many profiles they've viewed today
        today = datetime.now().date()
        # Simple check - can add more logic later
        can_view_full = False
    
    # Get match percentage (dummy for now - will implement later)
    match_percentage = 85
    
    context = {
        'profile_user': profile_user,
        'can_view_full': can_view_full,
        'match_percentage': match_percentage,
    }
    
    return render(request, 'profiles/view.html', context)


@login_required
def edit_profile(request):
    """
    Edit own profile
    """
    user = request.user
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('users:profile')
    else:
        form = UserProfileForm(instance=user)
    
    return render(request, 'profiles/edit.html', {'form': form})


@login_required
def search_profiles(request):
    """
    Search and filter profiles
    """
    # Get all active users except current user
    profiles = CustomUser.objects.filter(is_active=True).exclude(id=request.user.id)
    
    # Search by name
    search_query = request.GET.get('q', '')
    if search_query:
        profiles = profiles.filter(
            Q(full_name__icontains=search_query) |
            Q(city__icontains=search_query) |
            Q(occupation__icontains=search_query)
        )
    
    # Filter by gender
    gender = request.GET.get('gender', '')
    if gender:
        profiles = profiles.filter(gender=gender)
    
    # Filter by age range
    age_min = request.GET.get('age_min', '')
    age_max = request.GET.get('age_max', '')
    if age_min:
        profiles = profiles.filter(date_of_birth__lte=datetime.now().date() - timedelta(days=int(age_min)*365))
    if age_max:
        profiles = profiles.filter(date_of_birth__gte=datetime.now().date() - timedelta(days=int(age_max)*365))
    
    # Filter by city
    city = request.GET.get('city', '')
    if city:
        profiles = profiles.filter(city__icontains=city)
    
    # Filter by religion
    religion = request.GET.get('religion', '')
    if religion:
        profiles = profiles.filter(religion=religion)
    
    # Filter by premium
    is_premium = request.GET.get('is_premium', '')
    if is_premium == 'yes':
        profiles = profiles.filter(is_premium=True)
    
    # Order by
    order_by = request.GET.get('order_by', '-created_at')
    profiles = profiles.order_by(order_by)
    
    # Pagination
    paginator = Paginator(profiles, 20)  # 20 profiles per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'profiles_count': profiles.count(),
    }
    
    return render(request, 'profiles/search.html', context)


@login_required
def profile_visitors(request):
    """
    View who visited your profile
    """
    # Placeholder - will implement with tracking model
    visitors = []
    return render(request, 'profiles/visitors.html', {'visitors': visitors})


@login_required
def shortlist(request):
    """
    View shortlisted profiles
    """
    # Placeholder - will implement with shortlist model
    shortlisted = []
    return render(request, 'profiles/shortlist.html', {'shortlisted': shortlisted})


@login_required
def add_to_shortlist(request, user_id):
    """
    Add profile to shortlist
    """
    if request.method == 'POST':
        profile_user = get_object_or_404(CustomUser, id=user_id)
        # Placeholder - will implement with shortlist model
        messages.success(request, f'{profile_user.full_name} added to shortlist.')
    return redirect('profiles:view', user_id=user_id)


@login_required
def remove_from_shortlist(request, user_id):
    """
    Remove profile from shortlist
    """
    if request.method == 'POST':
        profile_user = get_object_or_404(CustomUser, id=user_id)
        # Placeholder - will implement with shortlist model
        messages.success(request, f'{profile_user.full_name} removed from shortlist.')
    return redirect('profiles:shortlist')