from rest_framework import serializers
from .models import Pet, Breed, Species

class SpeciesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Species
        fields = '__all__'

class BreedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Breed
        fields = '__all__'

class PetSerializer(serializers.ModelSerializer):
    breed_name = serializers.CharField(source='breed.name', read_only=True)

    class Meta:
        model = Pet
        fields = ['id', 'name', 'birth_date', 'medical_history', 'photos_url', 'breed', 'breed_name', 'special_cares', 'characteristics']
        read_only_fields = ['owner'] 