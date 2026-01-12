from django.db import models

class Payment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pendiente'
        HELD_ESCROW = 'HELD_ESCROW', 'En Garantía (Escrow)'
        RELEASED = 'RELEASED', 'Liberado'
        REFUNDED = 'REFUNDED', 'Reembolsado'

    booking = models.OneToOneField('bookings.Booking', on_delete=models.CASCADE, related_name='payment')
    
    # Dinero siempre en Decimal
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    platform_commission = models.DecimalField(max_digits=10, decimal_places=2)
    
    payment_processor_id = models.CharField(max_length=100, blank=True) # ID de Stripe
    status = models.CharField(max_length=45, choices=Status.choices, default=Status.PENDING)
    
    created_at = models.DateTimeField(auto_now_add=True)