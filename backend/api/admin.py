
from django.contrib import admin
from .models import Nota


@admin.register(Nota)
class NotaAdmin(admin.ModelAdmin):
  """
  Configuración del panel de administración para el modelo Nota.
  """
  list_display = ('id', 'titulo', 'fecha_creacion', 'fecha_actualizacion')
  list_filter = ('fecha_creacion', 'fecha_actualizacion')
  search_fields = ('titulo', 'contenido')
  readonly_fields = ('fecha_creacion', 'fecha_actualizacion')
  
  fieldsets = (
    ('Información de la Nota', {
      'fields': ('titulo', 'contenido')
    }),
    ('Metadatos', {
      'fields': ('fecha_creacion', 'fecha_actualizacion'),
      'classes': ('collapse',)
    }),
  )
