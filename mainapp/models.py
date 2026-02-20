from django.contrib.auth.models import User
from django.db import models


class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    is_done = models.BooleanField(default=False)
    time_created = models.DateTimeField(auto_now_add=True)
    time_finished = models.DateTimeField(auto_now=True)
