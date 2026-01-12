import os
import pydoc
import sys

# 1. Configuración: Lista de tus aplicaciones
# Estas son las carpetas que contienen tu código
apps = [
    'accounts',
    'pets',
    'services',
    'bookings',
    'reviews',
    'chat',
    'notifications',
    'geolocation',
    'payments',
    'certifications',
    # También documentamos la configuración principal
    'ApiRestInnPets', 
]

# 2. Archivos específicos dentro de cada app que queremos documentar
# No documentamos 'tests.py' o 'migrations' porque no son relevantes para la lógica final
modules = [
    'models',
    'views',
    'serializers',
    'admin',
    'urls',
    'signals', # Importante para el chat
    'apps'
]

def generate_documentation():
    print("🚀 Iniciando generación de documentación completa del Backend...")
    
    # Crea la carpeta de salida si no existe
    output_dir = 'documentacion_tecnica'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Nos movemos a la carpeta para que pydoc guarde los archivos ahí
    original_path = os.getcwd()
    os.chdir(output_dir)
    
    # Agregamos el directorio padre al path para que pydoc encuentre los módulos
    sys.path.append(original_path)
    
    count = 0
    
    for app in apps:
        print(f"\n📂 Procesando App: {app.upper()}")
        
        # Intentamos documentar cada módulo posible
        for module in modules:
            # Construimos el nombre, ej: accounts.models
            target = f"{app}.{module}"
            
            try:
                # El comando mágico: pydoc -w (write) escribe el HTML
                # Usamos pydoc.writedoc para hacerlo desde código
                pydoc.writedoc(target)
                print(f"  ✅ {target}.html generado.")
                count += 1
            except ImportError:
                # Si una app no tiene 'signals.py' o 'urls.py', simplemente lo saltamos
                print(f"  ⚠️ {target} no existe o no se pudo importar (saltando).")
            except Exception as e:
                print(f"  ❌ Error en {target}: {e}")

    # Volvemos al directorio original
    os.chdir(original_path)
    print(f"\n✨ ¡Listo! Se generaron {count} archivos de documentación en la carpeta '{output_dir}'.")

if __name__ == "__main__":
    # Necesario para que Django cargue la configuración antes de documentar
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ApiRestInnPets.settings')
    import django
    django.setup()
    
    generate_documentation()