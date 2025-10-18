from django.contrib import admin
from .models import Producto

class ProductoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'stock', 'descripcion', 'imagen']

# Register your models here.

admin.site.register(Producto)
