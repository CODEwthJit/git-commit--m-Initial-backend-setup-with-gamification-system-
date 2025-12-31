from .models import Achievement, UserAchievement
from apps.users.models import UserProfile
from apps.achievements.models import Achievement, UserAchievement


def check_and_award_achievements(user):
    profile = UserProfile.objects.get(user=user)

    achievements = Achievement.objects.all()

    for achievement in achievements:
        already_unlocked = UserAchievement.objects.filter(
            user=user, achievement=achievement
        ).exists()

        if already_unlocked:
            continue

        if achievement.points_required is not None:
            if profile.points < achievement.points_required:
                continue

        if achievement.level_required is not None:
            if profile.level < achievement.level_required:
                continue

        UserAchievement.objects.create(
            user=user,
            achievement=achievement
        )

def award_achievement(user, code):
    achievement = Achievement.objects.get(code=code)
    UserAchievement.objects.get_or_create(
        user=user,
        achievement=achievement
    )