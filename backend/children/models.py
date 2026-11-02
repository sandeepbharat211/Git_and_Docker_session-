from django.db import models

# Create your models here.
from django.conf import settings
from django.db import models


class ChildProfile(models.Model):
    class AgeBand(models.TextChoices):
        TOGETHER = "1-3", "Ages 1-3 (together)"
        FOUNDATIONS = "4-6", "Ages 4-6 (foundations)"
        CHALLENGES = "7-10", "Ages 7-10 (challenges)"

    class Buddy(models.TextChoices):
        FOX = "fox", "Fox"
        OWL = "owl", "Owl"
        BUNNY = "bunny", "Bunny"
        BEAR = "bear", "Bear"

    parent = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="children"
    )
    display_name = models.CharField(max_length=30)
    buddy = models.CharField(max_length=10, choices=Buddy.choices, default=Buddy.FOX)
    age_band = models.CharField(max_length=5, choices=AgeBand.choices)
    interests = models.JSONField(default=list, blank=True)
    daily_goal_minutes = models.PositiveSmallIntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.display_name} ({self.age_band})"