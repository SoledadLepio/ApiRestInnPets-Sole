from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from django.utils import timezone
from .models import Booking
from .serializers import BookingSerializer

class BookingViewSet(viewsets.ModelViewSet):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    # --- 1. GET (Listar) ---
    def get_queryset(self):
        """
        Personalizamos qué reservas ve cada usuario.
        """
        user = self.request.user
        
        # 'IP' es el código para InnPets Provider que definimos en accounts
        if user.user_type == 'IP': 
            # El proveedor ve las reservas que apuntan a SUS servicios
            # Usamos doble guion bajo (service__provider) para acceder a la relación
            return Booking.objects.filter(service__provider=user).order_by('-created_at')
        else: 
            # El dueño (PP) ve sus propias reservas (campo 'owner')
            return Booking.objects.filter(owner=user).order_by('-created_at')

    # --- 2. POST (Crear) ---
    def perform_create(self, serializer):
        """
        Se ejecuta al guardar una nueva reserva.
        Calculamos precio y asignamos al dueño.
        """
        service = serializer.validated_data['service']
        start_date = serializer.validated_data['start_date']
        end_date = serializer.validated_data['end_date']
        
        # Cálculo de días
        duration = (end_date - start_date).days
        if duration < 1: duration = 1 # Mínimo cobrar 1 día/unidad
        
        # CORRECCIÓN: Usamos 'price' (no base_price)
        calculated_total = service.price * duration
        
        # CORRECCIÓN: Usamos 'owner' (no pet_parent)
        serializer.save(
            owner=self.request.user,
            total_price=calculated_total,
            status=Booking.Status.PENDING
        )

    # --- 3. PATCH (Actualizar Estados) ---
    def partial_update(self, request, *args, **kwargs):
        """
        Controlamos quién puede aceptar/rechazar/cancelar.
        """
        booking = self.get_object()
        data = request.data
        
        if 'status' in data:
            new_status = data['status']
            
            # CORRECCIÓN: Accedemos al proveedor a través del servicio
            provider_user = booking.service.provider
            owner_user = booking.owner

            # Lógica para PROVEEDOR
            if request.user == provider_user:
                # El proveedor puede Confirmar, Cancelar o Rechazar
                allowed_statuses = [
                    Booking.Status.CONFIRMED, 
                    Booking.Status.CANCELLED, 
                    Booking.Status.REJECTED
                ]
                if new_status not in allowed_statuses:
                     return Response({"error": "Como proveedor no puedes poner este estado"}, status=403)
            
            # Lógica para DUEÑO
            elif request.user == owner_user:
                # El dueño solo puede cancelar
                if new_status != Booking.Status.CANCELLED:
                    return Response({"error": "El dueño solo puede Cancelar la reserva"}, status=403)
            
            else:
                return Response({"error": "No tienes permiso para modificar esta reserva"}, status=403)
        
        return super().partial_update(request, *args, **kwargs)

    # --- 4. DELETE (Cancelar) ---
    def destroy(self, request, *args, **kwargs):
        """
        Soft Delete: Cancelamos en lugar de borrar.
        """
        booking = self.get_object()
        
        # Usamos los Status del modelo para ser consistentes
        if booking.status in [Booking.Status.COMPLETED, Booking.Status.CONFIRMED]:
            return Response({"error": "No puedes borrar una reserva confirmada o completada"}, status=400)
            
        booking.status = Booking.Status.CANCELLED
        booking.save()
        
        return Response({"status": "Reserva cancelada correctamente"}, status=status.HTTP_200_OK)