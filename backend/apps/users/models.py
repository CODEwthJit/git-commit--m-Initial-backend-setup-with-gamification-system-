from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('admin', 'Admin'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    # 🎮 GAMIFICATION FIELDS
    points = models.IntegerField(default=0)
    level = models.IntegerField(default=1)

    # Teacher-only
    years_of_experience = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} | Level {self.level} | {self.points} pts"
