from django.db import models

# Create your models here.

class Producto(models.Model):
    nombre = models.CharField(max_length=50)
    precio = models.FloatField()
    stock = models.IntegerField()
    categoria = models.CharField(null=True)
    descripcion = models.CharField(max_length=200)
    imagen = models.ImageField(upload_to='productos/imagenes/')

    def __str__(self):
        return self.nombre