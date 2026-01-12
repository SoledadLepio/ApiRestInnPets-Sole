from rest_framework import serializers
from .models import ChatRoom

class ChatRoomSerializer(serializers.ModelSerializer):
    # --- Datos del Dueño (Owner) ---
    owner_name = serializers.ReadOnlyField(source='owner.first_name')
    owner_email = serializers.ReadOnlyField(source='owner.email')
    owner_photo = serializers.ReadOnlyField(source='owner.pet_parent_profile.photo_identification_url')

    # --- Datos del Proveedor (Provider) ---
    provider_name = serializers.ReadOnlyField(source='provider.first_name')
    provider_email = serializers.ReadOnlyField(source='provider.email')
    provider_photo = serializers.ReadOnlyField(source='provider.provider_profile.photos_url')

    # --- Datos de la Reserva ---
    service_title = serializers.ReadOnlyField(source='booking.service.title')

    class Meta:
        model = ChatRoom
        fields = [
            'id', 
            'booking', 
            'service_title',
            'owner', 
            'owner_name', 
            'owner_email',
            'owner_photo',
            'provider', 
            'provider_name', 
            'provider_email',
            'provider_photo',
            'created_at'
        ]