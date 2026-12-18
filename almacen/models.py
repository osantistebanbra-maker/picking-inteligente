
from django.db import models


class Almacen(models.Model):
    nombre = models.CharField(max_length=100)
    codigo = models.CharField(max_length=20, unique=True)
    num_pasillos = models.PositiveIntegerField()
    num_niveles = models.PositiveIntegerField()

    def __str__(self):
        return self.nombre


class Ubicacion(models.Model):
    almacen = models.ForeignKey(
        Almacen,
        on_delete=models.CASCADE,
        related_name="ubicaciones"
    )
    pasillo = models.PositiveIntegerField()
    estante = models.PositiveIntegerField()
    nivel = models.PositiveIntegerField()
    codigo_ubicacion = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.codigo_ubicacion


class Producto(models.Model):
    sku = models.CharField(max_length=50, unique=True)
    descripcion = models.CharField(max_length=200)
    unidad = models.CharField(max_length=30)
    peso_kg = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.CharField(max_length=100)
    ubicacion_principal = models.ForeignKey(
        Ubicacion,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="productos"
    )

    def __str__(self):
        return f"{self.sku} - {self.descripcion}"


class StockUbicacion(models.Model):
    ubicacion = models.ForeignKey(
        Ubicacion,
        on_delete=models.CASCADE,
        related_name="existencias"
    )
    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE,
        related_name="existencias"
    )
    cantidad = models.PositiveIntegerField(default=0)
    lote = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.producto.sku} - {self.ubicacion.codigo_ubicacion}"
