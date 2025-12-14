#!/usr/bin/env python
import os
import sys

def main():
    # Establecer el archivo de configuración de Django (settings.py)
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'agencia_viajes.settings')

    try:
        # Intentar importar y ejecutar el comando de Django
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Si hay un error en la importación, proporcionar un mensaje claro
        raise ImportError(
            "No se pudo importar Django. ¿Estás seguro de que está instalado y "
            "disponible en tu variable de entorno PYTHONPATH? ¿Olvidaste activar un entorno virtual?"
        ) from exc

    # Ejecutar los comandos de Django pasados por línea de comandos
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    # Llamar al método principal cuando el archivo es ejecutado directamente
    main()
