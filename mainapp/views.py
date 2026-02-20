from django.shortcuts import render
from django.views import generic

from .models import Task


class TaskVIEW(generic.ListView):
    model = Task
    context_object_name = 'tasks'