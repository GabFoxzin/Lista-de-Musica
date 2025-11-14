from django.db import models

class Musica(models.Model):
    titulo = models.CharField(max_length=100)
    artista = models.CharField(max_length=100)
    ano = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.titulo
