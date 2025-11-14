from django.urls import path
from .views import listar_musicas, adicionar_musica

urlpatterns = [
    path('', listar_musicas, name='listar_musicas'),
    path('adicionar/', adicionar_musica, name='adicionar_musica'),
]
