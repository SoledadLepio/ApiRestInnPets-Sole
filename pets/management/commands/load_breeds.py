import requests
from django.core.management.base import BaseCommand
from pets.models import Species, Breed

class Command(BaseCommand):
    help = 'Carga razas de perros, gatos y otras especies comunes'

    def handle(self, *args, **kwargs):
        self.stdout.write("⏳ Iniciando carga de datos completa...")

        # ==========================================
        # 1. CARGA AUTOMÁTICA (APIs Externas)
        # ==========================================
        
        # --- PERROS ---
        self.stdout.write("🐶 Obteniendo Perros...")
        dog_species, _ = Species.objects.get_or_create(name="Perro")
        try:
            response = requests.get("https://api.thedogapi.com/v1/breeds")
            if response.status_code == 200:
                for item in response.json():
                    Breed.objects.get_or_create(species=dog_species, name=item['name'])
                self.stdout.write(self.style.SUCCESS("✅ Perros cargados."))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"❌ Error en API Perros: {e}"))

        # --- GATOS ---
        self.stdout.write("🐱 Obteniendo Gatos...")
        cat_species, _ = Species.objects.get_or_create(name="Gato")
        try:
            response = requests.get("https://api.thecatapi.com/v1/breeds")
            if response.status_code == 200:
                for item in response.json():
                    Breed.objects.get_or_create(species=cat_species, name=item['name'])
                self.stdout.write(self.style.SUCCESS("✅ Gatos cargados."))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"❌ Error en API Gatos: {e}"))

        # ==========================================
        # 2. CARGA MANUAL (Otras Especies)
        # ==========================================
        self.stdout.write("🐰 Cargando otras especies manuales...")

        # Diccionario: Especie -> Lista de Razas/Tipos
        other_pets = {
            #"Perro":["Chihuahua"],
            "Conejo": ["Cabeza de León", "Belier", "Angora", "Mini Lop", "Común"],
            "Roedor": ["Hámster Sirio", "Hámster Ruso", "Cobaya (Cuy)", "Chinchilla", "Ratón Doméstico", "Jerbo"],
            "Ave": ["Canario", "Periquito", "Loro", "Cacatúa", "Ninfa", "Agapornis"],
            "Reptil": ["Tortuga de Tierra", "Tortuga de Agua", "Iguana", "Gecko", "Camaleón"],
            "Pez": ["Betta", "Goldfish", "Guppy", "Tropical"],
            "Hurón": ["Sable", "Albino", "Panda", "Común"],
            "Otro": ["Mestizo / Sin Raza Definida", "Otro"]
        }

        count_others = 0
        for species_name, breeds_list in other_pets.items():
            # Crear la especie
            species_obj, created = Species.objects.get_or_create(name=species_name)
            
            # Crear sus razas
            for breed_name in breeds_list:
                Breed.objects.get_or_create(species=species_obj, name=breed_name)
                count_others += 1

        self.stdout.write(self.style.SUCCESS(f"✅ Se cargaron {count_others} tipos de otras mascotas."))
        self.stdout.write(self.style.SUCCESS("🎉 ¡Base de datos de mascotas lista!"))