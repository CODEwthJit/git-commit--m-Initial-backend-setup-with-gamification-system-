from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from apps.users.models import UserProfile
from apps.progress.models import LessonProgress
from apps.progress.utils import calculate_level
from apps.achievements.utils import check_and_award_achievements

from .models import Quiz, QuizAttempt
from .serializers import QuizSerializer, QuizAttemptSerializer
POINTS_PER_CORRECT = 10

class LessonQuizListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, lesson_id):
        quizzes = Quiz.objects.filter(lesson_id=lesson_id)
        serializer = QuizSerializer(quizzes, many=True)
        return Response(serializer.data)


class QuizAttemptView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        serializer = QuizAttemptSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        quiz_id = serializer.validated_data["quiz_id"]
        selected_option = serializer.validated_data["selected_option"]

        quiz = Quiz.objects.get(id=quiz_id)

        is_correct = selected_option == quiz.correct_option
        passed = is_correct

        if is_correct:
           LessonProgress.objects.update_or_create(
               user = request.user,
               lesson = quiz.lesson,
               defaults={'completed':True}
           )

        QuizAttempt.objects.create(
            user=request.user,
            quiz=quiz,
            selected_option=selected_option,
            is_correct=is_correct,
            passed=passed
        )

        profile = UserProfile.objects.get(user=request.user)
        if is_correct:
            profile.points += POINTS_PER_CORRECT
            profile.level = calculate_level(profile.points)
            profile.save()
            
        check_and_award_achievements(request.user)

        return Response({
            "correct":is_correct,
            "points_awarded": POINTS_PER_CORRECT if is_correct else 0,
            "total_points": profile.points,
            "level": profile.level

        }, status=status.HTTP_200_OK)
        
