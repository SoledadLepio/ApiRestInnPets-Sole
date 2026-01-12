from django.db import models
from django.conf import settings
from services.models import Service

class Booking(models.Model):
    # Estados de la reserva (Máquina de estados simple)
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pendiente de Aprobación'
        CONFIRMED = 'CONFIRMED', 'Confirmada'
        IN_PROGRESS = 'IN_PROGRESS', 'En Curso'
        COMPLETED = 'COMPLETED', 'Finalizada'
        CANCELLED = 'CANCELLED', 'Cancelada'
        REJECTED = 'REJECTED', 'Rechazada'

    # 1. ¿Quién contrata? (El Dueño)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookings_made',
        limit_choices_to={'user_type': 'PP'} # Solo Dueños (Pets Parents) pueden reservar
    )

    # 2. ¿Qué contrata? (El Servicio)
    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    # 3. Detalles de fecha y hora
    start_date = models.DateTimeField(verbose_name="Fecha de Inicio")
    end_date = models.DateTimeField(verbose_name="Fecha de Fin")
    
    # 4. Estado y Totales
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name="Estado"
    )
    
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio Total Acordado")
    notes = models.TextField(blank=True, verbose_name="Notas del Dueño (Alergias, cuidados, etc)")

    # Fechas de auditoría
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Reserva #{self.id} - {self.service.title} ({self.status})"

    class Meta:
        verbose_name = "Reserva"
        verbose_name_plural = "Reservas"
        ordering = ['-created_at'] # Las más nuevas primero