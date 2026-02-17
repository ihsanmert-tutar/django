from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrManager(BasePermission):

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.role in ("ADMIN", "MANAGER"))


class TaskObjectPermission(BasePermission):

    def has_object_permission(self, request, view, obj):
        user = request.user

        if user.role == "ADMIN":
            return True

        if user.role == "MANAGER":
            if request.method == "DELETE":
                return False
            return True

        if obj.assigned_to_id != user.id:
            return False

        if request.method in SAFE_METHODS:
            return True

      
        if request.method in ("PUT", "PATCH"):
            return True

     
        if request.method == "DELETE":
            return False

        return False
