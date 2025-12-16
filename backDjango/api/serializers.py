from rest_framework import serializers
from .models import Person

class PersonSerializer(serializers.ModelSerializer):
    photo_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Person
        fields = ['id', 'nom', 'prenom', 'matricule', 'date_naissance', 
                  'situation_familiale', 'grade', 'photo', 'photo_url', 
                  'created_at', 'updated_at']
        read_only_fields = ['owner', 'created_at', 'updated_at', 'photo_url']
    
    def get_photo_url(self, obj):
        if obj.photo:
            # Construire l'URL absolue
            request = self.context.get('request')
            if request is not None:
                return request.build_absolute_uri(obj.photo.url)
            return obj.photo.url
        return None
    
    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        # Gérer la suppression de l'ancienne photo si une nouvelle est fournie
        if 'photo' in validated_data and instance.photo:
            instance.photo.delete(save=False)
        return super().update(instance, validated_data)