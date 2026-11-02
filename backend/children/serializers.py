from rest_framework import serializers

from .models import ChildProfile

ALLOWED_INTERESTS = {"animals", "numbers", "stories", "music", "nature", "art", "space"}
ALLOWED_GOALS = {5, 10, 15}


class ChildProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChildProfile
        fields = [
            "id", "display_name", "buddy", "age_band",
            "interests", "daily_goal_minutes", "created_at",
        ]
        read_only_fields = ["id", "created_at"]

    def validate_interests(self, value):
        if not isinstance(value, list) or not set(value) <= ALLOWED_INTERESTS:
            raise serializers.ValidationError("Invalid interests.")
        return value

    def validate_daily_goal_minutes(self, value):
        if value not in ALLOWED_GOALS:
            raise serializers.ValidationError("Choose 5, 10 or 15 minutes.")
        return value