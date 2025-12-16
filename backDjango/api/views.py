from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Person
from .serializers import PersonSerializer

class IsOwner(permissions.BasePermission):
    """
    Permission personnalisée pour s'assurer que seul le propriétaire 
    peut accéder à l'objet Person.
    """
    def has_object_permission(self, request, view, obj):
        # Vérifier que l'utilisateur est le propriétaire de la personne
        return obj.owner == request.user

class PersonViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les opérations CRUD sur les personnes.
    Gère également l'upload des photos.
    """
    serializer_class = PersonSerializer
    permission_classes = [IsAuthenticated, IsOwner]
    
    def get_queryset(self):
        """
        Retourne uniquement les personnes appartenant à l'utilisateur connecté,
        triées par date de création décroissante.
        """
        return Person.objects.filter(owner=self.request.user).order_by('-created_at')
    
    def get_serializer_context(self):
        """
        Passe le contexte de la requête au serializer pour construire
        les URLs absolues des photos.
        """
        return {'request': self.request}
    
    def perform_create(self, serializer):
        """
        Lors de la création, assigne automatiquement l'utilisateur
        connecté comme propriétaire.
        """
        serializer.save(owner=self.request.user)
    
    def create(self, request, *args, **kwargs):
        """
        Gestion de la création avec upload de photo.
        """
        # Valider et sauvegarder via le serializer
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
    
    def update(self, request, *args, **kwargs):
        """
        Gestion de la mise à jour avec upload de photo.
        """
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        
        # Préparer les données pour la mise à jour
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        
        # Si une nouvelle photo est fournie, l'ancienne sera automatiquement supprimée
        # grâce au serializer
        self.perform_update(serializer)
        
        if getattr(instance, '_prefetched_objects_cache', None):
            # Si 'prefetch_related' a été appliqué, nous devons invalider le cache
            instance._prefetched_objects_cache = {}
        
        return Response(serializer.data)
    
    def partial_update(self, request, *args, **kwargs):
        """
        Gestion de la mise à jour partielle (PATCH).
        """
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """
        Gestion de la suppression.
        La photo sera automatiquement supprimée grâce à la méthode delete() du modèle.
        """
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)