from django.db import models
from django.conf import settings
from bookings.models import Booking

class ChatRoom(models.Model):
    booking = models.OneToOneField(
        Booking, 
        on_delete=models.CASCADE, 
        related_name='chat_room'
    )
    
    # Los participantes (redundante pero útil para consultas rápidas)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='chats_as_owner')
    provider = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='chats_as_provider')
    
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Chat: {self.owner.first_name} <-> {self.provider.first_name}"