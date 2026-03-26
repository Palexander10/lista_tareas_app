"""
Módulo: main.py
Capa: Orquestador / Punto de Arranque
Responsabilidad: Instanciar las dependencias e iniciar la aplicación.

Siguiendo el principio de Inversión de Dependencias (DIP):
- main.py crea el servicio y lo INYECTA en la UI.
- La UI no sabe cómo se crea el servicio; solo lo usa a través de su interfaz.

Autor: Tarea Semana 15 - Programación OOP
"""

import sys
import os

# Ajuste de sys.path para ejecución como ejecutable con PyInstaller.
# Cuando PyInstaller empaqueta la app con --onefile, los módulos se
# extraen a una carpeta temporal. Este bloque asegura que las importaciones
# relativas (modelos/, servicios/, ui/) funcionen correctamente.
if getattr(sys, "frozen", False):
    # Estamos dentro del ejecutable generado por PyInstaller
    base_dir = sys._MEIPASS
else:
    # Ejecución normal desde el IDE o terminal
    base_dir = os.path.dirname(os.path.abspath(__file__))

sys.path.insert(0, base_dir)

# Importamos las capas de la arquitectura
from servicios.tarea_servicio import TareaServicio
from ui.app_tkinter import AppTkinter


def main():
    """
    Función principal de arranque de la aplicación.

    Flujo:
    1. Instancia el servicio de lógica de negocio.
    2. Inyecta el servicio en la UI (Inversión de Dependencias).
    3. Inicia el bucle principal de Tkinter.
    """
    # 1. Creamos el servicio (capa de lógica de negocio)
    servicio = TareaServicio()

    # 2. Creamos la interfaz y le inyectamos el servicio
    app = AppTkinter(servicio=servicio)

    # 3. Iniciamos la aplicación (mainloop de Tkinter)
    app.iniciar()


# Punto de entrada estándar de Python
# Garantiza que main() solo se ejecute cuando se llama directamente
# y no cuando el módulo es importado por otro archivo.
if __name__ == "__main__":
    main()