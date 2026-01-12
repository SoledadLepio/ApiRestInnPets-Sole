from django.contrib import admin
from .models import Review

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    # 1. QUÉ MOSTRAR EN LA LISTA
    # Agregamos 'get_target' para saber qué se evaluó (Servicio, Dueño o Mascota)
    list_display = ('id', 'review_type', 'get_target', 'author', 'rating_stars', 'created_at')
    
    # 2. FILTROS LATERALES (Combinamos ambos)
    list_filter = ('review_type', 'rating', 'created_at')
    
    # 3. BUSCADOR INTELIGENTE
    # Buscamos en el autor, el comentario y en los posibles objetivos (Servicio, Dueño, Mascota)
    search_fields = (
        'author__email', 
        'author__first_name',
        'comment',
        'reviewed_service__title', # Busca por título del servicio
        'reviewed_user__email',    # Busca por email del dueño evaluado
        'reviewed_pet__name'       # Busca por nombre de mascota
    )
    
    # 4. AUTOCOMPLETADO
    # Nota: Para que esto funcione, los Admin de User y Booking deben tener 'search_fields' definidos.
    # Si te da error, comenta esta línea.
    autocomplete_fields = ['author', 'booking']
    
    # 5. ESTRELLAS VISUALES (Del código de tu compañero)
    def rating_stars(self, obj):
        return "⭐" * obj.rating
    rating_stars.short_description = "Calificación"
    
    # 6. COLUMNA PERSONALIZADA "OBJETIVO"
    # Como ahora una reseña puede ser para un Servicio, Usuario o Mascota,
    # esta función calcula qué mostrar en la columna.
    def get_target(self, obj):
        if obj.review_type == 'C2S' and obj.reviewed_service:
            return f"Servicio: {obj.reviewed_service.title}"
        elif obj.review_type == 'P2C' and obj.reviewed_user:
            return f"Dueño: {obj.reviewed_user.first_name}"
        elif obj.review_type == 'P2P' and obj.reviewed_pet:
            return f"Mascota: {obj.reviewed_pet.name}"
        return "---"
    get_target.short_description = "Evaluado"