from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager

# ---------------------------------------------------------------------
# 1. CUSTOM USER MANAGER (La pieza que faltaba)
# ---------------------------------------------------------------------
class CustomUserManager(BaseUserManager):
    """
    Gestor personalizado para crear usuarios con Email en lugar de Username.
    """
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('El Email es obligatorio')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        """
        Crea y guarda un SuperUser con el email y password dados.
        """
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('user_type', 'ADMIN')

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser debe tener is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser debe tener is_superuser=True.')

        return self.create_user(email, password, **extra_fields)

# ---------------------------------------------------------------------
# 2. MODELO DE USUARIO (Credenciales)
# ---------------------------------------------------------------------
class User(AbstractUser):
    class Types(models.TextChoices):
        PETS_PARENT = "PP", "Pets Parent"
        PROVIDER = "IP", "InnPets Provider"
        ADMIN = "ADMIN", "Admin"

    username = None # Desactivamos el campo username
    email = models.EmailField('Email Address', unique=True)
    
    # Datos personales base
    identification_number = models.CharField(max_length=45, unique=True, null=True, blank=True)
    photo_identification_url = models.URLField(blank=True, null=True)
    
    user_type = models.CharField(max_length=10, choices=Types.choices, default=Types.PETS_PARENT)

    # Configuraciones requeridas por Django
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name'] # Email ya es requerido por USERNAME_FIELD

    # Asignamos el Manager personalizado
    objects = CustomUserManager()

    def __str__(self):
        return f"{self.email} ({self.get_user_type_display()})"

# ---------------------------------------------------------------------
# 3. PERFILES EXTRA
# ---------------------------------------------------------------------
class PetParentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='pet_parent_profile')
    photo_identification_url = models.URLField(blank=True, null=True)
    personal_bio = models.TextField(blank=True, help_text="Bio personal del dueño")
    address = models.CharField(max_length=255, blank=True)
    phone_number = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"Perfil Dueño: {self.user.first_name}"

class ProviderProfile(models.Model):
    class CertLevels(models.TextChoices):
        NONE = "NONE", "Sin Certificar"
        VERDE = "VERDE", "Nivel Verde"
        AMARILLO = "AMARILLO", "Nivel Amarillo"
        ROJO = "ROJO", "Nivel Rojo"

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='provider_profile')
    professional_bio = models.TextField(blank=True, help_text="Bio detallada de servicios")
    address_line = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    is_certified = models.BooleanField(default=False)
    certification_level = models.CharField(max_length=20, choices=CertLevels.choices, default=CertLevels.NONE)
    photos_url = models.JSONField(default=list, blank=True)

    def __str__(self):
        return f"Perfil Proveedor: {self.user.first_name}"