from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import LogoutView

from .views import RegisterView, UserListView, UpdateUserRoleView

urlpatterns = [
    # auth
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("logout/", LogoutView.as_view(), name="logout"),
    # admin 
    path("users/", UserListView.as_view(), name="user_list"),
    path("users/<int:user_id>/role/", UpdateUserRoleView.as_view(), name="user_role_update"),
]
