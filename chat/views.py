"""
Chat App - Views
Messaging between connected users
"""
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required

@login_required
def inbox(request):
    """Show all conversations"""
    return render(request, 'chat/inbox.html')

@login_required
def conversation(request, user_id):
    """Show conversation with a specific user"""
    return render(request, 'chat/conversation.html', {'user_id': user_id})

@login_required
def send_message(request, user_id):
    """Send a message"""
    return redirect('chat:conversation', user_id=user_id)