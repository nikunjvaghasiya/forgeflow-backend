from django.db import models
from django.contrib.auth.models import AbstractUser

class UserRole(models.TextChoices):
    ADMIN = 'admin', 'ADMIN'
    MANAGER = 'manager', 'MANAGER'
    USER = 'user', 'USER'
