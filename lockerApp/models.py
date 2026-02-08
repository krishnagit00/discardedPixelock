from django.db import models
from django.contrib.auth.hashers import make_password, check_password
from django.utils.text import slugify
from django.utils import timezone
from datetime import timedelta

class Locker(models.Model):
    # Name of the locker/cell
    name = models.CharField(max_length=100, unique=True)
    # URL-friendly version of the name
    slug = models.SlugField(max_length=150, unique=True, blank=True)
    
    # Content inside the locker
    content = models.TextField()
    
    # Hashed password for security
    password = models.CharField(max_length=128)
    
    # Expiration logic
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        # Automatically generate slug from name if not provided
        if not self.slug:
            self.slug = slugify(self.name)
        
        # Default expiration: 24 hours from creation if not set
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(hours=24)
            
        super(Locker, self).save(*args, **kwargs)

    @property
    def is_expired(self):
        return timezone.now() > self.expires_at

    def set_locker_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_locker_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.name
