from django.urls import path
from .views import (
JuegoListView, JuegoCreateView, JuegoUpdateView, JuegoDeleteView
)

urlpatterns = [
    path('', JuegoListView.as_view(), name='listado_juego'),
    path('create/', JuegoCreateView.as_view(), name='crear_juego'),
    path('editar/<int:pk>', JuegoUpdateView.as_view(), name='actualizar_juego'),
    path('borrar/<int:pk>', JuegoDeleteView.as_view(), name='eliminar_juego')
]