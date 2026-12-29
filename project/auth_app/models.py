from django.db import models
from django.contrib.auth.models import AbstractUser

role = [
    ('user', 'user'),
    ('admin', 'admin'),
    ('sub-admin', 'sub-admin'),
    ('super-admin', 'super-admin')
]

class User(AbstractUser):
    role = models.CharField(max_length=50, choices=role, default='user')

