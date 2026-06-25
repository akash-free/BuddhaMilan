"""
Notifications App - Views
Display and manage notifications
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.core.paginator import Paginator
from .models import Notification

@login_required
def notification_list(request):
    """
    List all notifications for the current user
    """
    notifications = Notification.objects.filter(
        recipient=request.user,
        is_deleted=False
    ).order_by('-created_at')
    
    # Mark all as read when viewing list
    unread_count = notifications.filter(is_read=False).count()
    if unread_count > 0:
        notifications.filter(is_read=False).update(is_read=True)
    
    # Pagination
    paginator = Paginator(notifications, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'notifications': page_obj,
        'total_count': notifications.count(),
        'unread_count': 0,  # All are marked read when viewing
    }
    
    return render(request, 'notifications/list.html', context)


@login_required
def mark_read(request, notification_id):
    """
    Mark a single notification as read
    """
    if request.method == 'POST':
        notification = get_object_or_404(
            Notification, 
            id=notification_id, 
            recipient=request.user
        )
        notification.mark_as_read()
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'status': 'success'})
        
    return redirect('notifications:list')


@login_required
def mark_all_read(request):
    """
    Mark all notifications as read
    """
    if request.method == 'POST':
        Notification.objects.filter(
            recipient=request.user,
            is_read=False,
            is_deleted=False
        ).update(is_read=True)
        
        messages.success(request, 'All notifications marked as read.')
        
    return redirect('notifications:list')


@login_required
def delete_notification(request, notification_id):
    """
    Delete (soft delete) a notification
    """
    if request.method == 'POST':
        notification = get_object_or_404(
            Notification, 
            id=notification_id, 
            recipient=request.user
        )
        notification.is_deleted = True
        notification.save()
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'status': 'success'})
    
    return redirect('notifications:list')