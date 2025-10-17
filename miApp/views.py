from django.shortcuts import render, get_object_or_404, redirect
from .models import Producto, Categoria

def pagina_principal(request):
    productos = Producto.objects.all()
    categorias = Categoria.objects.all()
    return render(request, 'pagina_inicio.html', {'productos': productos, 'categorias': categorias})

def productos_por_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    productos = Producto.objects.filter(categoria=categoria)
    categorias = Categoria.objects.all()
    return render(request, 'categoria_producto.html', {
        'categoria': categoria,
        'productos': productos,
        'categorias': categorias,
    })

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    return render(request, 'detalles_productos.html', {'producto': producto})

def login_admin(request):
    if request.method == 'POST':
        usuario = request.POST.get('usuario')
        clave = request.POST.get('clave')

        if usuario == 'ES02' and clave == 'pbe-es-02':
            request.session['admin_logueado'] = True
            return redirect('panel_admin')
        else:
            return render(request, 'login_admin.html', {'error': 'Credenciales incorrectas.'})
    
    return render(request, 'login_admin.html')

def panel_admin(request):
    if not request.session.get('admin_logueado'):
        return redirect('login_admin')
    
    productos = Producto.objects.all()
    categorias = Categoria.objects.all()
    return render(request, 'panel_admin.html', {
        'productos': productos,
        'categorias': categorias
    })

def agregar_producto(request):
    if not request.session.get('admin_logueado'):
        return redirect('login_admin')

    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        precio = request.POST.get('precio')
        stock = request.POST.get('stock')
        descripcion = request.POST.get('descripcion')
        imagen_url = request.POST.get('imagen_url')
        categoria_id = request.POST.get('categoria')

        categoria = get_object_or_404(Categoria, id=categoria_id)

        Producto.objects.create(
            nombre=nombre,
            precio=precio,
            stock=stock,
            descripcion=descripcion,
            imagen_url=imagen_url,
            categoria=categoria
        )
        return redirect('panel_admin')

    categorias = Categoria.objects.all()
    return render(request, 'agregar_producto.html', {'categorias': categorias})

def editar_producto(request, producto_id):
    if not request.session.get('admin_logueado'):
        return redirect('login_admin')

    producto = get_object_or_404(Producto, id=producto_id)

    if request.method == 'POST':
        producto.nombre = request.POST.get('nombre')
        producto.precio = request.POST.get('precio')
        producto.stock = request.POST.get('stock')
        producto.descripcion = request.POST.get('descripcion')
        producto.imagen_url = request.POST.get('imagen_url')
        categoria_id = request.POST.get('categoria')
        producto.categoria = get_object_or_404(Categoria, id=categoria_id)
        producto.save()
        return redirect('panel_admin')

    categorias = Categoria.objects.all()
    return render(request, 'editar_producto.html', {
        'producto': producto,
        'categorias': categorias
    })

def eliminar_producto(request, producto_id):
    if not request.session.get('admin_logueado'):
        return redirect('login_admin')

    producto = get_object_or_404(Producto, id=producto_id)
    producto.delete()
    return redirect('panel_admin')

def logout_admin(request):
    request.session.flush()
    return redirect('pagina_principal')
