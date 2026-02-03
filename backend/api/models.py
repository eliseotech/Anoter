
from django.db import models


class Nota(models.Model):
  """
  Modelo para representar una nota en el bloc de notas.
  
  Atributos:
    titulo: Título de la nota (máximo 200 caracteres)
    contenido: Contenido completo de la nota
    fecha_creacion: Fecha y hora de creación (automática)
    fecha_actualizacion: Fecha y hora de última actualización (automática)
  """
  titulo = models.CharField(max_length=200, verbose_name="Título")
  contenido = models.TextField(verbose_name="Contenido")
  fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
  fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Fecha de Actualización")

  class Meta:
    verbose_name = "Nota"
    verbose_name_plural = "Notas"
    ordering = ['-fecha_actualizacion']  # Ordenar por más reciente primero

  def __str__(self):
    return self.titulo
