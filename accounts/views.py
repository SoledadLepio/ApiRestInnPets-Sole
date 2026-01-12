from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import get_user_model
from .models import PetParentProfile, ProviderProfile
from .serializers import UserSerializer

# Obtenemos el modelo de usuario activo de forma dinámica (Mejor práctica)
User = get_user_model()

# ---------------------------------------------------------------------
# UserViewSet (CRUD COMPLETO Y LÓGICA PRINCIPAL)
# ---------------------------------------------------------------------
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def get_permissions(self):
        """
        Permitir registro (POST) a cualquiera (AllowAny),
        pero ver/editar usuarios solo a logueados (IsAuthenticated).
        """
        if self.action == 'create':
            return [AllowAny()]
        return [IsAuthenticated()]

    def get_queryset(self):
        """
        Filtra para que un usuario normal solo pueda ver su propio perfil.
        Los administradores (is_staff) pueden ver todos.
        """
        user = self.request.user
        
        # Si es admin, ve todo
        if user.is_staff:
            return User.objects.all()
            
        # Validación de seguridad del código de tu compañero
        if user.is_authenticated:
            return User.objects.filter(id=user.id)
            
        # Si no está autenticado, no ve nada
        return User.objects.none()

    # ------------------------------------------------------------------
    # CAMBIO DE ROL (Switch Role)
    # Mantenemos esto como @action para conservar la URL: /api/users/switch_role/
    # ------------------------------------------------------------------
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated], url_path='switch_role')
    def switch_role(self, request):
        """
        Alterna el user_type del usuario actual.
        Si el perfil de destino no existe, lo crea automáticamente.
        """
        user = request.user
        
        # Determinar el nuevo rol basado en el actual
        # Usamos la lógica de tu compañero de usar User.Types si está disponible, 
        # o strings directos como fallback.
        if user.user_type == 'IP':
            new_role = 'PP'
            action_msg = "ahora eres Dueño (Pet Parent)"
        else:
            new_role = 'IP'
            action_msg = "ahora eres Proveedor (InnPets Provider)"

        # Lógica de creación de perfiles (Combinada)
        if new_role == 'IP' and not hasattr(user, 'provider_profile'):
            ProviderProfile.objects.create(
                user=user, 
                address_line="Sin dirección", # Mantenemos tus defaults para que no se vea vacío en el front
                city="Santiago", 
                phone_number=""
            )
        elif new_role == 'PP' and not hasattr(user, 'pet_parent_profile'):
            PetParentProfile.objects.create(user=user)

        # Guardar cambio
        user.user_type = new_role
        user.save()

        # Serializar usuario actualizado 
        # IMPORTANTE: Mantenemos esto de TU código porque el Frontend necesita
        # recibir el objeto "user" completo para actualizar el estado de Redux.
        serializer = self.get_serializer(user)
        
        return Response({
            "status": "success",
            "message": f"Rol actualizado, {action_msg}",
            "new_role": new_role,
            "user": serializer.data 
        }, status=status.HTTP_200_OK)


# ---------------------------------------------------------------------
# VISTA DE REGISTRO OPCIONAL (Del código de tu compañero)
# Úsala si quieres una URL específica como /api/auth/register/ 
# en lugar de /api/users/ (POST)
# ---------------------------------------------------------------------
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = UserSerializer