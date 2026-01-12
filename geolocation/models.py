from django.db import models

class UserLocation(models.Model):
    """
    Ubicación actual o registrada del usuario.
    Útil para mostrar proveedores cercanos en el mapa.
    """
    # Relación 1 a 1: Una ubicación por usuario activo
    user = models.OneToOneField('accounts.User', on_delete=models.CASCADE, related_name='location')
    
    # Coordenadas (Ej: -33.448890)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    
    # Dirección legible (opcional, para autocompletar)
    address_text = models.CharField(max_length=255, blank=True)
    
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Loc de {self.user.email}"