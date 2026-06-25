"""
Notifications App - Models
Stores all notifications for users
"""
from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()

class Notification(models.Model):
    """
    Notification model for all user notifications
    Types: connect_request, connect_accepted, message, etc.
    """
    NOTIFICATION_TYPES = [
        ('CONNECT_REQUEST', 'Connect Request'),
        ('CONNECT_ACCEPTED', 'Connect Accepted'),
        ('CONNECT_REJECTED', 'Connect Rejected'),
        ('NEW_MESSAGE', 'New Message'),
        ('PROFILE_VIEW', 'Profile View'),
        ('MATCH', 'New Match'),
        ('PREMIUM', 'Premium Update'),
        ('SYSTEM', 'System'),
    ]
    
    # Who receives this notification
    recipient = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    
    # Who triggered this notification (optional)
    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='sent_notifications'
    )
    
    # Notification type
    notification_type = models.CharField(
        max_length=20,
        choices=NOTIFICATION_TYPES,
        default='SYSTEM'
    )
    
    # Content
    title = models.CharField(max_length=200)
    message = models.TextField()
    link = models.URLField(max_length=500, null=True, blank=True)
    
    # Related object ID (for linking to specific objects)
    object_id = models.IntegerField(null=True, blank=True)
    object_type = models.CharField(max_length=50, null=True, blank=True)
    
    # Status
    is_read = models.BooleanField(default=False)
    is_deleted = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    read_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'notifications'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['recipient', '-created_at']),
            models.Index(fields=['recipient', 'is_read']),
        ]
    
    def __str__(self):
        return f"{self.title} - {self.recipient.full_name}"
    
    def mark_as_read(self):
        """Mark notification as read"""
        if not self.is_read:
            self.is_read = True
            self.read_at = timezone.now()
            self.save()
    
    @classmethod
    def create_notification(cls, recipient, sender, notification_type, title, message, link=None, object_id=None, object_type=None):
        """
        Helper method to create a notification
        """
        notification = cls(
            recipient=recipient,
            sender=sender,
            notification_type=notification_type,
            title=title,
            message=message,
            link=link,
            object_id=object_id,
            object_type=object_type
        )
        notification.save()
        return notification
    
    @classmethod
    def get_unread_count(cls, user):
        """Get unread notification count for a user"""
        return cls.objects.filter(
            recipient=user,
            is_read=False,
            is_deleted=False
        ).count()