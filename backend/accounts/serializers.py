from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from .models import User


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["id", "name", "email", "password"]

    def validate_password(self, value):
        if len(value) < 12:
            raise serializers.ValidationError("Use at least 12 characters.")
        if not any(c.isdigit() for c in value):
            raise serializers.ValidationError("Include at least one number.")
        validate_password(value)
        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "name", "email", "role"]