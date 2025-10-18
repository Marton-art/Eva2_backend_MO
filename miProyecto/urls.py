"""
URL configuration for miProyecto project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# proyecto_principal/urls.py

from django.contrib import admin
from django.urls import path, include

# 1. IMPORTA las funciones necesarias de Django
from django.conf import settings 
from django.conf.urls.static import static 

urlpatterns = [
    path('admin/', admin.site.urls),
    # Incluye las URLs de tus apps, por ejemplo:
    path('', include('miApp.urls')), 
]

# 2. AGREGA este bloque AL FINAL, FUERA de la lista urlpatterns
# Esto SOLO se ejecuta cuando estás en modo de desarrollo (DEBUG=True)
if settings.DEBUG:
    # Esta línea le dice a Django cómo servir los archivos subidos por el usuario (MEDIA)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)