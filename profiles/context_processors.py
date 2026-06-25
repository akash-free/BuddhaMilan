"""
Profiles App - Context Processors
Adds user profile data to all templates
"""
from users.models import CustomUser

def user_profile_context(request):
    """
    Context processor to add user profile data to all templates
    """
    context = {}
    
    if request.user.is_authenticated:
        try:
            user = request.user
            context['user_profile'] = user
            context['user_full_name'] = user.full_name
            context['is_premium_user'] = user.is_premium_active
        except:
            pass
    
    return context