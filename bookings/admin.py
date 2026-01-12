from django.contrib import admin
from .models import Booking

class BookingAdmin(admin.ModelAdmin):
    # Columnas visibles
    list_display = ('id', 'service', 'owner', 'start_date', 'status', 'total_price', 'created_at')
    
    # Filtros laterales (Muy útiles para ver "Reservas de Hoy" o "Canceladas")
    list_filter = ('status', 'start_date', 'created_at')
    
    # Buscador
    search_fields = ('owner__email', 'owner__first_name', 'service__title')
    
    # Autocompletado (para no buscar en listas gigantes)
    autocomplete_fields = ['owner', 'service']
    
    # Permitir cambiar el estado directamente desde la lista (rápido)
    list_editable = ('status',)

admin.site.register(Booking, BookingAdmin)