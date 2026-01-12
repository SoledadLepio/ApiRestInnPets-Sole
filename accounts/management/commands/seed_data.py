from django.core.management.base import BaseCommand
from accounts.models import User, PetParentProfile, ProviderProfile
from pets.models import Pet, Species, Breed
from services.models import Service

class Command(BaseCommand):
    help = 'Carga datos de prueba (Usuarios, Mascotas, Servicios)'

    def handle(self, *args, **kwargs):
        self.stdout.write("🌱 Iniciando la siembra de datos (Seeding)...")

        # 1. CREAR DUEÑO DE MASCOTA (Maria)
        email_pp = "maria@dueño.com"
        if not User.objects.filter(email=email_pp).exists():
            user_pp = User.objects.create_user(
                email=email_pp,
                password="123",
                first_name="Maria",
                last_name="Dueña",
                user_type=User.Types.PETS_PARENT
            )
            PetParentProfile.objects.create(
                user=user_pp,
                personal_bio="Amo a los animales",
                address="Calle Falsa 123",
                phone_number="555-0001"
            )
            self.stdout.write(self.style.SUCCESS(f"✅ Usuario Dueño creado: {email_pp} / 123"))
        else:
            user_pp = User.objects.get(email=email_pp)
            self.stdout.write(f"ℹ️ Usuario {email_pp} ya existía.")

        # 2. CREAR MASCOTA PARA MARIA
        # Buscamos especie Perro y una raza cualquiera para asignarle
        try:
            dog_species = Species.objects.get(name="Perro")
            golden_breed = Breed.objects.filter(species=dog_species).first() # Tomamos la primera que aparezca
            
            if not Pet.objects.filter(owner=user_pp, name="Firulais").exists():
                Pet.objects.create(
                    owner=user_pp,
                    name="Firulais",
                    breed=golden_breed,
                    birth_date="2020-01-01",
                    characteristics={"color": "Dorado", "size": "Grande"},
                    medical_history="Vacunas al día",
                    photos_url=["https://placedog.net/500", "https://placedog.net/501"] # Fotos falsas de prueba
                )
                self.stdout.write(self.style.SUCCESS("✅ Mascota 'Firulais' creada."))
        except Species.DoesNotExist:
             self.stdout.write(self.style.WARNING("⚠️ No se creó la mascota porque no corriste 'load_breeds' primero."))


        # 3. CREAR PROVEEDOR (Juan)
        email_ip = "juan@cuidador.com"
        if not User.objects.filter(email=email_ip).exists():
            user_ip = User.objects.create_user(
                email=email_ip,
                password="123",
                first_name="Juan",
                last_name="Cuidador",
                user_type=User.Types.PROVIDER
            )
            ProviderProfile.objects.create(
                user=user_ip,
                professional_bio="Cuidador certificado con 5 años de experiencia",
                address_line="Av. Siempre Viva 742",
                city="Santiago",
                phone_number="555-0002",
                is_certified=True,
                certification_level="VERDE"
            )
            self.stdout.write(self.style.SUCCESS(f"✅ Usuario Proveedor creado: {email_ip} / 123"))
        else:
            user_ip = User.objects.get(email=email_ip)
            self.stdout.write(f"ℹ️ Usuario {email_ip} ya existía.")

        # 4. CREAR SERVICIO PARA JUAN
        if not Service.objects.filter(provider=user_ip, title="Paseo de Perros Premium").exists():
            Service.objects.create(
                provider=user_ip,
                title="Paseo de Perros Premium",
                description="Paseo de 1 hora por parques, incluye agua y premios.",
                base_price=15000.00,
                price_unit="Por Paseo",
                is_active=True
            )
            self.stdout.write(self.style.SUCCESS("✅ Servicio 'Paseo Premium' creado."))

        self.stdout.write(self.style.SUCCESS("🎉 ¡Datos de prueba cargados exitosamente!"))