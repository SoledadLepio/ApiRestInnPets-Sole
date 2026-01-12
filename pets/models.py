from django.db import models

class Species(models.Model):
    name = models.CharField(max_length=45, unique=True) 
    def __str__(self): return self.name

class Breed(models.Model):
    name = models.CharField(max_length=45) 
    species = models.ForeignKey(Species, on_delete=models.CASCADE, related_name='breeds')
    def __str__(self): return f"{self.name} ({self.species.name})"

class SpecialCare(models.Model):
    # Tabla catálogo para 'needs_special_care'
    name = models.CharField(max_length=100) # Ej: "Insulina diaria", "Paseos cortos"
    def __str__(self): return self.name

class Pet(models.Model):
    # 1. DUEÑO: Relación directa (Un usuario es el responsable legal)
    owner = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='pets')
    
    # 2. DATOS BÁSICOS
    name = models.CharField(max_length=45)
    birth_date = models.DateField(null=True, blank=True) # null=True por si no saben el día exacto
    
    # 3. CLASIFICACIÓN
    # Nota: No necesitamos guardar 'Species' aquí, porque ya lo sabemos a través de 'breed.species'
    breed = models.ForeignKey(Breed, on_delete=models.SET_NULL, null=True)
    
    # 4. DETALLES MÉDICOS Y FÍSICOS
    medical_history = models.TextField(blank=True, help_text="Alergias, cirugías previas, etc.")
    
    # Relación ManyToMany: Una mascota puede tener múltiples cuidados especiales
    special_cares = models.ManyToManyField(SpecialCare, blank=True, related_name='pets')
    
    # JSONField para características flexibles (Color, Peso, Tamaño, Color de ojos)
    # Ej: {"color": "cafe", "weight_kg": 15, "size": "MEDIANO"}
    characteristics = models.JSONField(default=dict, blank=True) 

    # 5. MULTIMEDIA
    # Usamos JSONField para guardar una LISTA de URLs: ["http://foto1.jpg", "http://foto2.jpg"]
    photos_url = models.JSONField(default=list, blank=True)

    def __str__(self):
        return f"{self.name} ({self.owner.first_name})"
