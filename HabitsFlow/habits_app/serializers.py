from rest_framework import serializers
from HabitsFlow.habits_app.models import Habit
from django.contrib.auth.models import User

class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = ('title', 'description', 'user')
        read_only_fields = ('user',)


class RegisterUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password')


    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user