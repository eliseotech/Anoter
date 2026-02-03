
from django.urls import path
from .views import NotaListCreate, NotaDetail

urlpatterns = [
  path('notas/', NotaListCreate.as_view(), name='nota-list-create'),
  path('notas/<int:pk>/', NotaDetail.as_view(), name='nota-detail'),
]
