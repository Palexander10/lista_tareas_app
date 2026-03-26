"""
Módulo: ui/app_tkinter.py
Capa: Interfaz de Usuario (View en MVC)
Responsabilidad: Construir y gestionar la ventana gráfica, widgets y eventos.
NO contiene lógica de negocio; delega todo al servicio.

Autor: Tarea Semana 15 - Programación OOP
"""

import tkinter as tk
from tkinter import ttk, messagebox
from servicios.tarea_servicio import TareaServicio


class AppTkinter:
    """
    Clase principal de la interfaz gráfica de la aplicación To-Do List.

    Principios OOP aplicados:
    - Inyección de dependencias: Recibe el servicio como parámetro,
      permitiendo cambiar la implementación sin tocar la UI.
    - Responsabilidad Única: Solo maneja la presentación y los eventos.
    - Encapsulamiento: Los widgets son atributos privados; solo los
      métodos públicos del servicio se invocan desde fuera.
    """

    # --- Constantes de diseño (evitamos "magic numbers" en el código) ---
    COLOR_FONDO = "#1E1E2E"          # Fondo oscuro principal
    COLOR_PANEL = "#2A2A3E"          # Panel secundario
    COLOR_ACENTO = "#7C3AED"         # Violeta acento principal
    COLOR_ACENTO_HOVER = "#6D28D9"   # Violeta oscuro para hover
    COLOR_TEXTO = "#E2E8F0"          # Texto claro principal
    COLOR_TEXTO_SUAVE = "#94A3B8"    # Texto gris para info secundaria
    COLOR_COMPLETADA = "#4ADE80"     # Verde para tareas completadas
    COLOR_PENDIENTE = "#F59E0B"      # Ámbar para tareas pendientes
    COLOR_PELIGRO = "#EF4444"        # Rojo para eliminar
    COLOR_ENTRADA = "#374151"        # Fondo del campo de entrada
    COLOR_BORDE = "#4B5563"          # Color de bordes

    FUENTE_TITULO = ("Segoe UI", 18, "bold")
    FUENTE_NORMAL = ("Segoe UI", 11)
    FUENTE_BOTON = ("Segoe UI", 10, "bold")
    FUENTE_PEQUENA = ("Segoe UI", 9)

    def __init__(self, servicio: TareaServicio):
        """
        Constructor de la interfaz gráfica.

        Args:
            servicio (TareaServicio): Instancia del servicio de lógica de negocio.
                                     Se inyecta desde main.py (inversión de dependencias).
        """
        # Guardamos referencia al servicio (no creamos uno aquí → desacoplamiento)
        self._servicio = servicio

        # Creamos la ventana raíz de Tkinter
        self._ventana = tk.Tk()
        self._configurar_ventana()

        # Construimos todos los widgets de la interfaz
        self._construir_ui()

        # Cargamos datos iniciales en la lista visual
        self._actualizar_lista()

    # =========================================================================
    # CONFIGURACIÓN INICIAL DE LA VENTANA
    # =========================================================================

    def _configurar_ventana(self):
        """Configura las propiedades básicas de la ventana principal."""
        self._ventana.title("✓ Lista de Tareas — Task Manager")
        self._ventana.geometry("700x580")
        self._ventana.minsize(560, 440)
        self._ventana.configure(bg=self.COLOR_FONDO)

        # Centrar la ventana en pantalla al arrancar
        self._ventana.update_idletasks()
        ancho = self._ventana.winfo_width()
        alto = self._ventana.winfo_height()
        x = (self._ventana.winfo_screenwidth() // 2) - (ancho // 2)
        y = (self._ventana.winfo_screenheight() // 2) - (alto // 2)
        self._ventana.geometry(f"+{x}+{y}")

        # Configuramos el estilo visual del widget Treeview (ttk)
        self._configurar_estilos_ttk()

    def _configurar_estilos_ttk(self):
        """Personaliza el estilo del componente Treeview con ttk.Style."""
        estilo = ttk.Style()
        estilo.theme_use("clam")  # Tema base más personalizable

        # Estilo del Treeview principal
        estilo.configure(
            "Custom.Treeview",
            background=self.COLOR_PANEL,
            foreground=self.COLOR_TEXTO,
            fieldbackground=self.COLOR_PANEL,
            borderwidth=0,
            font=self.FUENTE_NORMAL,
            rowheight=38,
        )

        # Estilo del encabezado de columnas
        estilo.configure(
            "Custom.Treeview.Heading",
            background=self.COLOR_ACENTO,
            foreground="white",
            font=self.FUENTE_BOTON,
            borderwidth=0,
            relief="flat",
        )

        # Efecto al seleccionar una fila
        estilo.map(
            "Custom.Treeview",
            background=[("selected", self.COLOR_ACENTO)],
            foreground=[("selected", "white")],
        )

        # Scrollbar personalizado
        estilo.configure(
            "Custom.Vertical.TScrollbar",
            background=self.COLOR_PANEL,
            troughcolor=self.COLOR_FONDO,
            bordercolor=self.COLOR_FONDO,
            arrowcolor=self.COLOR_TEXTO_SUAVE,
        )

    # =========================================================================
    # CONSTRUCCIÓN DE LA INTERFAZ
    # =========================================================================

    def _construir_ui(self):
        """Orquesta la construcción de todos los widgets de la interfaz."""
        self._construir_encabezado()
        self._construir_seccion_entrada()
        self._construir_lista_tareas()
        self._construir_barra_botones()
        self._construir_barra_estado()

    def _construir_encabezado(self):
        """Crea el encabezado visual con título y subtítulo."""
        marco_header = tk.Frame(self._ventana, bg=self.COLOR_ACENTO, pady=14)
        marco_header.pack(fill=tk.X)

        tk.Label(
            marco_header,
            text="✓  Lista de Tareas",
            font=self.FUENTE_TITULO,
            bg=self.COLOR_ACENTO,
            fg="white",
        ).pack()

        tk.Label(
            marco_header,
            text="Gestiona tus tareas diarias de forma eficiente",
            font=self.FUENTE_PEQUENA,
            bg=self.COLOR_ACENTO,
            fg="#DDD6FE",
        ).pack()

    def _construir_seccion_entrada(self):
        """Crea el campo de texto y botón para agregar nuevas tareas."""
        # Marco contenedor con padding
        marco_entrada = tk.Frame(self._ventana, bg=self.COLOR_FONDO, pady=14, padx=16)
        marco_entrada.pack(fill=tk.X)

        tk.Label(
            marco_entrada,
            text="Nueva tarea:",
            font=self.FUENTE_PEQUENA,
            bg=self.COLOR_FONDO,
            fg=self.COLOR_TEXTO_SUAVE,
        ).pack(anchor=tk.W, pady=(0, 4))

        # Sub-marco para alinear Entry y Botón en la misma fila
        fila_entrada = tk.Frame(marco_entrada, bg=self.COLOR_FONDO)
        fila_entrada.pack(fill=tk.X)

        # Campo de entrada de texto
        self._entrada_tarea = tk.Entry(
            fila_entrada,
            font=self.FUENTE_NORMAL,
            bg=self.COLOR_ENTRADA,
            fg=self.COLOR_TEXTO,
            insertbackground=self.COLOR_TEXTO,    # Color del cursor
            relief=tk.FLAT,
            bd=8,
        )
        self._entrada_tarea.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self._entrada_tarea.focus()  # El foco inicia en el campo de texto

        # Botón "Añadir Tarea"
        self._btn_agregar = tk.Button(
            fila_entrada,
            text="＋  Añadir Tarea",
            font=self.FUENTE_BOTON,
            bg=self.COLOR_ACENTO,
            fg="white",
            activebackground=self.COLOR_ACENTO_HOVER,
            activeforeground="white",
            relief=tk.FLAT,
            padx=16,
            pady=8,
            cursor="hand2",
            command=self._accion_agregar_tarea,  # Evento de botón con command=
        )
        self._btn_agregar.pack(side=tk.LEFT)

        # ----------------------------------------------------------------
        # EVENTO DE TECLADO: Presionar Enter en el campo de entrada
        # Usamos .bind() para vincular la tecla <Return> al mismo método
        # que el botón, logrando una experiencia de usuario fluida.
        # ----------------------------------------------------------------
        self._entrada_tarea.bind("<Return>", self._evento_enter_agregar)

        # Placeholder visual en el Entry
        self._configurar_placeholder()

    def _configurar_placeholder(self):
        """Agrega comportamiento de placeholder al campo de entrada."""
        placeholder = "Escribe aquí tu nueva tarea..."

        def on_focus_in(event):
            if self._entrada_tarea.get() == placeholder:
                self._entrada_tarea.delete(0, tk.END)
                self._entrada_tarea.config(fg=self.COLOR_TEXTO)

        def on_focus_out(event):
            if not self._entrada_tarea.get():
                self._entrada_tarea.insert(0, placeholder)
                self._entrada_tarea.config(fg=self.COLOR_TEXTO_SUAVE)

        # Insertamos el placeholder inicial
        self._entrada_tarea.insert(0, placeholder)
        self._entrada_tarea.config(fg=self.COLOR_TEXTO_SUAVE)

        # Usamos .bind() para manejar el foco del campo Entry
        self._entrada_tarea.bind("<FocusIn>", on_focus_in)
        self._entrada_tarea.bind("<FocusOut>", on_focus_out)

        # Guardamos el placeholder para verificarlo al agregar
        self._placeholder_texto = placeholder

    def _construir_lista_tareas(self):
        """Crea el componente Treeview para mostrar las tareas."""
        marco_lista = tk.Frame(self._ventana, bg=self.COLOR_FONDO, padx=16)
        marco_lista.pack(fill=tk.BOTH, expand=True)

        # Label de sección
        self._label_seccion = tk.Label(
            marco_lista,
            text="Todas las tareas",
            font=self.FUENTE_PEQUENA,
            bg=self.COLOR_FONDO,
            fg=self.COLOR_TEXTO_SUAVE,
        )
        self._label_seccion.pack(anchor=tk.W, pady=(0, 6))

        # Marco para el Treeview y su scrollbar
        marco_tv = tk.Frame(marco_lista, bg=self.COLOR_BORDE, padx=1, pady=1)
        marco_tv.pack(fill=tk.BOTH, expand=True)

        # Scrollbar vertical
        scrollbar = ttk.Scrollbar(
            marco_tv,
            orient=tk.VERTICAL,
            style="Custom.Vertical.TScrollbar"
        )

        # Componente Treeview: tabla visual de tareas
        self._treeview = ttk.Treeview(
            marco_tv,
            columns=("estado", "descripcion"),
            show="headings",
            style="Custom.Treeview",
            yscrollcommand=scrollbar.set,
            selectmode="browse",     # Solo una fila seleccionada a la vez
        )

        scrollbar.config(command=self._treeview.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self._treeview.pack(fill=tk.BOTH, expand=True)

        # Configuración de columnas del Treeview
        self._treeview.heading("estado", text="Estado")
        self._treeview.heading("descripcion", text="Descripción de la Tarea")
        self._treeview.column("estado", width=110, anchor=tk.CENTER, stretch=False)
        self._treeview.column("descripcion", width=400, anchor=tk.W)

        # Tags de color para diferenciar visualmente tareas completadas/pendientes
        # Feedback visual: tareas completadas se muestran en verde con texto tachado
        self._treeview.tag_configure(
            "completada",
            foreground=self.COLOR_COMPLETADA,
            font=("Segoe UI", 11),
        )
        self._treeview.tag_configure(
            "pendiente",
            foreground=self.COLOR_TEXTO,
            font=("Segoe UI", 11),
        )

        # ----------------------------------------------------------------
        # EVENTO DE RATÓN: Doble clic sobre un ítem del Treeview
        # Permite marcar/desmarcar una tarea sin usar el botón.
        # .bind() vincula el evento <Double-1> (doble clic izquierdo)
        # al método manejador correspondiente.
        # ----------------------------------------------------------------
        self._treeview.bind("<Double-1>", self._evento_doble_clic_completar)

        # También permitimos usar la tecla Delete para eliminar
        self._treeview.bind("<Delete>", self._evento_tecla_eliminar)

    def _construir_barra_botones(self):
        """Crea la barra de botones de acción (Completar y Eliminar)."""
        marco_botones = tk.Frame(self._ventana, bg=self.COLOR_FONDO, padx=16, pady=10)
        marco_botones.pack(fill=tk.X)

        # Botón "Marcar Completada"
        self._btn_completar = tk.Button(
            marco_botones,
            text="✓  Marcar Completada",
            font=self.FUENTE_BOTON,
            bg="#059669",       # Verde esmeralda
            fg="white",
            activebackground="#047857",
            activeforeground="white",
            relief=tk.FLAT,
            padx=14,
            pady=7,
            cursor="hand2",
            command=self._accion_completar_tarea,
        )
        self._btn_completar.pack(side=tk.LEFT, padx=(0, 10))

        # Botón "Eliminar"
        self._btn_eliminar = tk.Button(
            marco_botones,
            text="✕  Eliminar",
            font=self.FUENTE_BOTON,
            bg=self.COLOR_PELIGRO,
            fg="white",
            activebackground="#DC2626",
            activeforeground="white",
            relief=tk.FLAT,
            padx=14,
            pady=7,
            cursor="hand2",
            command=self._accion_eliminar_tarea,
        )
        self._btn_eliminar.pack(side=tk.LEFT)

        # Hint de atajos de teclado
        tk.Label(
            marco_botones,
            text="💡 Doble clic para completar  •  Supr para eliminar  •  Enter para añadir",
            font=("Segoe UI", 8),
            bg=self.COLOR_FONDO,
            fg=self.COLOR_TEXTO_SUAVE,
        ).pack(side=tk.RIGHT)

    def _construir_barra_estado(self):
        """Crea la barra inferior de estado con estadísticas."""
        self._barra_estado = tk.Label(
            self._ventana,
            text="",
            font=self.FUENTE_PEQUENA,
            bg=self.COLOR_ACENTO,
            fg="white",
            anchor=tk.W,
            padx=12,
            pady=5,
        )
        self._barra_estado.pack(fill=tk.X, side=tk.BOTTOM)

    # =========================================================================
    # MANEJADORES DE EVENTOS
    # Separamos los "event handlers" de las "acciones" para mayor claridad.
    # Los eventos reciben un argumento `event` de Tkinter; las acciones no.
    # =========================================================================

    def _evento_enter_agregar(self, event):
        """
        Manejador del evento <Return> en el campo de entrada.
        Se invoca automáticamente cuando el usuario presiona Enter.

        Args:
            event: Objeto de evento de Tkinter (no lo usamos directamente,
                   pero es requerido por la firma del callback de .bind()).
        """
        # Delegamos la lógica real a la acción correspondiente
        self._accion_agregar_tarea()

    def _evento_doble_clic_completar(self, event):
        """
        Manejador del evento <Double-1> (doble clic izquierdo) en el Treeview.
        Marca la tarea seleccionada como completada al hacer doble clic.

        Args:
            event: Objeto de evento de Tkinter con información del clic.
        """
        # Identificamos en qué fila hizo clic el usuario
        fila = self._treeview.identify_row(event.y)
        if fila:
            # Seleccionamos la fila clicada
            self._treeview.selection_set(fila)
            # Ejecutamos la acción de completar
            self._accion_completar_tarea()

    def _evento_tecla_eliminar(self, event):
        """
        Manejador del evento <Delete> (tecla Suprimir) en el Treeview.

        Args:
            event: Objeto de evento de Tkinter.
        """
        self._accion_eliminar_tarea()

    # =========================================================================
    # ACCIONES (lógica de interacción con el servicio)
    # =========================================================================

    def _accion_agregar_tarea(self):
        """Obtiene el texto del Entry y llama al servicio para agregar la tarea."""
        texto = self._entrada_tarea.get()

        # Ignoramos si está vacío o si contiene el placeholder
        if not texto or texto == self._placeholder_texto:
            self._entrada_tarea.focus()
            return

        try:
            # Delegamos la creación al servicio (no sabemos cómo lo implementa)
            self._servicio.agregar_tarea(texto)

            # Limpiamos el campo de entrada tras agregar exitosamente
            self._entrada_tarea.delete(0, tk.END)
            self._entrada_tarea.focus()

            # Refrescamos la lista visual
            self._actualizar_lista()

        except ValueError as error:
            # Mostramos error si el servicio rechaza la tarea (descripción vacía)
            messagebox.showwarning("Tarea inválida", str(error))

    def _accion_completar_tarea(self):
        """Marca la tarea seleccionada en el Treeview como completada."""
        seleccion = self._treeview.selection()

        if not seleccion:
            messagebox.showinfo("Selección requerida", "Selecciona una tarea para marcarla como completada.")
            return

        # El 'iid' de cada fila en el Treeview lo establecemos igual al ID de la tarea
        tarea_id = seleccion[0]
        tarea = self._servicio.completar_tarea(tarea_id)

        if tarea:
            self._actualizar_lista()
        else:
            messagebox.showerror("Error", "No se pudo encontrar la tarea seleccionada.")

    def _accion_eliminar_tarea(self):
        """Elimina permanentemente la tarea seleccionada tras confirmar."""
        seleccion = self._treeview.selection()

        if not seleccion:
            messagebox.showinfo("Selección requerida", "Selecciona una tarea para eliminarla.")
            return

        tarea_id = seleccion[0]

        # Pedimos confirmación antes de eliminar (buena práctica UX)
        confirmar = messagebox.askyesno(
            "Confirmar eliminación",
            "¿Estás seguro de que deseas eliminar esta tarea?\nEsta acción no se puede deshacer.",
        )

        if confirmar:
            eliminada = self._servicio.eliminar_tarea(tarea_id)
            if eliminada:
                self._actualizar_lista()

    # =========================================================================
    # ACTUALIZACIÓN DE LA VISTA
    # =========================================================================

    def _actualizar_lista(self):
        """
        Sincroniza el Treeview visual con el estado actual del servicio.
        Este método limpia la lista y la reconstruye desde cero cada vez.
        """
        # Limpiamos todos los ítems actuales del Treeview
        for item in self._treeview.get_children():
            self._treeview.delete(item)

        # Pedimos al servicio la lista actualizada de tareas
        tareas = self._servicio.listar_tareas()

        for tarea in tareas:
            if tarea.completada:
                # Feedback visual para completadas: icono + texto descriptivo
                texto_estado = "✓ Completada"
                texto_desc = f"~~{tarea.descripcion}~~"   # Visual de "tachado"
                tag = "completada"
            else:
                texto_estado = "○ Pendiente"
                texto_desc = tarea.descripcion
                tag = "pendiente"

            # Insertamos la fila. El 'iid' es el ID de la tarea para recuperarlo después
            self._treeview.insert(
                "",
                tk.END,
                iid=tarea.id,                          # ID único como identificador de fila
                values=(texto_estado, texto_desc),
                tags=(tag,),
            )

        # Actualizamos la barra de estado con estadísticas
        self._actualizar_estadisticas()

    def _actualizar_estadisticas(self):
        """Actualiza la barra inferior con las estadísticas del servicio."""
        stats = self._servicio.obtener_estadisticas()
        texto = (
            f"  Total: {stats['total']}  │  "
            f"✓ Completadas: {stats['completadas']}  │  "
            f"○ Pendientes: {stats['pendientes']}  │  "
            f"Progreso: {stats['progreso_porcentaje']}%"
        )
        self._barra_estado.config(text=texto)

        # Actualizamos también el label de sección
        total = stats["total"]
        self._label_seccion.config(
            text=f"Todas las tareas ({total} {'tarea' if total == 1 else 'tareas'})"
        )

    # =========================================================================
    # PUNTO DE ARRANQUE DE LA INTERFAZ
    # =========================================================================

    def iniciar(self):
        """
        Inicia el bucle principal de eventos de Tkinter.
        Este método bloquea hasta que el usuario cierra la ventana.
        Debe llamarse desde main.py.
        """
        self._ventana.mainloop()