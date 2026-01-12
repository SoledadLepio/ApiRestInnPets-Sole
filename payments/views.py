from rest_framework import viewsets, permissions
from .models import Payment
from .serializers import PaymentSerializer

class PaymentViewSet(viewsets.ModelViewSet):
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        # Si es proveedor, ve pagos de sus reservas recibidas
        if user.user_type == 'IP':
            return Payment.objects.filter(booking__provider=user)
        # Si es dueño, ve sus pagos realizados
        return Payment.objects.filter(booking__pet_parent=user)