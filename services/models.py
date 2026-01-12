from django.db import models
from django.conf import settings
from django.utils import timezone

class Service(models.Model):
    class ServiceTypes(models.TextChoices):
        WALK = 'WALK', 'Paseo'
        BOARDING = 'BOARDING', 'Alojamiento (Noche)'
        DAYCARE = 'DAYCARE', 'Guardería (Día)'
        GROOMING = 'GROOMING', 'Peluquería / Estética'
        VETERINARY = 'VETERINARY', 'Atención Veterinaria'
        TRAINING = 'TRAINING', 'Adiestramiento'
        OTHER = 'OTHER', 'Otro'

    provider = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='services',
        limit_choices_to={'user_type': 'IP'} 
    )

    title = models.CharField(max_length=100, verbose_name="Título del Anuncio")

    service_type = models.CharField(
        max_length=20,
        choices=ServiceTypes.choices,
        default=ServiceTypes.WALK,
        verbose_name="Tipo de Servicio"
    )
    
    description = models.TextField(verbose_name="Descripción detallada")
    
    # Precios
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio Base")
    price_unit = models.CharField(max_length=20, default="Por Servicio", verbose_name="Unidad de Cobro")

    # Fotos y Certificaciones
    photos_url = models.JSONField(default=list, blank=True, verbose_name="URLs de Fotos")
    
    # Estado
    is_active = models.BooleanField(default=True, verbose_name="¿Activo?")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # === CAMPOS DE GEOLOCALIZACIÓN (Vitales para Web y Móvil) ===
    # Mantenemos esto de TU código. Si la App Móvil no envía ciudad, 
    # se pondrá "Santiago" por defecto, así que no rompe nada.
    city = models.CharField(max_length=100, verbose_name="Ciudad/Comuna", default="Santiago")
    address = models.CharField(max_length=255, verbose_name="Dirección Referencial", blank=True)

    # Coordenadas (Útiles para el mapa del teléfono de tu compañero)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    # === SEGURIDAD (Backend) ===
    # Estos campos son internos, la App Móvil no necesita saber de ellos, pero protegen la base de datos.
    daily_update_count = models.IntegerField(default=0, verbose_name="Ediciones hoy")
    last_update_reset = models.DateField(default=timezone.now, verbose_name="Fecha conteo")

    def __str__(self):
        return f"{self.title} - {self.provider.first_name}"

    class Meta:
        verbose_name = "Servicio"
        verbose_name_plural = "Servicios Ofrecidos"