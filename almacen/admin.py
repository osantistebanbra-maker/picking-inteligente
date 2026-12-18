from django.contrib import admin
from .models import Almacen, Ubicacion, Producto, StockUbicacion

admin.site.register(Almacen)
admin.site.register(Ubicacion)
admin.site.register(Producto)
admin.site.register(StockUbicacion)
