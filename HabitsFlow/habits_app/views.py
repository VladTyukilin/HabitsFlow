from django.http import HttpResponse
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from HabitsFlow.habits_app.serializers import HabitSerializer, RegisterUserSerializer
from HabitsFlow.habits_app.models import Habit


def main_page(request):
    return HttpResponse("Главная Страница")


class HabitAPIView(generics.ListCreateAPIView):
    queryset = Habit.objects.all()
    serializer_class = HabitSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return Habit.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class RegisterUserAPIView(generics.CreateAPIView):
    serializer_class = RegisterUserSerializer


class HabitDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Habit.objects.all()
    serializer_class = HabitSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return Habit.objects.filter(user=self.request.user)