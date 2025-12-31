from django.db import models
from django.contrib.auth.models import User

class Achievement(models.Model):
    code = models.CharField(max_length=50, unique=True)
    title = models.CharField(max_length=100)
    description = models.TextField()
    points_required = models.IntegerField(blank=True, null = True)
    level_required = models.IntegerField(blank=True, null = True)

    def __str__(self):
        return self.title
    
class UserAchievement(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE)
    unlocked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user','achievement')

    def __str__(self):
        return f"{self.user.username} -> {self.achievement.title}"   
