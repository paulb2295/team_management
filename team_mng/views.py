from multiprocessing.spawn import prepare

from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from team_mng.models import Task, Profile


class TaskListView(ListView):
    model = Task


class TaskCreateView(CreateView):
    model = Task
    fields = "__all__"
    success_url = reverse_lazy('task-list')


class TaskUpdateView(UpdateView):
    model = Task
    fields = "__all__"
    success_url = reverse_lazy('task-list')


class TaskDeleteView(DeleteView):
    model = Task
    success_url = reverse_lazy('task-list')


def profile_view(request, profile_name):
    profile = get_object_or_404(Profile, name=profile_name)
    tasks = profile.tasks.all()
    context = {
        'profile': profile,
        'tasks': tasks
    }
    return render(request, 'team_mng/profile.html', context)
