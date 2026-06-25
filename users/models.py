"""
Users App - Models
Custom User model with all fields needed for matrimony
"""
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
from datetime import date

class CustomUser(AbstractUser):
    """
    Custom User Model - extends Django's AbstractUser
    All fields needed for a matrimony site
    """
    
    # ── Personal Information ──
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    
    RELIGION_CHOICES = [
        ('THERAVADA', 'Theravada'),
        ('MAHAYANA', 'Mahayana'),
        ('VAJRAYANA', 'Vajrayana'),
        ('ZEN', 'Zen'),
        ('OTHER', 'Other'),
    ]
    
    GOTRA_CHOICES = [
        ('GAUTAMA', 'Gautama'),
        ('KASHYAPA', 'Kashyapa'),
        ('BHARADWAJA', 'Bharadwaja'),
        ('VASHISHTA', 'Vashishta'),
        ('AGASTYA', 'Agastya'),
        ('OTHER', 'Other'),
    ]
    
    MARITAL_STATUS_CHOICES = [
        ('NEVER', 'Never Married'),
        ('DIVORCED', 'Divorced'),
        ('WIDOWED', 'Widowed'),
        ('SEPARATED', 'Separated'),
    ]
    
    # Required fields
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, unique=True, null=True, blank=True)
    
    # Basic info
    full_name = models.CharField(max_length=200)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, null=True, blank=True)
    
    # Religious info
    religion = models.CharField(max_length=20, choices=RELIGION_CHOICES, default='THERAVADA')
    gotra = models.CharField(max_length=20, choices=GOTRA_CHOICES, null=True, blank=True)
    
    # Personal details
    marital_status = models.CharField(max_length=20, choices=MARITAL_STATUS_CHOICES, default='NEVER')
    height = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    
    # Professional
    education = models.CharField(max_length=200, null=True, blank=True)
    occupation = models.CharField(max_length=200, null=True, blank=True)
    income = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    
    # Location
    city = models.CharField(max_length=100, null=True, blank=True)
    state = models.CharField(max_length=100, null=True, blank=True)
    country = models.CharField(max_length=100, default='India')
    
    # About
    about_me = models.TextField(max_length=1000, null=True, blank=True)
    interests = models.TextField(max_length=500, null=True, blank=True)
    
    # Profile photo
    profile_photo = models.ImageField(
        upload_to='profile_photos/', 
        null=True, 
        blank=True,
        default='profile_photos/default.png'
    )
    
    # Premium status
    is_premium = models.BooleanField(default=False)
    premium_expiry = models.DateTimeField(null=True, blank=True)
    
    # Verification
    is_verified = models.BooleanField(default=False)
    verification_documents = models.FileField(
        upload_to='verification_docs/', 
        null=True, 
        blank=True
    )
    
    # Activity
    last_active = models.DateTimeField(auto_now=True)
    is_online = models.BooleanField(default=False)
    
    # For matching
    looking_for_gender = models.CharField(max_length=1, choices=GENDER_CHOICES, null=True, blank=True)
    looking_for_age_min = models.IntegerField(null=True, blank=True)
    looking_for_age_max = models.IntegerField(null=True, blank=True)
    
    # Privacy
    show_phone = models.BooleanField(default=False)
    show_email = models.BooleanField(default=False)
    show_income = models.BooleanField(default=False)
    
    # Account status
    is_active = models.BooleanField(default=True)
    is_blocked = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'users'
        ordering = ['-created_at']
        
    def __str__(self):
        return self.full_name or self.username
    
    @property
    def age(self):
        """Calculate age from date of birth"""
        if self.date_of_birth:
            today = date.today()
            return today.year - self.date_of_birth.year - (
                (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
            )
        return None
    
    @property
    def is_premium_active(self):
        """Check if premium subscription is active"""
        if self.is_premium and self.premium_expiry:
            return timezone.now() < self.premium_expiry
        return False
    
    @property
    def display_name(self):
        """Return display name"""
        return self.full_name or self.username
    
    def save(self, *args, **kwargs):
        # Set username to email if not provided
        if not self.username:
            self.username = self.email
        super().save(*args, **kwargs)