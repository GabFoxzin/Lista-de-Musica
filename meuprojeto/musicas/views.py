from django.shortcuts import render, redirect
from .models import Musica

def listar_musicas(request):
    musicas = Musica.objects.all()
    return render(request, 'musicas/lista.html', {'musicas': musicas})

def adicionar_musica(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        artista = request.POST.get('artista')

        Musica.objects.create(titulo=titulo, artista=artista)

        return redirect('listar_musicas')

    return render(request, 'musicas/adicionar.html')
