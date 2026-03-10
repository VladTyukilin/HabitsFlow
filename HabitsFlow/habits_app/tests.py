from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from HabitsFlow.habits_app.models import Habit


class RegisterUserTest(APITestCase):
    def test_register_user(self):
        data = {
            'username': 'test_user',
            'email': 'test@mail.ru',
            'password': 'testpass123'
        }

        response = self.client.post('/api/register/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_get_habits(self):
        user = User.objects.create_user(username='test', password='test123')
        refresh_token = RefreshToken.for_user(user)
        access_token = str(refresh_token.access_token)
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + access_token)
        response = self.client.get('/api/habits/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_habits(self):
        user = User.objects.create_user(username='test', password='test123')
        refresh_token = RefreshToken.for_user(user)
        access_token = str(refresh_token.access_token)
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + access_token)

        data = {
            'title': 'test_title',
            'description': 'test_description',
            'user': user.id,
        }

        response = self.client.post('/api/habits/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_delete_habits(self):
        user = User.objects.create_user(username='test', password='test123')
        refresh_token = RefreshToken.for_user(user)
        access_token = str(refresh_token.access_token)
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + access_token)

        data = {
            'title': 'test_title_for_delete',
            'description': 'test_description_for_delete',
            'user': user,
        }

        habit = Habit.objects.create(**data)
        response = self.client.delete(f'/api/habits/{habit.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
