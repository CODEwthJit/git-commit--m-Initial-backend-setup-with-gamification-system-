from django.db import models
from apps.lessons.models import Lesson
from django.contrib.auth.models import User

class Quiz(models.Model):
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name= 'quizzes'
    )
    question = models.CharField(max_length=1000)
    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    option_d = models.CharField(max_length=200)
    correct_option = models.CharField(
        max_length=1,
        choices=[('A','A'),('B','B'),('C','C'),('D','D')]
    )
    def __str__(self):
        return self.question

class QuizAttempt(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)    
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    selected_option = models.CharField(
        max_length=1,
        choices=[('A','A'),('B','B'), ('C','C'), ('D','D')]
    )
    is_correct = models.BooleanField()
    attempted_at = models.DateTimeField(auto_now_add=True)
    passed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.quiz.id}"
    
