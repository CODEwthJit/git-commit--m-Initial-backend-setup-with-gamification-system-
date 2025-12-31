from django.urls import path
from .views import LessonQuizListView, QuizAttemptView

urlpatterns = [
    path('lesson/<int:lesson_id>/', LessonQuizListView.as_view(), name='lesson-quizzes'),
    path('attempt/', QuizAttemptView.as_view()),
]
