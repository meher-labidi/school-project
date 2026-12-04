from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "admin", "Admin"
        USER = "user", "Utilisateur classique"

    role = models.CharField(max_length=10, choices=Role.choices, default=Role.USER)

    @property
    def is_school_admin(self):
        return self.is_superuser or self.role == self.Role.ADMIN