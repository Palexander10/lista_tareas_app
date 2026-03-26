"""
Módulo: modelos/tarea.py
Capa: Modelo (M en MVC)
Responsabilidad: Define la estructura de datos de una Tarea.
No contiene lógica de negocio ni código de interfaz gráfica.

Autor: Tarea Semana 15 - Programación OOP
"""

import uuid  # Para generar identificadores únicos automáticamente


class Tarea:
    """
    Representa una única tarea en la lista de tareas.

    Principios OOP aplicados:
    - Encapsulamiento: Los atributos se inicializan en __init__ y
      se accede a ellos mediante propiedades cuando es necesario.
    - Responsabilidad Única (SRP): Esta clase SOLO modela los datos
      de una tarea, nada más.
    """

    def __init__(self, descripcion: str):
        """
        Inicializa una nueva tarea.

        Args:
            descripcion (str): Texto descriptivo de la tarea a realizar.
        """
        # Generamos un ID único para cada tarea usando UUID4 (aleatorio)
        # Esto evita colisiones si el usuario añade/elimina tareas rápidamente
        self._id: str = str(uuid.uuid4())

        # La descripción es el texto visible que el usuario escribió
        self._descripcion: str = descripcion.strip()

        # Estado inicial: toda tarea nueva está pendiente (no completada)
        self._completada: bool = False

    # --- Propiedades (Getters) ---
    # Usamos @property para exponer atributos privados de forma controlada

    @property
    def id(self) -> str:
        """Retorna el identificador único de la tarea."""
        return self._id

    @property
    def descripcion(self) -> str:
        """Retorna la descripción de la tarea."""
        return self._descripcion

    @property
    def completada(self) -> bool:
        """Retorna True si la tarea está marcada como completada."""
        return self._completada

    # --- Setter controlado ---
    @completada.setter
    def completada(self, valor: bool):
        """
        Permite cambiar el estado de completada con validación de tipo.

        Args:
            valor (bool): Nuevo estado de la tarea.

        Raises:
            TypeError: Si el valor no es booleano.
        """
        if not isinstance(valor, bool):
            raise TypeError("El estado 'completada' debe ser un valor booleano.")
        self._completada = valor

    def marcar_completada(self):
        """Marca la tarea como completada (método de conveniencia)."""
        self._completada = True

    def marcar_pendiente(self):
        """Revierte la tarea al estado pendiente."""
        self._completada = False

    def alternar_estado(self):
        """Cambia el estado de la tarea: completada ↔ pendiente."""
        self._completada = not self._completada

    def __repr__(self) -> str:
        """Representación técnica del objeto, útil para depuración."""
        estado = "✓" if self._completada else "○"
        return f"Tarea(id={self._id[:8]}..., estado='{estado}', desc='{self._descripcion}')"

    def __str__(self) -> str:
        """Representación legible para el usuario."""
        prefijo = "[HECHO] " if self._completada else "[PENDIENTE] "
        return f"{prefijo}{self._descripcion}"