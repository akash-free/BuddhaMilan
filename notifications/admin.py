"""
Notifications App - Admin Configuration
"""
from django.contrib import admin
from .models import Notification

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'recipient', 'sender', 'notification_type', 'is_read', 'created_at')
    list_filter = ('notification_type', 'is_read', 'created_at')
    search_fields = ('title', 'message', 'recipient__full_name', 'recipient__email')
    readonly_fields = ('created_at', 'read_at')
    
    fieldsets = (
        ('Notification Info', {
            'fields': ('recipient', 'sender', 'notification_type', 'title', 'message')
        }),
        ('Link & Objects', {
            'fields': ('link', 'object_id', 'object_type'),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('is_read', 'is_deleted', 'read_at')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )