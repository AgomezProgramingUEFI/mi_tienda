"""
URL configuration for mi_tienda project.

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
# mi_tienda_proyecto/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from tienda.views import home, registro_usuario, logged_out, agregar_producto, agregar_categoria, editar_producto, eliminar_producto
urlpatterns = [
    path('admin/', admin.site.urls),
    path('registro/', registro_usuario, name='registro'),
    path('accounts/', include('django.contrib.auth.urls')),
  
    path('', home, name='home'),
    path('accounts', logged_out, name='logged_out'),
    path('agregar/', agregar_producto, name='agregar_producto'),
    path('agregar-categoria/', agregar_categoria, name='agregar_categoria'),
    path('editar/<int:producto_id>/', editar_producto, name='editar_producto'),
    path('eliminar/<int:producto_id>/', eliminar_producto, name='eliminar_producto'),
]

# Configuración para servir archivos multimedia en modo de desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)