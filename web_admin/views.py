from django.db.models import Sum
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.admin.views.decorators import staff_member_required

# IMPORTAR MODELOS (Asegúrate de tener todos estos)
from accounts.models import User
from bookings.models import Booking
from services.models import Service

# --- 1. VISTA DE LOGIN ---
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('admin_dashboard')
    else:
        form = AuthenticationForm()
    
    return render(request, 'web_admin/login.html', {'form': form})

# --- 2. VISTA DE LOGOUT ---
def logout_view(request):
    logout(request)
    return redirect('admin_login')

# --- 3. DASHBOARD PROTEGIDO (MODIFICADO) ---
@staff_member_required(login_url='admin_login') 
def dashboard_view(request):
    # --- A. Estadísticas (KPIs) ---
    total_users = User.objects.filter(user_type='PP').count()
    total_providers = User.objects.filter(user_type='IP').count()
    active_bookings = Booking.objects.exclude(status__in=['CANCELLED', 'REJECTED']).count()
    
    revenue_data = Booking.objects.filter(status='COMPLETED').aggregate(Sum('total_price'))
    total_revenue = revenue_data['total_price__sum'] or 0

    # --- B. LISTAS DE DATOS (TABLAS) ---
    
    # 1. Usuarios (Solo Dueños - PP)
    all_users_list = User.objects.filter(user_type='PP').order_by('-date_joined')

    # 2. Proveedores (Solo Cuidadores - IP)
    # Nota: Si te da error "ProviderProfile", quitamos el .select_related
    all_providers_list = User.objects.filter(user_type='IP').order_by('-date_joined')

    # 3. Servicios
    all_services_list = Service.objects.all().order_by('-created_at')

    # 4. Reservas
    all_bookings_list = Booking.objects.all().order_by('-created_at')

    # 5. ADMINISTRADORES (¡ESTO ES LO NUEVO!) 👇
    # Buscamos a todos los que tengan permiso de Staff (is_staff=True)
    admins_list = User.objects.filter(is_staff=True).order_by('-date_joined')

    context = {
        'total_users': total_users,
        'total_providers': total_providers,
        'active_bookings': active_bookings,
        'total_revenue': total_revenue,
        'all_users_list': all_users_list,
        'all_providers_list': all_providers_list, # <--- Enviamos proveedores
        'all_services_list': all_services_list,   # <--- Enviamos servicios
        'all_bookings_list': all_bookings_list,   # <--- Enviamos reservas
        'admins_list': admins_list,                 # <--- ¡Enviamos la lista de admins!
    }
    return render(request, 'web_admin/dashboard.html', context)


# --- 4. ACCIONES (BOTONES) ---
@staff_member_required(login_url='admin_login')
@require_POST
def toggle_user_status(request, user_id):
    user = get_object_or_404(User, id=user_id)
    
    if user == request.user or user.is_superuser:
        return redirect('/panel/#users')

    user.is_active = not user.is_active
    user.save()
    
    return redirect('/panel/#users')