from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.users.models import UserProfile
from apps.progress.models import LessonProgress
from apps.quizzes.models import QuizAttempt
from apps.achievements.models import UserAchievement


class StudentDashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        profile = UserProfile.objects.get(user=user)

        lessons_completed = LessonProgress.objects.filter(
            user=user,
            completed=True
        ).count()

        quizzes_attempted = QuizAttempt.objects.filter(user=user).count()

        quizzes_passed = QuizAttempt.objects.filter(
            user=user,
            passed=True
        ).count()

        achievements = UserAchievement.objects.filter(
            user=user
        ).select_related("achievement")

        achievement_data = [
            {
                "title": ua.achievement.title,
                "icon": ua.achievement.icon
            }
            for ua in achievements
        ]

        return Response({
            "username": user.username,
            "points": profile.points,
            "level": profile.level,
            "lessons_completed": lessons_completed,
            "quizzes_attempted": quizzes_attempted,
            "quizzes_passed": quizzes_passed,
            "achievements": achievement_data
        })
