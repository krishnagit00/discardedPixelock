import uuid
import secrets
import string
from django.db import models
from django.utils import timezone
from datetime import timedelta

def generate_transfer_code():
    # Generates a 6-character alphanumeric code like Curato
    return ''.join(secrets.choice(string.ascii_uppercase + string.digits) for _ in range(6))

class Transfer(models.Model):
    # The actual content being sent
    text_content = models.TextField(blank=True, null=True)
    
    # Unique 6-digit code for "Receive" feature
    access_code = models.CharField(max_length=10, unique=True, default=generate_transfer_code)
    
    # Expiry logic (Curato transfers usually expire quickly)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    # Track if it was a file or text (Optional, for UI icons in History)
    is_file = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.expires_at:
            # Default to 24-hour expiry
            self.expires_at = timezone.now() + timedelta(hours=24)
        super().save(*args, **kwargs)

    def is_expired(self):
        return timezone.now() > self.expires_at

    def __str__(self):
        return f"Transfer {self.access_code}"
