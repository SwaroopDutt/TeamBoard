import uuid
from django.db import models
from django.contrib.auth.models import User


class Company(models.Model):
    ROLE_CHOICES = [
        ('CLIENT', 'Client'),
        ('ADMIN', 'Admin'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='company')
    company_name = models.CharField(max_length=255)
    api_key = models.CharField(max_length=100, unique=True, blank=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='CLIENT')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.company_name} ({self.role})"
