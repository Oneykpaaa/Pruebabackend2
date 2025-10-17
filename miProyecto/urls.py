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
from django.contrib import admin
from django.urls import path
from miApp import views  

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.pagina_principal, name='pagina_principal'),
    path('categoria/<int:categoria_id>/', views.productos_por_categoria, name='productos_por_categoria'),
    path('producto/<int:producto_id>/', views.detalle_producto, name='detalle_producto'),

    path('gestion/login/', views.login_admin, name='login_admin'),
    path('gestion/panel/', views.panel_admin, name='panel_admin'),
    path('gestion/logout/', views.logout_admin, name='logout_admin'),
    path('gestion/agregar/', views.agregar_producto, name='agregar_producto'),
    path('gestion/editar/<int:producto_id>/', views.editar_producto, name='editar_producto'),
    path('gestion/eliminar/<int:producto_id>/', views.eliminar_producto, name='eliminar_producto'),
]
