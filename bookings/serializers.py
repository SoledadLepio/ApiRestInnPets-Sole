from rest_framework import serializers
from .models import Booking

class BookingSerializer(serializers.ModelSerializer):
    # Datos informativos (Solo lectura)
    service_title = serializers.ReadOnlyField(source='service.title')
    owner_email = serializers.ReadOnlyField(source='owner.email')
    owner_name = serializers.ReadOnlyField(source='owner.first_name')
    provider_name = serializers.ReadOnlyField(source='service.provider.first_name')
    provider_email = serializers.ReadOnlyField(source='service.provider.email')

    class Meta:
        model = Booking
        fields = [
            'id',
            'service',
            'service_title',
            'provider_name', 
            'provider_email',
            'owner',
            'owner_name',
            'owner_email',
            'start_date',
            'end_date',
            'status',
            'total_price',
            'notes',
            'created_at'
        ]



        read_only_fields = ['id', 'created_at', 'owner', 'total_price']