from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminRoleOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user.is_authenticated:
            return False
        if request.method in SAFE_METHODS:
            return True
        return user.is_school_admin