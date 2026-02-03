
from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Nota


class NotaModelTest(TestCase):
  """
  Tests para el modelo Nota.
  """
  
  def setUp(self):
    self.nota = Nota.objects.create(
      titulo="Nota de prueba",
      contenido="Contenido de prueba"
    )

  def test_nota_creation(self):
    """Test de creación de nota."""
    self.assertEqual(self.nota.titulo, "Nota de prueba")
    self.assertEqual(self.nota.contenido, "Contenido de prueba")
    self.assertIsNotNone(self.nota.fecha_creacion)
    self.assertIsNotNone(self.nota.fecha_actualizacion)

  def test_nota_str(self):
    """Test del método __str__."""
    self.assertEqual(str(self.nota), "Nota de prueba")


class NotaAPITest(APITestCase):
  """
  Tests para la API de Notas.
  """
  
  def setUp(self):
    self.nota = Nota.objects.create(
      titulo="Nota API",
      contenido="Contenido API"
    )
    self.list_url = '/api/notas/'
    self.detail_url = f'/api/notas/{self.nota.id}/'

  def test_get_notas_list(self):
    """Test para obtener lista de notas."""
    response = self.client.get(self.list_url)
    self.assertEqual(response.status_code, status.HTTP_200_OK)
    self.assertEqual(len(response.data), 1)

  def test_create_nota(self):
    """Test para crear una nota."""
    data = {
      'titulo': 'Nueva nota',
      'contenido': 'Nuevo contenido'
    }
    response = self.client.post(self.list_url, data)
    self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    self.assertEqual(Nota.objects.count(), 2)

  def test_get_nota_detail(self):
    """Test para obtener detalle de una nota."""
    response = self.client.get(self.detail_url)
    self.assertEqual(response.status_code, status.HTTP_200_OK)
    self.assertEqual(response.data['titulo'], 'Nota API')

  def test_update_nota(self):
    """Test para actualizar una nota."""
    data = {
      'titulo': 'Nota actualizada',
      'contenido': 'Contenido actualizado'
    }
    response = self.client.put(self.detail_url, data)
    self.assertEqual(response.status_code, status.HTTP_200_OK)
    self.nota.refresh_from_db()
    self.assertEqual(self.nota.titulo, 'Nota actualizada')

  def test_delete_nota(self):
    """Test para eliminar una nota."""
    response = self.client.delete(self.detail_url)
    self.assertEqual(response.status_code, status.HTTP_200_OK)
    self.assertEqual(Nota.objects.count(), 0)
