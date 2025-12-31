from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Lesson
from apps.progress.models import LessonProgress

class LessonListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, course_id):
        lessons = Lesson.objects.filter(course_id=course_id).order_by('order')
        response = []

        for lesson in lessons:
            if lesson.order == 1:
                unlocked = True
            else:
                prev_lesson = Lesson.objects.get(
                    course_id=course_id,
                    order=lesson.order - 1
                )
                unlocked = LessonProgress.objects.filter(
                    user=request.user,
                    lesson=prev_lesson,
                    completed=True
                ).exists()

            response.append({
                "id": lesson.id,
                "title": lesson.title,
                "unlocked": unlocked
            })

        return Response(response)



