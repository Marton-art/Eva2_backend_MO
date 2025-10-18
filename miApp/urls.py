from django.urls import path
from . import views
urlpatterns = [
    path('', views.main, name='menu'),
    path('entrenamiento_categoria:<str:categoria>', views.entrenamiento_categoria, name='categoria_entrenamiento'),
    path('ropa_categoria:<str:categoria>', views.ropa_categoria, name='categoria_ropa'),
    path('calzado_categoria:<str:categoria>', views.calzado_categoria, name='categoria_calzado')
]