from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAuthor(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user


class IsAuthorOrAdminDelete(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method == 'DELETE':
            return obj.author == request.user or request.user.is_staff
        return True


class CanPublish(BasePermission):
    def has_permission(self, request, view):
        return request.user and (
            request.user.is_staff or getattr(request.user, 'is_moderator', False)
        )