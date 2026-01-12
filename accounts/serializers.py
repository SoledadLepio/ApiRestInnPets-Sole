from rest_framework import serializers
from .models import User, PetParentProfile, ProviderProfile

# ---------------------------------------------------------------------
# 1. SERIALIZERS DE PERFILES (Auxiliares)
# ---------------------------------------------------------------------
class PetParentProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = PetParentProfile
        fields = ['photo_identification_url', 'personal_bio', 'address', 'phone_number']

class ProviderProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProviderProfile
        fields = ['professional_bio', 'address_line', 'city', 'phone_number', 'is_certified', 'certification_level', 'photos_url']

# ---------------------------------------------------------------------
# 2. SERIALIZER DE USUARIO (Principal)
# ---------------------------------------------------------------------
class UserSerializer(serializers.ModelSerializer):
    # MEJORA: Quitamos read_only=True y ponemos required=False.
    # Esto permite que al hacer un PUT/PATCH enviemos datos del perfil para actualizarlos.
    pet_parent_profile = PetParentProfileSerializer(required=False)
    provider_profile = ProviderProfileSerializer(required=False)
    
    password = serializers.CharField(write_only=True)

    # MANTENEMOS TU LÓGICA: Estos campos ayudan mucho al frontend
    has_pet_parent_profile = serializers.SerializerMethodField()
    has_provider_profile = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id', 
            'email', 
            'first_name', 
            'last_name', 
            'user_type', 
            'password', 
            'pet_parent_profile', 
            'provider_profile',
            'has_pet_parent_profile',
            'has_provider_profile'
        ]

    def create(self, validated_data):
        """
        Creación estándar de usuario con encriptación de contraseña
        y generación automática de perfil vacío según el tipo.
        """
        # Extraemos perfiles si vienen (aunque en registro usualmente no vienen)
        validated_data.pop('pet_parent_profile', None)
        validated_data.pop('provider_profile', None)

        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password) 
        user.save()

        # Lógica de creación automática de perfil
        if user.user_type == 'PP': 
            PetParentProfile.objects.create(user=user)
        elif user.user_type == 'IP':
            ProviderProfile.objects.create(user=user)
        
        return user

    # MEJORA DEL COMPAÑERO: Método Update para editar perfiles anidados
    def update(self, instance, validated_data):
        """
        Permite actualizar datos del usuario Y de sus perfiles anidados
        en una sola petición.
        """
        # 1. Extraer datos de los perfiles anidados
        pet_parent_data = validated_data.pop('pet_parent_profile', None)
        provider_data = validated_data.pop('provider_profile', None)

        # 2. Actualizar campos base del Usuario
        instance.first_name = validated_data.get('first_name', instance.first_name)
        instance.last_name = validated_data.get('last_name', instance.last_name)
        instance.email = validated_data.get('email', instance.email)
        
        # Si envían password, lo actualizamos encriptado
        password = validated_data.get('password')
        if password:
            instance.set_password(password)

        instance.save()

        # 3. Actualizar Perfil de Proveedor (si corresponde y enviaron datos)
        if provider_data and hasattr(instance, 'provider_profile'):
            provider = instance.provider_profile
            for attr, value in provider_data.items():
                setattr(provider, attr, value)
            provider.save()

        # 4. Actualizar Perfil de Dueño (si corresponde y enviaron datos)
        if pet_parent_data and hasattr(instance, 'pet_parent_profile'):
            pp = instance.pet_parent_profile
            for attr, value in pet_parent_data.items():
                setattr(pp, attr, value)
            pp.save()

        return instance

    # Helpers para el Frontend
    def get_has_pet_parent_profile(self, obj):
        return hasattr(obj, 'pet_parent_profile') and obj.pet_parent_profile is not None

    def get_has_provider_profile(self, obj):
        return hasattr(obj, 'provider_profile') and obj.provider_profile is not None

# ---------------------------------------------------------------------
# 3. SERIALIZER "RESUMEN"
# ---------------------------------------------------------------------
class UserSummarySerializer(serializers.ModelSerializer):
    """
    Serializer ligero para mostrar autores de mensajes o proveedores.
    Solo muestra nombre y foto, sin datos sensibles.
    """
    photo = serializers.CharField(source='pet_parent_profile.photo_identification_url', read_only=True)
    
    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'email', 'photo']