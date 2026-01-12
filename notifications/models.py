from django.db import models

class Notification(models.Model):
    class Type(models.TextChoices):
        BOOKING = 'BOOKING', 'Reserva'
        PAYMENT = 'PAYMENT', 'Pago'
        SYSTEM = 'SYSTEM', 'Sistema'
        CHAT = 'CHAT', 'Nuevo Mensaje'

    recipient = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='notifications')
    
    notification_type = models.CharField(max_length=20, choices=Type.choices, default=Type.SYSTEM)
    title = models.CharField(max_length=100)
    message = models.TextField()
    
    # ¿A qué objeto se refiere? (Ej: ID de la Reserva 45)
    # Lo dejamos simple con un IntegerField. Si la notificación es de reserva, aquí va el ID de la reserva.
    related_object_id = models.IntegerField(null=True, blank=True)
    
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at'] # Las más nuevas primero

    def __str__(self):
        return f"{self.notification_type}: {self.title} para {self.recipient.email}"