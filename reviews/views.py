from rest_framework import viewsets, permissions, serializers
from .models import Review
from .serializers import ReviewSerializer

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all().order_by('-created_at')
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        """
        Validamos y rellenamos datos automáticos al crear la reseña.
        """
        booking = serializer.validated_data['booking']
        user = self.request.user

        # 1. Seguridad: ¿La reserva es tuya?
        if booking.owner != user:
            raise serializers.ValidationError("❌ No puedes dejar una reseña en una reserva que no es tuya.")

        # 2. Seguridad: ¿La reserva está terminada?
        if booking.status not in ['COMPLETED', 'CONFIRMED']:
             raise serializers.ValidationError("⏳ Solo puedes reseñar reservas confirmadas o completadas.")

        # 3. Guardado Automático
        # Sacamos el servicio del booking y el autor del request
        serializer.save(author=user, service=booking.service)