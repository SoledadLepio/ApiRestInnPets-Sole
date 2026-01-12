from django.db.models.signals import post_save
from django.dispatch import receiver
from bookings.models import Booking
from .models import ChatRoom

@receiver(post_save, sender=Booking)
def create_chat_room(sender, instance, created, **kwargs):
    """
    Cada vez que se crea o actualiza una reserva, verificamos si necesita chat.
    """
    # Si la reserva NO es rechazada ni cancelada, debe tener chat
    if instance.status not in [Booking.Status.CANCELLED, Booking.Status.REJECTED]:
        # get_or_create evita duplicados: Si ya existe, no hace nada.
        ChatRoom.objects.get_or_create(
            booking=instance,
            defaults={
                'owner': instance.owner,
                'provider': instance.service.provider
            }
        )