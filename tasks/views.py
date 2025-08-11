from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Task
from .serializers import TaskSerializer
from django_filters.rest_framework import DjangoFilterBackend

class TaskListCreateView(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status']

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer


# fbv
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Task
from .serializers import TaskSerializer

@api_view(['POST'])
def mark_task_completed(request, pk):
    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return Response({'error': 'Task not found'}, status=404)
    
    task.status = 'Completed'
    task.save()
    serializer = TaskSerializer(task)
    return Response(serializer.data)

@api_view(['GET'])
def api_root(request):
    return Response({
        "List/Create Tasks": "/api/tasks/",
        "Get/Update/Delete Task": "/api/tasks/<pk>/",
        "Mark Task Completed": "/api/tasks/<pk>/complete/",
        "Filter by Status": "/api/tasks/?status=Pending"
    })