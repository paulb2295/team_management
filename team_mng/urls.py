from django.urls import path

from team_mng.views import TaskListView, TaskCreateView, TaskUpdateView, TaskDeleteView, profile_view

urlpatterns = [
    path('', TaskListView.as_view(), name="task-list"),
    path('task/create/', TaskCreateView.as_view(), name="task-create"),
    path('task/<int:pk>/update/', TaskUpdateView.as_view(), name="task-update"),
    path('task/<int:pk>/delete/', TaskDeleteView.as_view(), name="task-delete"),
    path('<str:profile_name>/', profile_view, name="profile")
]
