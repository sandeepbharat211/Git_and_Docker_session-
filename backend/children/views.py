from rest_framework import permissions, viewsets

from .models import ChildProfile
from .serializers import ChildProfileSerializer


class IsParent(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == "parent")


class ChildProfileViewSet(viewsets.ModelViewSet):
    serializer_class = ChildProfileSerializer
    permission_classes = [IsParent]

    def get_queryset(self):
        # Parent sirf apne bachchon ko dekh sakta hai
        return ChildProfile.objects.filter(parent=self.request.user)

    def perform_create(self, serializer):
        serializer.save(parent=self.request.user)