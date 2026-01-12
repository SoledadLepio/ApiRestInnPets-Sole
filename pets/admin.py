from django.contrib import admin
from .models import Species, Breed, Pet

admin.site.register(Species)


class BreedAdmin(admin.ModelAdmin):
    search_fields = ['name', 'species__name'] 
    list_display = ('name', 'species') 

admin.site.register(Breed, BreedAdmin)


admin.site.register(Pet)