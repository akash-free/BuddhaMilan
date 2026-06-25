"""
Connect App - Views
Send, accept, reject connection requests
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from users.models import CustomUser

@login_required
def connect_requests(request):
    """View all connection requests"""
    return render(request, 'connect/requests.html')

@login_required
def send_request(request, user_id):
    """Send connection request to another user"""
    if request.method == 'POST':
        to_user = get_object_or_404(CustomUser, id=user_id)
        messages.success(request, f'Request sent to {to_user.full_name}')
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error'}, status=400)

@login_required
def accept_request(request, request_id):
    """Accept a connection request"""
    messages.success(request, 'Request accepted')
    return redirect('connect:requests')

@login_required
def reject_request(request, request_id):
    """Reject a connection request"""
    messages.info(request, 'Request rejected')
    return redirect('connect:requests')

@login_required
def connections(request):
    """View all connections"""
    return render(request, 'connect/connections.html')