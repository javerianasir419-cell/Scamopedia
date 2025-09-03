# users/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Custom User model that extends Django's AbstractUser.

    - Uses `username` (from AbstractUser) as the unique identifier.
    - Enforces unique email addresses.
    - Tracks when the account was created.
    """

    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        """Return the username as the string representation of the user."""
        return self.username