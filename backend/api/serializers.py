
from rest_framework import serializers
from .models import Nota


class NotaSerializer(serializers.ModelSerializer):
  """
  Serializador para el modelo Nota.
  Convierte instancias de Nota a JSON y viceversa.
  """
  
  class Meta:
    model = Nota
    fields = ['id', 'titulo', 'contenido', 'fecha_creacion', 'fecha_actualizacion']
    read_only_fields = ['id', 'fecha_creacion', 'fecha_actualizacion']

  def validate_titulo(self, value):
    """
    Validar que el título no esté vacío.
    """
    if not value or value.strip() == '':
      raise serializers.ValidationError("El título no puede estar vacío.")
    return value

  def validate_contenido(self, value):
    """
    Validar que el contenido no esté vacío.
    """
    if not value or value.strip() == '':
      raise serializers.ValidationError("El contenido no puede estar vacío.")
    return value
