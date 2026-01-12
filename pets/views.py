from rest_framework import viewsets, permissions
from .models import Pet, Species, Breed
from .serializers import PetSerializer, SpeciesSerializer, BreedSerializer

from rest_framework import viewsets, permissions, exceptions
from .models import Pet, Species, Breed
from .serializers import PetSerializer, SpeciesSerializer, BreedSerializer
from django_filters.rest_framework import DjangoFilterBackend

class PetViewSet(viewsets.ModelViewSet):
    serializer_class = PetSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # GET: Solo mis mascotas
        return Pet.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        # POST: Asigna dueño automático
        serializer.save(owner=self.request.user)

    def perform_destroy(self, instance):
        # DELETE: Validación extra antes de borrar
        # Ejemplo: No borrar si tiene reservas activas (lógica futura)
        instance.delete()

# Vistas simples para catálogos
class SpeciesViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Species.objects.all()
    serializer_class = SpeciesSerializer

class BreedViewSet(viewsets.ReadOnlyModelViewSet): # ReadOnly porque el usuario no crea razas
    queryset = Breed.objects.all()
    serializer_class = BreedSerializer
    permission_classes = [permissions.IsAuthenticated] # O AllowAny si quieres que sea público
    
    # Habilitar filtro por especie
    filter_backends = [DjangoFilterBackend] 
    filterset_fields = ['species']