
from django.urls import path
from . import views

urlpatterns = [

    # GESTIÓN DE ALMACENES
    path('', views.listar_almacenes, name='listar_almacenes'),
    path('registrar/', views.registrar_almacen, name='registrar_almacen'),
    path('eliminar/<int:id>/', views.eliminar_almacen, name='eliminar_almacen'),

    # GESTIÓN DE UBICACIONES
    path('ubicaciones/', views.listar_ubicaciones, name='listar_ubicaciones'),
    path('ubicaciones/registrar/', views.registrar_ubicacion, name='registrar_ubicacion'),

    # GESTIÓN DE PRODUCTOS
    path('productos/', views.listar_productos, name='listar_productos'),
    path('productos/registrar/', views.registrar_producto, name='registrar_producto'),

    # GESTIÓN DE EXISTENCIAS
    path('existencias/', views.listar_existencias, name='listar_existencias'),
    path('existencias/registrar/', views.registrar_existencia, name='registrar_existencia'),

    # MAPA VISUAL DEL ALMACÉN
    path('mapa/', views.mapa_almacen, name='mapa_almacen'),

    # EDITAR Y ELIMINAR PRODUCTOS
    path('productos/editar/<int:id>/', views.editar_producto, name='editar_producto'),
    path('productos/eliminar/<int:id>/', views.eliminar_producto, name='eliminar_producto'),

    # EDITAR Y ELIMINAR EXISTENCIAS
    path('existencias/editar/<int:id>/', views.editar_existencia, name='editar_existencia'),
    path('existencias/eliminar/<int:id>/', views.eliminar_existencia, name='eliminar_existencia'),
]
