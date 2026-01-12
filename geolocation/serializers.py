from rest_framework import serializers
from .models import UserLocation

class UserLocationSerializer(serializers.ModelSerializer):
    # Muestra el nombre del usuario dueño de esta ubicación (útil para el mapa)
    user_name = serializers.CharField(source='user.first_name', read_only=True)

    class Meta:
        model = UserLocation
        fields = ['id', 'user', 'user_name', 'latitude', 'longitude', 'address_text', 'updated_at']
        read_only_fields = ['user', 'updated_at'] 
        # 'user' se toma del request.user en la View