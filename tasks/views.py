from django.contrib.auth.models import AnonymousUser
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Task
from .serializers import TaskSerializer
from .permissions import TaskObjectPermission


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, TaskObjectPermission]

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["status", "assigned_to"]
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "updated_at"]
    ordering = ["-created_at"]


    queryset = Task.objects.all()

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return Task.objects.none()

        user = self.request.user


        if not user or isinstance(user, AnonymousUser) or not user.is_authenticated:
            return Task.objects.none()

        if user.role in ("ADMIN", "MANAGER"):
            return Task.objects.all()

        return Task.objects.filter(assigned_to=user)

    def perform_create(self, serializer):
        user = self.request.user

        if user.role == "EMPLOYEE":
            raise PermissionDenied("Employees cannot create tasks.")

        serializer.save(created_by=user)

    def perform_update(self, serializer):
        user = self.request.user
        if user.role == "EMPLOYEE":
            # restricted_fields = {"title", "assigned_to"}
            # We only allow changes to "status" and "description"
            for field, value in self.request.data.items():
                if field not in ["status", "description"]:
                    # Check if the requested value is different from current
                    current_value = getattr(serializer.instance, field, None)
                    
                    # Special handling for ForeignKey fields (e.g. assigned_to)
                    if field == "assigned_to":
                        current_value = serializer.instance.assigned_to_id

                    if str(value) != str(current_value) and value is not None:
                         raise PermissionDenied(
                            f"Employees cannot change the '{field}' field."
                        )

        serializer.save()
