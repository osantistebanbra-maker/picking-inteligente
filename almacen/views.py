
from django.shortcuts import render, redirect, get_object_or_404
from .models import Almacen, Ubicacion, Producto, StockUbicacion


# =====================================
# GESTIÓN DE ALMACENES
# =====================================

def listar_almacenes(request):
    almacenes = Almacen.objects.all()

    return render(request, 'almacen/listar_almacenes.html', {
        'almacenes': almacenes
    })


def registrar_almacen(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        codigo = request.POST.get('codigo')
        num_pasillos = request.POST.get('num_pasillos')
        num_niveles = request.POST.get('num_niveles')

        Almacen.objects.create(
            nombre=nombre,
            codigo=codigo,
            num_pasillos=num_pasillos,
            num_niveles=num_niveles
        )

        return redirect('listar_almacenes')

    return render(request, 'almacen/registrar_almacen.html')


def eliminar_almacen(request, id):
    almacen = get_object_or_404(Almacen, id=id)

    if request.method == 'POST':
        almacen.delete()

    return redirect('listar_almacenes')


# =====================================
# GESTIÓN DE UBICACIONES
# =====================================

def listar_ubicaciones(request):
    ubicaciones = Ubicacion.objects.select_related('almacen').all()

    return render(request, 'almacen/listar_ubicaciones.html', {
        'ubicaciones': ubicaciones
    })


def registrar_ubicacion(request):
    almacenes = Almacen.objects.all()

    if request.method == 'POST':
        almacen_id = request.POST.get('almacen')
        pasillo = request.POST.get('pasillo')
        estante = request.POST.get('estante')
        nivel = request.POST.get('nivel')
        codigo = request.POST.get('codigo_ubicacion')

        Ubicacion.objects.create(
            almacen_id=almacen_id,
            pasillo=pasillo,
            estante=estante,
            nivel=nivel,
            codigo_ubicacion=codigo
        )

        return redirect('listar_ubicaciones')

    return render(request, 'almacen/registrar_ubicacion.html', {
        'almacenes': almacenes
    })
# =====================================
# GESTIÓN DE PRODUCTOS
# =====================================

def listar_productos(request):
    productos = Producto.objects.select_related(
        'ubicacion_principal'
    ).all()

    return render(request, 'almacen/listar_productos.html', {
        'productos': productos
    })


def registrar_producto(request):
    ubicaciones = Ubicacion.objects.all()

    if request.method == 'POST':
        sku = request.POST.get('sku')
        descripcion = request.POST.get('descripcion')
        unidad = request.POST.get('unidad')
        peso_kg = request.POST.get('peso_kg')
        categoria = request.POST.get('categoria')
        ubicacion_id = request.POST.get('ubicacion_principal')

        Producto.objects.create(
            sku=sku,
            descripcion=descripcion,
            unidad=unidad,
            peso_kg=peso_kg,
            categoria=categoria,
            ubicacion_principal_id=ubicacion_id or None
        )

        return redirect('listar_productos')

    return render(request, 'almacen/registrar_producto.html', {
        'ubicaciones': ubicaciones
    })

# =====================================
# GESTIÓN DE EXISTENCIAS (STOCK)
# =====================================

def listar_existencias(request):
    existencias = StockUbicacion.objects.select_related(
        'producto', 'ubicacion'
    ).all()

    return render(request, 'almacen/listar_existencias.html', {
        'existencias': existencias
    })


def registrar_existencia(request):
    productos = Producto.objects.all()
    ubicaciones = Ubicacion.objects.all()

    if request.method == 'POST':
        producto_id = request.POST.get('producto')
        ubicacion_id = request.POST.get('ubicacion')
        cantidad = request.POST.get('cantidad')
        lote = request.POST.get('lote')

        StockUbicacion.objects.create(
            producto_id=producto_id,
            ubicacion_id=ubicacion_id,
            cantidad=cantidad,
            lote=lote
        )

        return redirect('listar_existencias')

    return render(request, 'almacen/registrar_existencia.html', {
        'productos': productos,
        'ubicaciones': ubicaciones
    })

# =====================================
# MAPA VISUAL DEL ALMACÉN (RF20)
# =====================================

def mapa_almacen(request):
    ubicaciones = Ubicacion.objects.select_related(
        'almacen'
    ).prefetch_related(
        'existencias__producto'
    ).all()

    for ubicacion in ubicaciones:
        cantidad_total = sum(
            existencia.cantidad
            for existencia in ubicacion.existencias.all()
        )

        ubicacion.stock_total = cantidad_total

        if cantidad_total == 0:
            ubicacion.estado_stock = 'agotado'
        elif cantidad_total <= 5:
            ubicacion.estado_stock = 'bajo'
        else:
            ubicacion.estado_stock = 'normal'

    return render(request, 'almacen/mapa_almacen.html', {
        'ubicaciones': ubicaciones
    })

# =====================================
# EDITAR PRODUCTO
# =====================================

def editar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    ubicaciones = Ubicacion.objects.all()

    if request.method == 'POST':
        producto.sku = request.POST.get('sku')
        producto.descripcion = request.POST.get('descripcion')
        producto.unidad = request.POST.get('unidad')
        producto.peso_kg = request.POST.get('peso_kg')
        producto.categoria = request.POST.get('categoria')

        ubicacion_id = request.POST.get('ubicacion_principal')
        producto.ubicacion_principal_id = ubicacion_id or None

        producto.save()

        return redirect('listar_productos')

    return render(request, 'almacen/editar_producto.html', {
        'producto': producto,
        'ubicaciones': ubicaciones
    })


# =====================================
# ELIMINAR PRODUCTO
# =====================================

def eliminar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        # No eliminar productos que tengan existencias registradas.
        if producto.existencias.exists():
            return redirect('listar_productos')

        producto.delete()

    return redirect('listar_productos')

# =====================================
# EDITAR EXISTENCIA
# =====================================

def editar_existencia(request, id):
    existencia = get_object_or_404(StockUbicacion, id=id)
    productos = Producto.objects.all()
    ubicaciones = Ubicacion.objects.all()

    if request.method == 'POST':
        existencia.producto_id = request.POST.get('producto')
        existencia.ubicacion_id = request.POST.get('ubicacion')
        existencia.cantidad = request.POST.get('cantidad')
        existencia.lote = request.POST.get('lote')

        existencia.save()

        return redirect('listar_existencias')

    return render(request, 'almacen/editar_existencia.html', {
        'existencia': existencia,
        'productos': productos,
        'ubicaciones': ubicaciones
    })


# =====================================
# ELIMINAR EXISTENCIA
# =====================================

def eliminar_existencia(request, id):
    existencia = get_object_or_404(StockUbicacion, id=id)

    if request.method == 'POST':
        existencia.delete()

    return redirect('listar_existencias')