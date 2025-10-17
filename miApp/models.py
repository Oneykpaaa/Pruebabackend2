from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    imagen_url = models.CharField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    descripcion = models.TextField()
    imagen_url = models.CharField(max_length=500, blank=True, null=True) 
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre
