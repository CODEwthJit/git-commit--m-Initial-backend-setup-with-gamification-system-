from django.urls import path
from .views import LessonListView

urlpatterns = [
    path('course/<int:course_id>/',LessonListView.as_view())
]
