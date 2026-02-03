
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import requests
from datetime import datetime
from typing import Optional, List, Dict


class BlocNotasApp:
  """
  Aplicación de escritorio para gestionar notas usando Tkinter.
  Se conecta a la API REST de Django para operaciones CRUD.
  """
  
  def __init__(self):
    self.root = tk.Tk()
    self.root.title("📝 Bloc de Notas - Django + Tkinter")
    self.root.geometry("900x700")
    self.root.resizable(True, True)
    
    # Configuración de la API
    self.API_URL = "http://localhost:8000/api/notas/"
    self.HEADERS = {"Content-Type": "application/json"}
    
    # Variables de estado
    self.nota_seleccionada_id: Optional[int] = None
    self.modo_edicion = False
    
    # Configurar estilos
    self.configurar_estilos()
    
    # Crear interfaz
    self.crear_interfaz()
    
    # Cargar notas al iniciar
    self.cargar_notas()
    
    # Configurar cierre de ventana
    self.root.protocol("WM_DELETE_WINDOW", self.cerrar_aplicacion)

  def configurar_estilos(self):
    """Configurar estilos personalizados para la aplicación."""
    style = ttk.Style()
    style.theme_use('clam')
    
    # Estilos para botones
    style.configure('Primary.TButton', font=('Arial', 10, 'bold'))
    style.configure('Success.TButton', font=('Arial', 10))
    style.configure('Danger.TButton', font=('Arial', 10))

  def crear_interfaz(self):
    """Crear todos los elementos de la interfaz gráfica."""
    
    # Frame principal
    main_frame = ttk.Frame(self.root, padding="10")
    main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    
    # Configurar grid
    self.root.columnconfigure(0, weight=1)
    self.root.rowconfigure(0, weight=1)
    main_frame.columnconfigure(0, weight=1)
    main_frame.rowconfigure(1, weight=1)
    
    # ===== SECCIÓN SUPERIOR: Botones de acción =====
    self.crear_seccion_botones(main_frame)
    
    # ===== SECCIÓN MEDIA: Lista de notas =====
    self.crear_seccion_lista(main_frame)
    
    # ===== SECCIÓN INFERIOR: Formulario de edición =====
    self.crear_seccion_formulario(main_frame)
    
    # ===== BARRA DE ESTADO =====
    self.crear_barra_estado()

  def crear_seccion_botones(self, parent):
    """Crear la sección de botones de acción."""
    btn_frame = ttk.Frame(parent)
    btn_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
    
    # Botones principales
    self.btn_nueva = ttk.Button(
      btn_frame,
      text="➕ Nueva Nota",
      command=self.nueva_nota,
      style='Primary.TButton'
    )
    self.btn_nueva.pack(side=tk.LEFT, padx=5)
    
    self.btn_editar = ttk.Button(
      btn_frame,
      text="✏️ Editar",
      command=self.editar_nota,
      state=tk.DISABLED
    )
    self.btn_editar.pack(side=tk.LEFT, padx=5)
    
    self.btn_guardar = ttk.Button(
      btn_frame,
      text="💾 Guardar",
      command=self.guardar_nota,
      style='Success.TButton',
      state=tk.DISABLED
    )
    self.btn_guardar.pack(side=tk.LEFT, padx=5)
    
    self.btn_cancelar = ttk.Button(
      btn_frame,
      text="❌ Cancelar",
      command=self.cancelar_edicion,
      state=tk.DISABLED
    )
    self.btn_cancelar.pack(side=tk.LEFT, padx=5)
    
    self.btn_eliminar = ttk.Button(
      btn_frame,
      text="🗑️ Eliminar",
      command=self.eliminar_nota,
      style='Danger.TButton',
      state=tk.DISABLED
    )
    self.btn_eliminar.pack(side=tk.LEFT, padx=5)
    
    self.btn_actualizar = ttk.Button(
      btn_frame,
      text="🔄 Actualizar Lista",
      command=self.cargar_notas
    )
    self.btn_actualizar.pack(side=tk.RIGHT, padx=5)

  def crear_seccion_lista(self, parent):
    """Crear la sección de lista de notas."""
    list_frame = ttk.LabelFrame(parent, text="📋 Mis Notas", padding="10")
    list_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
    list_frame.columnconfigure(0, weight=1)
    list_frame.rowconfigure(0, weight=1)
    
    # Crear Treeview para mostrar notas
    columns = ('ID', 'Título', 'Fecha Actualización')
    self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=8)
    
    # Configurar columnas
    self.tree.heading('ID', text='ID')
    self.tree.heading('Título', text='Título')
    self.tree.heading('Fecha Actualización', text='Última Actualización')
    
    self.tree.column('ID', width=50, anchor=tk.CENTER)
    self.tree.column('Título', width=400, anchor=tk.W)
    self.tree.column('Fecha Actualización', width=200, anchor=tk.CENTER)
    
    # Scrollbar
    scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
    self.tree.configure(yscrollcommand=scrollbar.set)
    
    # Grid
    self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
    
    # Bind evento de selección
    self.tree.bind('<<TreeviewSelect>>', self.seleccionar_nota)

  def crear_seccion_formulario(self, parent):
    """Crear la sección del formulario de edición."""
    form_frame = ttk.LabelFrame(parent, text="✏️ Editor de Nota", padding="10")
    form_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    form_frame.columnconfigure(1, weight=1)
    form_frame.rowconfigure(2, weight=1)
    
    # Campo Título
    ttk.Label(form_frame, text="Título:", font=('Arial', 10, 'bold')).grid(
      row=0, column=0, sticky=tk.W, pady=5
    )
    self.entry_titulo = ttk.Entry(form_frame, font=('Arial', 11), state=tk.DISABLED)
    self.entry_titulo.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
    
    # Campo Contenido
    ttk.Label(form_frame, text="Contenido:", font=('Arial', 10, 'bold')).grid(
      row=1, column=0, sticky=(tk.W, tk.N), pady=5
    )
    
    self.text_contenido = scrolledtext.ScrolledText(
      form_frame,
      font=('Arial', 11),
      wrap=tk.WORD,
      height=12,
      state=tk.DISABLED
    )
    self.text_contenido.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5, padx=(10, 0))

  def crear_barra_estado(self):
    """Crear barra de estado en la parte inferior."""
    self.status_bar = ttk.Label(
      self.root,
      text="✅ Listo",
      relief=tk.SUNKEN,
      anchor=tk.W,
      padding=(5, 2)
    )
    self.status_bar.grid(row=1, column=0, sticky=(tk.W, tk.E))

  def actualizar_estado(self, mensaje: str):
    """Actualizar el mensaje de la barra de estado."""
    self.status_bar.config(text=mensaje)
    self.root.update_idletasks()

  def cargar_notas(self):
    """Cargar todas las notas desde la API."""
    try:
      self.actualizar_estado("🔄 Cargando notas...")
      response = requests.get(self.API_URL, timeout=5)
      response.raise_for_status()
      
      notas = response.json()
      
      # Limpiar lista actual
      for item in self.tree.get_children():
        self.tree.delete(item)
      
      # Agregar notas a la lista
      for nota in notas:
        fecha = self.formatear_fecha(nota['fecha_actualizacion'])
        self.tree.insert('', tk.END, values=(
          nota['id'],
          nota['titulo'],
          fecha
        ))
      
      self.actualizar_estado(f"✅ {len(notas)} nota(s) cargada(s)")
      
    except requests.exceptions.ConnectionError:
      messagebox.showerror(
        "Error de Conexión",
        "No se pudo conectar al servidor.\n\n"
        "Asegúrate de que el backend Django esté ejecutándose en:\n"
        "http://localhost:8000"
      )
      self.actualizar_estado("❌ Error: No se pudo conectar al servidor")
      
    except requests.exceptions.Timeout:
      messagebox.showerror(
        "Error de Timeout",
        "La conexión al servidor tardó demasiado."
      )
      self.actualizar_estado("❌ Error: Timeout de conexión")
      
    except Exception as e:
      messagebox.showerror("Error", f"Error al cargar notas:\n{str(e)}")
      self.actualizar_estado("❌ Error al cargar notas")

  def seleccionar_nota(self, event):
    """Manejar la selección de una nota en la lista."""
    selection = self.tree.selection()
    if not selection:
      return
    
    item = self.tree.item(selection[0])
    nota_id = item['values'][0]
    
    try:
      self.actualizar_estado(f"🔄 Cargando nota #{nota_id}...")
      response = requests.get(f"{self.API_URL}{nota_id}/", timeout=5)
      response.raise_for_status()
      
      nota = response.json()
      
      # Guardar ID de nota seleccionada
      self.nota_seleccionada_id = nota_id
      
      # Mostrar datos en el formulario (solo lectura)
      self.entry_titulo.config(state=tk.NORMAL)
      self.text_contenido.config(state=tk.NORMAL)
      
      self.entry_titulo.delete(0, tk.END)
      self.entry_titulo.insert(0, nota['titulo'])
      self.entry_titulo.config(state=tk.DISABLED)
      
      self.text_contenido.delete('1.0', tk.END)
      self.text_contenido.insert('1.0', nota['contenido'])
      self.text_contenido.config(state=tk.DISABLED)
      
      # Habilitar botones editar y eliminar
      self.btn_editar.config(state=tk.NORMAL)
      self.btn_eliminar.config(state=tk.NORMAL)
      
      self.actualizar_estado(f"✅ Nota #{nota_id} cargada")
      
    except Exception as e:
      messagebox.showerror("Error", f"Error al cargar nota:\n{str(e)}")
      self.actualizar_estado("❌ Error al cargar nota")

  def editar_nota(self):
    """Preparar el formulario para editar la nota seleccionada."""
    if not self.nota_seleccionada_id:
      return
    
    self.modo_edicion = True
    
    # Habilitar campos para edición
    self.entry_titulo.config(state=tk.NORMAL)
    self.text_contenido.config(state=tk.NORMAL)
    self.entry_titulo.focus()
    
    # Actualizar botones
    self.btn_guardar.config(state=tk.NORMAL)
    self.btn_cancelar.config(state=tk.NORMAL)
    self.btn_nueva.config(state=tk.DISABLED)
    self.btn_editar.config(state=tk.DISABLED)
    self.btn_eliminar.config(state=tk.DISABLED)
    self.btn_actualizar.config(state=tk.DISABLED)
    
    self.actualizar_estado(f"✏️ Editando nota #{self.nota_seleccionada_id}...")

  def nueva_nota(self):
    """Preparar el formulario para crear una nueva nota."""
    self.modo_edicion = True
    self.nota_seleccionada_id = None
    
    # Limpiar y habilitar campos
    self.entry_titulo.config(state=tk.NORMAL)
    self.entry_titulo.delete(0, tk.END)
    self.entry_titulo.focus()
    
    self.text_contenido.config(state=tk.NORMAL)
    self.text_contenido.delete('1.0', tk.END)
    
    # Actualizar botones
    self.btn_guardar.config(state=tk.NORMAL)
    self.btn_cancelar.config(state=tk.NORMAL)
    self.btn_nueva.config(state=tk.DISABLED)
    self.btn_editar.config(state=tk.DISABLED)
    self.btn_eliminar.config(state=tk.DISABLED)
    self.btn_actualizar.config(state=tk.DISABLED)
    
    self.actualizar_estado("✏️ Creando nueva nota...")

  def guardar_nota(self):
    """Guardar la nota (crear o actualizar)."""
    titulo = self.entry_titulo.get().strip()
    contenido = self.text_contenido.get('1.0', tk.END).strip()
    
    # Validar campos
    if not titulo:
      messagebox.showwarning("Validación", "El título no puede estar vacío.")
      self.entry_titulo.focus()
      return
    
    if not contenido:
      messagebox.showwarning("Validación", "El contenido no puede estar vacío.")
      self.text_contenido.focus()
      return
    
    data = {
      'titulo': titulo,
      'contenido': contenido
    }
    
    try:
      if self.nota_seleccionada_id:
        # Actualizar nota existente
        self.actualizar_estado(f"💾 Actualizando nota #{self.nota_seleccionada_id}...")
        response = requests.put(
          f"{self.API_URL}{self.nota_seleccionada_id}/",
          json=data,
          headers=self.HEADERS,
          timeout=5
        )
        mensaje = "Nota actualizada exitosamente"
      else:
        # Crear nueva nota
        self.actualizar_estado("💾 Guardando nueva nota...")
        response = requests.post(
          self.API_URL,
          json=data,
          headers=self.HEADERS,
          timeout=5
        )
        mensaje = "Nota creada exitosamente"
      
      response.raise_for_status()
      
      messagebox.showinfo("Éxito", mensaje)
      self.cancelar_edicion()
      self.cargar_notas()
      
    except requests.exceptions.RequestException as e:
      messagebox.showerror("Error", f"Error al guardar nota:\n{str(e)}")
      self.actualizar_estado("❌ Error al guardar nota")

  def eliminar_nota(self):
    """Eliminar la nota seleccionada."""
    if not self.nota_seleccionada_id:
      return
    
    # Confirmar eliminación
    respuesta = messagebox.askyesno(
      "Confirmar Eliminación",
      f"¿Estás seguro de que deseas eliminar la nota #{self.nota_seleccionada_id}?\n\n"
      "Esta acción no se puede deshacer."
    )
    
    if not respuesta:
      return
    
    try:
      self.actualizar_estado(f"🗑️ Eliminando nota #{self.nota_seleccionada_id}...")
      response = requests.delete(
        f"{self.API_URL}{self.nota_seleccionada_id}/",
        timeout=5
      )
      response.raise_for_status()
      
      messagebox.showinfo("Éxito", "Nota eliminada exitosamente")
      self.cancelar_edicion()
      self.cargar_notas()
      
    except Exception as e:
      messagebox.showerror("Error", f"Error al eliminar nota:\n{str(e)}")
      self.actualizar_estado("❌ Error al eliminar nota")

  def cancelar_edicion(self):
    """Cancelar la edición actual y limpiar el formulario."""
    self.modo_edicion = False
    self.nota_seleccionada_id = None
    
    # Limpiar y deshabilitar campos
    self.entry_titulo.config(state=tk.NORMAL)
    self.entry_titulo.delete(0, tk.END)
    self.entry_titulo.config(state=tk.DISABLED)
    
    self.text_contenido.config(state=tk.NORMAL)
    self.text_contenido.delete('1.0', tk.END)
    self.text_contenido.config(state=tk.DISABLED)
    
    # Restaurar botones
    self.btn_guardar.config(state=tk.DISABLED)
    self.btn_cancelar.config(state=tk.DISABLED)
    self.btn_nueva.config(state=tk.NORMAL)
    self.btn_editar.config(state=tk.DISABLED)
    self.btn_eliminar.config(state=tk.DISABLED)
    self.btn_actualizar.config(state=tk.NORMAL)
    
    # Limpiar selección
    self.tree.selection_remove(self.tree.selection())
    
    self.actualizar_estado("✅ Listo")

  def formatear_fecha(self, fecha_str: str) -> str:
    """Formatear fecha ISO a formato legible."""
    try:
      fecha = datetime.fromisoformat(fecha_str.replace('Z', '+00:00'))
      return fecha.strftime('%d/%m/%Y %H:%M')
    except:
      return fecha_str

  def cerrar_aplicacion(self):
    """Cerrar la aplicación con confirmación si hay edición en curso."""
    if self.modo_edicion:
      respuesta = messagebox.askyesno(
        "Confirmar Salida",
        "Hay cambios sin guardar.\n¿Deseas salir de todas formas?"
      )
      if not respuesta:
        return
    
    self.root.destroy()

  def run(self):
    """Iniciar el loop principal de la aplicación."""
    self.root.mainloop()


if __name__ == "__main__":
  app = BlocNotasApp()
  app.run()
