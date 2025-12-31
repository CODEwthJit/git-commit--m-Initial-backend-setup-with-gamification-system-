from rest_framework import serializers
from .models import Quiz

class QuizSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quiz
        fields = [
            'id',
            'question',
            'option_a',
            'option_b',
            'option_c',
            'option_d',
        ]

class QuizAttemptSerializer(serializers.Serializer):
    quiz_id = serializers.IntegerField()
    selected_option = serializers.ChoiceField(
        choices = ['A','B','C','D']
    )

    