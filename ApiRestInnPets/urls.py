from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# 1. Importamos el Router de DRF
from rest_framework.routers import DefaultRouter

# 2. Importamos las Views
# NOTA: Importamos RegisterView para la App Móvil
from accounts.views import UserViewSet, RegisterView 
from pets.views import PetViewSet, SpeciesViewSet, BreedViewSet
from bookings.views import BookingViewSet
from services.views import ServiceViewSet
from chat.views import ChatRoomViewSet 
from notifications.views import NotificationViewSet
from geolocation.views import UserLocationViewSet
from reviews.views import ReviewViewSet
from payments.views import PaymentViewSet
from certifications.views import CertificationViewSet

# 3. Importamos las vistas de JWT
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# ---------------------------------------------------------
# CONFIGURACIÓN DEL ROUTER (API REST)
# ---------------------------------------------------------
router = DefaultRouter()

# Usuarios y Perfiles
# Esto crea automáticamente: /api/users/ y /api/users/switch_role/
router.register(r'users', UserViewSet, basename='user')

# Mascotas
router.register(r'pets', PetViewSet, basename='pet')
router.register(r'species', SpeciesViewSet, basename='species')
router.register(r'breeds', BreedViewSet, basename='breed')

# Servicios y Reservas
router.register(r'services', ServiceViewSet, basename='service')
router.register(r'bookings', BookingViewSet, basename='booking')

# Chat
router.register(r'chats', ChatRoomViewSet, basename='chat-room')

# Funcionalidades Extra
router.register(r'notifications', NotificationViewSet, basename='notification')
router.register(r'locations', UserLocationViewSet, basename='location')
router.register(r'reviews', ReviewViewSet, basename='review')
router.register(r'payments', PaymentViewSet, basename='payment')
router.register(r'certifications', CertificationViewSet, basename='certification')

# ---------------------------------------------------------
# URL PATTERNS
# ---------------------------------------------------------
urlpatterns = [
    # 1. FRONTEND ADMINISTRADOR
    path('admin/', admin.site.urls),
    path('panel/', include('web_admin.urls')),

    # 2. AUTENTICACIÓN (Compatibilidad Web y Móvil)
    # Login para obtener Token
    path('api/auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # Refrescar Token vencido
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # Registro específico (Preferido por App Móvil)
    path('api/auth/register/', RegisterView.as_view(), name='auth_register'),

    # 3. API PRINCIPAL (Router)
    # Incluye todas las rutas automáticas (users, pets, switch_role, etc.)
    path('api/', include(router.urls)),

    # 4. Login visual de DRF (Opcional, útil para pruebas en navegador)
    path('api-auth/', include('rest_framework.urls')),
]

# 5. CONFIGURACIÓN PARA ARCHIVOS MEDIA (Fotos, etc.)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)