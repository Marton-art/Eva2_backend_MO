from django.shortcuts import render
from .models import Producto

# Create your views here.

def main(request):
    context ={}

    productos = Producto.objects.all()

    context['productos'] = productos

    return render(request, 'main.html', context)

def entrenamiento_categoria(request, categoria):
    context = {}

    productos = Producto.objects.filter(categoria=categoria)

    context['productos'] = productos
    return render(request, 'entrenamiento_categoria.html', context)

def ropa_categoria(request, categoria):
    context = {}

    productos = Producto.objects.filter(categoria=categoria)

    context['productos'] = productos
    return render(request, 'ropa_categoria.html', context)

def calzado_categoria(request, categoria):
    context = {}

    productos = Producto.objects.filter(categoria=categoria)

    context['productos'] = productos
    return render(request, 'calzado_categoria.html', context)