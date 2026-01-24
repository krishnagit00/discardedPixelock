from django.db import models
from django.contrib.auth.hashers import make_password, check_password

class Locker(models.Model):
    # Name of the locker/cell
    name = models.CharField(max_length=100, unique=True)
    
    # Content inside the locker
    content = models.TextField()
    
    # Hashed password for security
    password = models.CharField(max_length=128)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def set_locker_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_locker_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.name
