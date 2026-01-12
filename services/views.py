from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Service
from .serializers import ServiceSerializer

# ---------------------------------------------------------------------
# PERMISO PERSONALIZADO
# ---------------------------------------------------------------------
class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Permite leer a cualquiera (GET), pero solo el dueño 
    del servicio puede editar o eliminar (PUT, PATCH, DELETE).
    """
    def has_object_permission(self, request, view, obj):
        # Métodos seguros: GET, HEAD, OPTIONS
        if request.method in permissions.SAFE_METHODS:
            return True
        # Escritura: Solo si el usuario es el provider del servicio
        return obj.provider == request.user

# ---------------------------------------------------------------------
# VIEWSET PRINCIPAL
# ---------------------------------------------------------------------
class ServiceViewSet(viewsets.ModelViewSet):
    serializer_class = ServiceSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    
    # BÚSQUEDA
    filter_backends = [filters.SearchFilter]
    # MEJORA: Agregamos 'city' (del modelo Service) a la búsqueda.
    # Antes buscabas en el perfil, pero ahora el servicio tiene su propia ciudad.
    search_fields = ['title', 'description', 'city', 'provider__first_name']

    def get_queryset(self):
        """
        Para el público general:
        Devuelve SOLO los servicios activos y ordena por fecha (nuevos primero).
        """
        return Service.objects.filter(is_active=True).order_by('-created_at')

    def perform_create(self, serializer):
        """Asigna automáticamente el usuario logueado como proveedor"""
        serializer.save(provider=self.request.user)

    # -----------------------------------------------------------------
    # ENDPOINT EXTRA: MIS SERVICIOS (Vital para Web y Móvil)
    # URL: /api/services/mine/
    # -----------------------------------------------------------------
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def mine(self, request):
        """ 
        Devuelve TODOS los servicios del usuario actual, 
        incluso si están pausados (is_active=False).
        """
        my_services = Service.objects.filter(provider=request.user).order_by('-created_at')
        serializer = self.get_serializer(my_services, many=True)
        return Response(serializer.data)