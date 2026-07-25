from django.db import models
from django.contrib.auth.models import User


class UserPreference(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="preferences"
    )

    preferred_cuisines = models.JSONField(
        default=list,
        blank=True
    )

    dietary_preferences = models.JSONField(
        default=list,
        blank=True
    )

    budget_min = models.PositiveIntegerField(
        default=0
    )

    budget_max = models.PositiveIntegerField(
        default=1000
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.user.username}'s preferences"
    
    
