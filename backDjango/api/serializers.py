from rest_framework import serializers
from .models import Person

class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Person
        fields = ['id','nom','prenom','matricule','date_naissance','situation_familiale','created_at','updated_at']
