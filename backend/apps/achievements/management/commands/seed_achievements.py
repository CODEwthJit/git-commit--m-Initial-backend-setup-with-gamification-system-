from django.core.management.base import BaseCommand
from apps.achievements.models import Achievement

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        achievements = [
            ("rookie", "Rookie", "Earn 50 points"),
            ("intermediate", "Intermediate", "Earn 100 points"),
            ("pro", "Pro Learner", "Earn 200 points"),
            ("quiz_master", "Quiz Master", "Pass 10 quizzes"),
        ]

        for code, title, desc in achievements:
            Achievement.objects.get_or_create(
                code=code,
                defaults={"title": title, "description": desc}
            )

        self.stdout.write(self.style.SUCCESS("Achievements seeded"))
