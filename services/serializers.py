from rest_framework import serializers
from .models import Service

class ServiceSerializer(serializers.ModelSerializer):
    # Datos informativos del proveedor (Solo lectura)
    provider_name = serializers.ReadOnlyField(source='provider.first_name')
    provider_email = serializers.ReadOnlyField(source='provider.email')

    class Meta:
        model = Service
        fields = [
            'id',
            'provider',
            'provider_name',  
            'provider_email', 
            'title',
            'service_type',  
            'description',
            'price',          
            'price_unit',
            'photos_url',
            'is_active',
            'created_at',
            # === AGREGADOS DE TU MODELO (Vital para la Web) ===
            'city',
            'address',
            'latitude',
            'longitude'
        ]
        
        # Campos que el frontend NO debe tocar (Seguridad)
        read_only_fields = [
            'id', 
            'created_at', 
            'provider', 
            'provider_name', 
            'provider_email',
            'daily_update_count', # Campo interno de seguridad del backend
            'last_update_reset'
        ]

        # === COMPATIBILIDAD MÓVIL (Del código de tu compañero) ===
        # Hacemos opcionales los campos que la App Móvil quizás no envíe todavía.
        # Esto evita errores "400 Bad Request" si tu compañero manda un JSON incompleto.
        extra_kwargs = {
            'price_unit': {'required': False},
            'photos_url': {'required': False, 'allow_null': True},
            'city': {'required': False},      # Móvil podría no enviar ciudad
            'address': {'required': False},   # Móvil podría no enviar dirección
            'latitude': {'required': False, 'allow_null': True},
            'longitude': {'required': False, 'allow_null': True},
        }

    # CORRECCIÓN: El nombre debe coincidir con el campo del modelo ('price')
    # Tu versión 'validate_base_price' no se ejecutaba nunca.
    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("El precio no puede ser negativo.")
        return value