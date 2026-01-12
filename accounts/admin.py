from django import forms
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserChangeForm
from .models import User, PetParentProfile, ProviderProfile
from pets.models import Pet

# -------------------------------------------------------------------
# 1. FORMULARIO DE CREACIÓN "SIMPLIFICADO"
# -------------------------------------------------------------------
class CustomUserCreationForm(forms.ModelForm):
    """
    Formulario para crear usuario SIN pedir password en pantalla.
    Asigna una contraseña temporal automáticamente.
    """
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'user_type')

    def save(self, commit=True):
        # 1. Obtenemos el usuario del formulario
        user = super().save(commit=False)
        # 2. Le asignamos una contraseña por defecto
        user.set_password("123") 
        if commit:
            user.save()
        return user

class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = User
        fields = '__all__'

# -------------------------------------------------------------------
# 2. INLINES
# -------------------------------------------------------------------
class PetParentProfileInline(admin.StackedInline):
    model = PetParentProfile
    can_delete = False
    verbose_name_plural = 'Perfil de Dueño (Pet Parent)'
    fk_name = 'user'
    extra = 0

class ProviderProfileInline(admin.StackedInline):
    model = ProviderProfile
    can_delete = False
    verbose_name_plural = 'Perfil de Proveedor (InnPets)'
    fk_name = 'user'
    extra = 0

class PetInline(admin.TabularInline):
    model = Pet
    extra = 0
    fields = ('name', 'breed', 'birth_date')
    show_change_link = True
    
    # --- LA LÍNEA MÁGICA ---
    # Esto transforma el dropdown gigante en una barra de búsqueda rápida
    autocomplete_fields = ['breed']
# -------------------------------------------------------------------
# 3. ADMIN CONFIG
# -------------------------------------------------------------------
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = User
    
    list_display = ('email', 'first_name', 'last_name', 'user_type', 'is_staff')
    list_filter = ('user_type', 'is_staff')
    ordering = ('email',)
    search_fields = ('email', 'first_name', 'last_name')

    # Lógica condicional para mostrar perfiles
    def get_inlines(self, request, obj=None):
        if not obj:
            return []
        
        inlines_list = []
        if obj.user_type == User.Types.PETS_PARENT:
            inlines_list.append(PetParentProfileInline)
            inlines_list.append(PetInline)
        elif obj.user_type == User.Types.PROVIDER:
            inlines_list.append(ProviderProfileInline)
            
        return inlines_list

    # VISTA DE EDICIÓN (Cuando ya existe)
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Información Personal', {'fields': ('first_name', 'last_name', 'identification_number', 'user_type', 'photo_identification_url')}),
        ('Permisos', {'fields': ('is_active', 'is_staff', 'is_superuser')}),
        ('Fechas', {'fields': ('last_login', 'date_joined')}),
    )

    # --- CORRECCIÓN FINAL ---
    # Definimos explícitamente los campos que SÍ existen en el modelo.
    # No ponemos 'None', usamos una Tupla válida.
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'first_name', 'last_name', 'user_type'),
        }),
    )

admin.site.register(User, CustomUserAdmin)