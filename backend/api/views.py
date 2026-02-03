
from rest_framework import generics, status
from rest_framework.response import Response
from .models import Nota
from .serializers import NotaSerializer


class NotaListCreate(generics.ListCreateAPIView):
  """
  Vista para listar todas las notas y crear nuevas notas.
  
  GET /api/notas/ - Lista todas las notas
  POST /api/notas/ - Crea una nueva nota
  """
  queryset = Nota.objects.all()
  serializer_class = NotaSerializer
  pagination_class = None  # Deshabilitar paginación para simplificar

  def create(self, request, *args, **kwargs):
    """
    Crear una nueva nota con validación personalizada.
    """
    serializer = self.get_serializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    self.perform_create(serializer)
    headers = self.get_success_headers(serializer.data)
    return Response(
      serializer.data,
      status=status.HTTP_201_CREATED,
      headers=headers
    )


class NotaDetail(generics.RetrieveUpdateDestroyAPIView):
  """
  Vista para obtener, actualizar y eliminar una nota específica.
  
  GET /api/notas/<id>/ - Obtiene una nota específica
  PUT /api/notas/<id>/ - Actualiza completamente una nota
  PATCH /api/notas/<id>/ - Actualiza parcialmente una nota
  DELETE /api/notas/<id>/ - Elimina una nota
  """
  queryset = Nota.objects.all()
  serializer_class = NotaSerializer

  def destroy(self, request, *args, **kwargs):
    """
    Eliminar una nota con mensaje de confirmación.
    """
    instance = self.get_object()
    self.perform_destroy(instance)
    return Response(
      {"message": "Nota eliminada exitosamente."},
      status=status.HTTP_200_OK
    )
