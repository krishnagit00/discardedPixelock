from django.db import models
from django.contrib.auth.models import User
from .utils import generate_access_code

class SecureFile(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_files')
    file_name = models.CharField(max_length=255)
    # Stores the encrypted binary data, not the raw file
    encrypted_content = models.BinaryField() 
    # The Fernet key required to decrypt this specific file
    encryption_key = models.BinaryField()
    
    access_code = models.CharField(max_length=6, unique=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_downloaded = models.BooleanField(default=False)
    downloaded_at = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.access_code:
            # Ensure uniqueness of the 6-digit code
            while True:
                code = generate_access_code()
                if not SecureFile.objects.filter(access_code=code).exists():
                    self.access_code = code
                    break
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-created_at']