from rest_framework import viewsets, permissions
from .models import ChatRoom
from .serializers import ChatRoomSerializer

class ChatRoomViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Vista de solo lectura. 
    Las salas de chat se crean automáticamente por el sistema (Signals) 
    cuando se confirma una reserva. El usuario no crea chats manualmente.
    """
    serializer_class = ChatRoomSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """
        Filtra las salas de chat según el tipo de usuario.
        """
        user = self.request.user
        
        # Si es Proveedor (IP), ve los chats donde él es el provider
        if user.user_type == 'IP': 
            return ChatRoom.objects.filter(provider=user).order_by('-created_at')
        
        # Si es Dueño (PP), ve los chats donde él es el owner
        else: 
            return ChatRoom.objects.filter(owner=user).order_by('-created_at')