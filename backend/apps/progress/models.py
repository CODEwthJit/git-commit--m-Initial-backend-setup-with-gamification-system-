from django.db import models
from django.contrib.auth.models import User
from apps.lessons.models import Lesson

class LessonProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)

    class Meta:
        unique_together = ('user','lesson')

    def __str__(self):
        return f"{self.user.username} - {self.lesson.title}"    

