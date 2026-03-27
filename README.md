# ✓ Lista de Tareas — Task Manager
Nombre: Pablo Alexander Ramón Mosquera

Aplicación de escritorio desarrollada con **Python + Tkinter** para la gestión de tareas diarias.
Tarea Semana 15 — Programación Orientada a Objetos.

## 📁 Arquitectura del Proyecto

```
lista_tareas_app/
│
├── main.py                  # Orquestador y punto de arranque
├── modelos/
│   └── tarea.py             # Clase Tarea (id, descripcion, completada)
├── servicios/
│   └── tarea_servicio.py    # Lógica de negocio (Agregar, Completar, Eliminar, Listar)
└── ui/
    └── app_tkinter.py       # Interfaz, diseño y manejo de Eventos
```

## 🚀 Cómo ejecutar

### Requisitos
- Python 3.9+
- Tkinter (incluido con Python en Windows; en Linux: `sudo apt install python3-tk`)

### Ejecución directa
```bash
cd lista_tareas_app
python main.py
```

## ✨ Funcionalidades

| Función | Descripción |
|---|---|
| **Añadir tarea** | Escribir en el campo y presionar el botón o **Enter** |
| **Marcar completada** | Seleccionar tarea → botón "Marcar Completada" o **doble clic** |
| **Eliminar tarea** | Seleccionar tarea → botón "Eliminar" o tecla **Supr** |
| **Feedback visual** | Tareas completadas aparecen en verde con el prefijo `~~` |
| **Estadísticas** | Barra inferior muestra total, completadas, pendientes y % de progreso |

## 🎯 Principios OOP Aplicados

- **SRP** (Responsabilidad Única): Cada clase tiene una sola razón para cambiar
- **Encapsulamiento**: Atributos privados con propiedades controladas
- **Inyección de Dependencias**: La UI recibe el servicio, no lo crea
- **Abstracción**: La UI no conoce la implementación del servicio

## 📦 Generar Ejecutable con PyInstaller

```bash
# Instalar PyInstaller
pip install pyinstaller

# Generar ejecutable sin consola
pyinstaller --noconsole --onefile --name TkMiApp main.py
```

El ejecutable se genera en la carpeta `dist/`. Las carpetas `build/` y `dist/` están excluidas del repositorio via `.gitignore`.

