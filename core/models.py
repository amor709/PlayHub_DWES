from django.db import models

class Juego(models.Model):
    PLATAFORMAS = [
        ('PC', 'PC'),
        ('PS', 'PlayStation'),
        ('XBOX', 'Xbox'),
        ('SWITCH', 'Switch'),
    ]

    titulo = models.CharField(max_length=50)
    plataforma = models.CharField(max_length=50, choices=PLATAFORMAS)
    precio = models.DecimalField(max_digits=5, decimal_places=2) #no se como poner el positivo
    fecha_lanzamiento = models.DateField(auto_now=False)

class Resena(models.Model):
    juego_titulo = models.CharField(max_length=50)
    usuario_username = models.CharField(max_length=50)
    puntuacion = models.CharField(max_length=50) #no se como hacer entre 1 y 10
    comentario = models.TextField()
    fecha = models.DateField(auto_now=False)






