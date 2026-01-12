from django.db import models
from django.conf import settings
from bookings.models import Booking

class Review(models.Model):
    # 1. ENUMERACIÓN (Vital para tu lógica de múltiples reseñas)
    class ReviewType(models.TextChoices):
        CLIENT_TO_SERVICE = 'C2S', 'Cliente califica Servicio'
        PROVIDER_TO_CLIENT = 'P2C', 'Proveedor califica Dueño'
        PROVIDER_TO_PET = 'P2P', 'Proveedor califica Mascota'

    # 2. RELACIÓN CON RESERVA (Híbrido)
    # Usamos ForeignKey (tuyo) para permitir múltiples reseñas por reserva (C2S, P2C, etc).
    # Usamos limit_choices_to (compañero) para asegurar que solo se reseñen reservas terminadas.
    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name='reviews',
        limit_choices_to={'status__in': ['COMPLETED', 'CONFIRMED']} 
    )

    # 3. AUTOR (Híbrido)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews_written' # Nombre más claro del código de tu compañero
    )
    
    review_type = models.CharField(max_length=3, choices=ReviewType.choices, default=ReviewType.CLIENT_TO_SERVICE)

    # 4. OBJETIVOS DE LA RESEÑA (Tuyo - Estructura flexible)
    # Califica al Servicio (Es lo que usaba tu compañero como 'service')
    reviewed_service = models.ForeignKey(
        'services.Service', 
        on_delete=models.CASCADE, 
        related_name='reviews', # Mantenemos 'reviews' para compatibilidad con frontend
        null=True, blank=True
    )
    # Califica al Usuario (Dueño)
    reviewed_user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='reviews_received', 
        null=True, blank=True
    )
    # Califica a la Mascota
    reviewed_pet = models.ForeignKey(
        'pets.Pet', 
        on_delete=models.CASCADE, 
        related_name='reviews', 
        null=True, blank=True
    )

    # 5. DATOS Y COSMÉTICA (Del compañero)
    rating = models.PositiveSmallIntegerField(
        choices=[(i, str(i)) for i in range(1, 6)],
        verbose_name="Calificación (1-5)"
    )
    comment = models.TextField(verbose_name="Comentario")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Tuyo: Seguridad de datos (que no repitan la misma reseña)
        unique_together = ('booking', 'author', 'review_type')
        ordering = ['-created_at']
        
        # Del compañero: Nombres bonitos en el Admin Panel
        verbose_name = "Reseña"
        verbose_name_plural = "Reseñas"

    def __str__(self):
        # Lógica híbrida para mostrar info relevante según el tipo
        target = "Desconocido"
        if self.reviewed_service:
            target = f"Servicio {self.reviewed_service.title}"
        elif self.reviewed_user:
            target = f"Dueño {self.reviewed_user.first_name}"
        elif self.reviewed_pet:
            target = f"Mascota {self.reviewed_pet.name}"

        return f"⭐ {self.rating} - {target} (por {self.author.first_name})"