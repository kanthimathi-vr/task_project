from django.urls import path
from .views import (
    TaskListCreateView,
    TaskDetailView,
    mark_task_completed,
    api_root
)

urlpatterns = [
    path('', api_root, name='api-root'),  # Fix for /api/ 404
    path('tasks/', TaskListCreateView.as_view(), name='task-list-create'),
    path('tasks/<int:pk>/', TaskDetailView.as_view(), name='task-detail'),
    path('tasks/<int:pk>/complete/', mark_task_completed, name='task-complete'),
]
