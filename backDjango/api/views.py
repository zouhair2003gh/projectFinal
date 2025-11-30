from rest_framework import viewsets, permissions
from .models import Person
from .serializers import PersonSerializer
from rest_framework.permissions import IsAuthenticated

class IsOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user

class PersonViewSet(viewsets.ModelViewSet):
    serializer_class = PersonSerializer
    permission_classes = [IsAuthenticated, IsOwner]
    
    def get_queryset(self):
        # كل مستخدم يرى فقط الأشخاص الذين أضافهم
        return Person.objects.filter(owner=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
