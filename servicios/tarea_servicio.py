"""
Módulo: servicios/tarea_servicio.py
Capa: Servicio / Lógica de Negocio
Responsabilidad: Gestionar las operaciones sobre las tareas
(agregar, completar, eliminar, listar). No sabe nada de la UI.

Autor: Tarea Semana 15 - Programación OOP
"""

from typing import List, Optional
from modelos.tarea import Tarea  # Importamos nuestro modelo de datos


class TareaServicio:
    """
    Servicio que gestiona la colección de tareas y sus operaciones.

    Principios OOP aplicados:
    - Responsabilidad Única (SRP): Solo gestiona la lógica de las tareas.
    - Abstracción: La UI llama métodos claros sin conocer la implementación.
    - Encapsulamiento: La lista interna _tareas no es modificable desde fuera
      directamente; se expone solo a través de métodos controlados.
    """

    def __init__(self):
        """Inicializa el servicio con una lista vacía de tareas."""
        # Lista privada que almacena todos los objetos Tarea en memoria
        self._tareas: List[Tarea] = []

    def agregar_tarea(self, descripcion: str) -> Tarea:
        """
        Crea y agrega una nueva tarea a la lista.

        Args:
            descripcion (str): Texto de la tarea a agregar.

        Returns:
            Tarea: El objeto Tarea recién creado.

        Raises:
            ValueError: Si la descripción está vacía o solo tiene espacios.
        """
        # Validación: no permitimos tareas sin descripción
        descripcion_limpia = descripcion.strip()
        if not descripcion_limpia:
            raise ValueError("La descripción de la tarea no puede estar vacía.")

        # Creamos el objeto Tarea usando nuestro modelo
        nueva_tarea = Tarea(descripcion_limpia)

        # Lo añadimos a la lista interna
        self._tareas.append(nueva_tarea)

        return nueva_tarea

    def completar_tarea(self, tarea_id: str) -> Optional[Tarea]:
        """
        Marca una tarea como completada buscándola por su ID.

        Args:
            tarea_id (str): ID único de la tarea a completar.

        Returns:
            Tarea: La tarea actualizada, o None si no se encontró.
        """
        tarea = self._buscar_por_id(tarea_id)
        if tarea:
            tarea.marcar_completada()
        return tarea

    def eliminar_tarea(self, tarea_id: str) -> bool:
        """
        Elimina permanentemente una tarea de la lista.

        Args:
            tarea_id (str): ID único de la tarea a eliminar.

        Returns:
            bool: True si se eliminó correctamente, False si no se encontró.
        """
        tarea = self._buscar_por_id(tarea_id)
        if tarea:
            self._tareas.remove(tarea)
            return True
        return False

    def listar_tareas(self) -> List[Tarea]:
        """
        Retorna una copia de la lista completa de tareas.

        Returns:
            List[Tarea]: Lista con todas las tareas (pendientes y completadas).

        Nota: Retornamos una copia para proteger la lista interna
              (inmutabilidad externa del estado).
        """
        return list(self._tareas)

    def listar_pendientes(self) -> List[Tarea]:
        """
        Retorna solo las tareas que aún no han sido completadas.

        Returns:
            List[Tarea]: Lista de tareas pendientes.
        """
        # Usamos comprensión de lista para filtrar eficientemente
        return [t for t in self._tareas if not t.completada]

    def listar_completadas(self) -> List[Tarea]:
        """
        Retorna solo las tareas que han sido marcadas como completadas.

        Returns:
            List[Tarea]: Lista de tareas completadas.
        """
        return [t for t in self._tareas if t.completada]

    def obtener_estadisticas(self) -> dict:
        """
        Calcula estadísticas sobre el estado actual de las tareas.

        Returns:
            dict: Diccionario con totales y porcentaje de progreso.
        """
        total = len(self._tareas)
        completadas = len(self.listar_completadas())
        pendientes = total - completadas
        progreso = (completadas / total * 100) if total > 0 else 0

        return {
            "total": total,
            "completadas": completadas,
            "pendientes": pendientes,
            "progreso_porcentaje": round(progreso, 1)
        }

    # --- Método privado auxiliar ---
    def _buscar_por_id(self, tarea_id: str) -> Optional[Tarea]:
        """
        Método interno para buscar una tarea por su ID.

        Args:
            tarea_id (str): El ID a buscar.

        Returns:
            Optional[Tarea]: La tarea encontrada o None.
        """
        # next() con valor por defecto None es pythónico y eficiente
        return next((t for t in self._tareas if t.id == tarea_id), None)