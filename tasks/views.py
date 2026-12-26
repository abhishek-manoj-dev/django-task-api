from rest_framework import viewsets
from .models import Task
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer

    def get_queryset(self):
        # select_related avoids an extra query for the owner of each task.
        qs = Task.objects.select_related("owner").filter(owner=self.request.user)
        completed = self.request.query_params.get("completed")
        if completed is not None:
            qs = qs.filter(completed=completed.lower() == "true")
        return qs

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
