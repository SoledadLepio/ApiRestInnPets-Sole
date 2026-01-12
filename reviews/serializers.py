from rest_framework import serializers
from .models import Review

class ReviewSerializer(serializers.ModelSerializer):
    author_name = serializers.ReadOnlyField(source='author.first_name')
    service_title = serializers.ReadOnlyField(source='service.title')

    class Meta:
        model = Review
        fields = [
            'id',
            'booking',      
            'service',      
            'service_title',
            'author',       
            'author_name',
            'rating',
            'comment',
            'created_at'
        ]
        read_only_fields = ['id', 'author', 'service', 'created_at']