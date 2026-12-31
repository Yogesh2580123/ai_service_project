from rest_framework.permissions import BasePermission
from .models import User


class IsSuperAdmin(BasePermission):
    message = "Only super-admin can update users role"

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and getattr(request.user, "role", None) in {"admin", "super-admin"})


