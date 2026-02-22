from django.db import models

# Create your models here.

class Nota(models.Model):
    titulo = models.CharField(max_length=50)
    contenido = models.TextField(null=True, blank=True)
    fecha = models.DateField(auto_now_add=True)
    favorito = models.BooleanField(default=False)