from django.contrib import admin
from .models import Service

class ServiceAdmin(admin.ModelAdmin):
    # Columnas que se ven en la lista
    list_display = ('title', 'provider', 'service_type', 'price', 'is_active')
    
    # Filtros laterales (muy útil para ver solo 'Paseos' o solo 'Activos')
    list_filter = ('service_type', 'is_active', 'created_at')
    
    # Buscador
    search_fields = ('title', 'description', 'provider__email', 'provider__first_name')
    
    # Autocompletado para buscar al proveedor (requiere que UserAdmin tenga search_fields)
    autocomplete_fields = ['provider']

admin.site.register(Service, ServiceAdmin)