from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.Serializer):
    user_id = serializers.IntegerField()
    title = serializers.CharField(max_length=100)
    description = serializers.CharField(max_length=200)
    is_done = serializers.BooleanField()