from django.conf import settings
from django.db import models


class Habit(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    timecreated = models.DateTimeField(auto_now_add=True)
    timeupdated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
