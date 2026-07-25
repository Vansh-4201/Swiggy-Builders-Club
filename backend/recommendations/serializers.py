from rest_framework import serializers

from .models import UserInteraction


class UserInteractionSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserInteraction

        fields = [
            "id",
            "interaction_type",
            "restaurant_id",
            "restaurant_name",
            "food_item",
            "search_query",
            "rating",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
        ]