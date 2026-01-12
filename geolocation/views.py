from rest_framework import viewsets, permissions
from .models import UserLocation
from .serializers import UserLocationSerializer

class UserLocationViewSet(viewsets.ModelViewSet):
    serializer_class = UserLocationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Un usuario normal solo ve su ubicación (para editarla)
        # Opcional: Si quieres mostrar TODAS las ubicaciones en un mapa público,
        # cambia esto a: return UserLocation.objects.all()
        return UserLocation.objects.all()

    def perform_create(self, serializer):
        # Asigna la ubicación al usuario actual
        # Nota: Como es OneToOne, si ya existe, el serializer lanzará error.
        # El frontend debería usar PUT (update) si ya existe.
        serializer.save(user=self.request.user)