from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from django.contrib.auth.models import AnonymousUser
from rest_framework.views import APIView

from .serializers import LogoutSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from .models import User
from .serializers import RegisterSerializer, UserListSerializer, RoleUpdateSerializer


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class UserListView(generics.ListAPIView):
    serializer_class = UserListSerializer
    permission_classes = [IsAuthenticated]
    queryset = User.objects.all()  # <-- ekle

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return User.objects.none()

        user = self.request.user
        if not user or isinstance(user, AnonymousUser) or not user.is_authenticated:
            return User.objects.none()

        if user.role == "ADMIN":
            return User.objects.all().order_by("id")
        
        if user.role == "MANAGER":
            return User.objects.filter(role="EMPLOYEE").order_by("id")

        raise PermissionDenied("Only admins and managers can list users.")

class UpdateUserRoleView(generics.UpdateAPIView):
    serializer_class = RoleUpdateSerializer
    permission_classes = [IsAuthenticated]
    queryset = User.objects.all()
    lookup_url_kwarg = "user_id"

    def perform_update(self, serializer):
        user = self.request.user
        if user.role != "ADMIN":
            raise PermissionDenied("Only admins can change roles.")
        serializer.save()


class LogoutView(generics.GenericAPIView):
    serializer_class = LogoutSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        refresh = serializer.validated_data["refresh"]
        token = RefreshToken(refresh)
        token.blacklist()

        return Response({"success": True})

