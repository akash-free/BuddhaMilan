"""
Notifications App - Context Processors
Adds notification counts to all templates
"""
from .models import Notification

def unread_notification_count(request):
    """
    Context processor to add unread notification count to all templates
    This makes notification count available in every page
    """
    if request.user.is_authenticated:
        try:
            unread_count = Notification.objects.filter(
                recipient=request.user,
                is_read=False
            ).count()
            return {'unread_notification_count': unread_count}
        except:
            # If there's any database issue, return 0
            return {'unread_notification_count': 0}
    return {'unread_notification_count': 0}