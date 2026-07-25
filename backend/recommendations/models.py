from django.db import models

from django.contrib.auth.models import User

class Restaurant(models.Model):
    swiggy_restaurant_id = models.CharField(
        max_length=255,
        unique=True
    )

    name = models.CharField(
        max_length=255
    )

    cuisines = models.JSONField(
        default=list,
        blank=True
    )

    rating = models.FloatField(
        null=True,
        blank=True
    )

    cost_for_two = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    address = models.TextField(
        blank=True
    )

    city = models.CharField(
        max_length=100,
        blank=True
    )

    latitude = models.FloatField(
        null=True,
        blank=True
    )

    longitude = models.FloatField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.name


class Dish(models.Model):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name="dishes"
    )

    swiggy_dish_id = models.CharField(
        max_length=255,
        blank=True
    )

    name = models.CharField(
        max_length=255
    )

    description = models.TextField(
        blank=True
    )

    price = models.FloatField(
        null=True,
        blank=True
    )

    is_vegetarian = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.name} - {self.restaurant.name}"
    


class UserInteraction(models.Model):

    INTERACTION_TYPES = [
        ("search", "Search"),
        ("view", "View"),
        ("click", "Click"),
        ("like", "Like"),
        ("dislike", "Dislike"),
        ("order", "Order"),
        ("rating", "Rating"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="interactions",
    )

    interaction_type = models.CharField(
        max_length=20,
        choices=INTERACTION_TYPES,
    )

    restaurant_id = models.CharField(
        max_length=255,
        blank=True,
        null=True,
    )

    restaurant_name = models.CharField(
        max_length=255,
        blank=True,
        null=True,
    )

    food_item = models.CharField(
        max_length=255,
        blank=True,
        null=True,
    )

    search_query = models.CharField(
        max_length=255,
        blank=True,
        null=True,
    )

    rating = models.PositiveIntegerField(
        blank=True,
        null=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    def __str__(self):
        return (
            f"{self.user.username} - "
            f"{self.interaction_type} - "
            f"{self.restaurant_name}"
        )