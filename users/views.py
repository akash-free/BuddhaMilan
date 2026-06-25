"""
Users App - Views
Handles login, signup, logout, and profile management
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect
from django.core.exceptions import ValidationError
from .forms import CustomUserCreationForm, CustomAuthenticationForm, UserProfileForm
from .models import CustomUser
from django.http import JsonResponse
import json

def home_page(request):
    """
    Homepage - Shows landing page for non-logged in users
    Redirects to dashboard if already logged in
    """
    if request.user.is_authenticated:
        return redirect('matches:dashboard')
    return render(request, 'users/home.html')


def signup_view(request):
    """
    User registration view
    Creates new user account
    """
    if request.user.is_authenticated:
        return redirect('matches:dashboard')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                # Log the user in after registration
                login(request, user)
                messages.success(request, 'Account created successfully! Welcome to BuddhaMilan.')
                return redirect('profiles:setup_profile')
            except Exception as e:
                messages.error(request, f'Error creating account: {str(e)}')
        else:
            # Show form errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'users/signup.html', {'form': form})


def login_view(request):
    """
    User login view
    """
    if request.user.is_authenticated:
        return redirect('matches:dashboard')
    
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            
            if user is not None:
                if user.is_blocked:
                    messages.error(request, 'Your account has been blocked. Please contact support.')
                    return render(request, 'users/login.html', {'form': form})
                
                login(request, user)
                messages.success(request, f'Welcome back, {user.full_name}!')
                
                # Redirect to next parameter if exists
                next_url = request.GET.get('next')
                if next_url:
                    return redirect(next_url)
                return redirect('matches:dashboard')
            else:
                messages.error(request, 'Invalid email or password.')
        else:
            messages.error(request, 'Please check your login credentials.')
    else:
        form = CustomAuthenticationForm()
    
    return render(request, 'users/login.html', {'form': form})


@login_required
def logout_view(request):
    """
    User logout view
    """
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('users:home')


@login_required
def profile_view(request):
    """
    View and edit user profile
    """
    user = request.user
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('users:profile')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = UserProfileForm(instance=user)
    
    return render(request, 'users/profile.html', {
        'form': form,
        'user': user
    })


@login_required
def upload_profile_photo(request):
    """
    Upload profile photo
    """
    if request.method == 'POST' and request.FILES.get('profile_photo'):
        photo = request.FILES['profile_photo']
        
        # Validate file size (max 5MB)
        if photo.size > 5 * 1024 * 1024:
            messages.error(request, 'Photo size should be less than 5MB.')
            return redirect('users:profile')
        
        # Validate file type
        if not photo.content_type.startswith('image/'):
            messages.error(request, 'Please upload a valid image file.')
            return redirect('users:profile')
        
        user = request.user
        user.profile_photo = photo
        user.save()
        messages.success(request, 'Profile photo updated successfully!')
    else:
        messages.error(request, 'Please select a photo to upload.')
    
    return redirect('users:profile')


@login_required
def delete_account(request):
    """
    Delete user account
    """
    if request.method == 'POST':
        user = request.user
        # Confirm password
        password = request.POST.get('confirm_password')
        if user.check_password(password):
            # Deactivate instead of delete (soft delete)
            user.is_active = False
            user.save()
            logout(request)
            messages.info(request, 'Your account has been deactivated.')
            return redirect('users:home')
        else:
            messages.error(request, 'Incorrect password. Account not deleted.')
    
    return render(request, 'users/delete_account.html')


@login_required
def change_password(request):
    """
    Change user password
    """
    if request.method == 'POST':
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        
        user = request.user
        
        # Check current password
        if not user.check_password(current_password):
            messages.error(request, 'Current password is incorrect.')
            return render(request, 'users/change_password.html')
        
        # Check if new passwords match
        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return render(request, 'users/change_password.html')
        
        # Check password length
        if len(new_password) < 8:
            messages.error(request, 'Password must be at least 8 characters long.')
            return render(request, 'users/change_password.html')
        
        # Set new password
        user.set_password(new_password)
        user.save()
        
        # Update session to keep user logged in
        login(request, user)
        
        messages.success(request, 'Password changed successfully!')
        return redirect('users:profile')
    
    return render(request, 'users/change_password.html')