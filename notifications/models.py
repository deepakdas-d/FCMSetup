# notifications/models.py
from django.db import models
from django.contrib.auth.models import User

class DeviceToken(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    token = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.user:
            return f"{self.user} - {self.token[:10]}"
        return f"Anonymous - {self.token[:10]}"