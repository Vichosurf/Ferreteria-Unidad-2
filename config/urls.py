"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import include, path
from catalogo import views

urlpatterns = [
    path('api/', include('catalogo.api_urls')),
    path(
        'admin/',
        views.panel_administracion,
        name='panel_administracion',
    ),
    path('admin/', admin.site.urls),
    path(
        'productos/<int:producto_id>/',
        views.detalle_producto,
        name='detalle_producto',
    ),
    path(
        'productos/<int:producto_id>/guardar/',
        views.guardar_producto,
        name='producto_guardar',
    ),
    path(
        'productos/<int:producto_id>/guardar/quitar/',
        views.quitar_producto_guardado,
        name='producto_guardado_quitar',
    ),
    path(
        'productos/nuevo/',
        views.CrearProductoView.as_view(),
        name='producto_crear',
    ),
    path(
        'productos/<int:producto_id>/editar/',
        views.EditarProductoView.as_view(),
        name='producto_editar',
    ),
    path(
        'productos/<int:producto_id>/eliminar/',
        views.EliminarProductoView.as_view(),
        name='producto_eliminar',
    ),
    path('', views.inicio, name='inicio'),
    path('comprar/', views.catalogo, name='catalogo'),
    path('carrito/', views.carrito, name='carrito'),
    path(
        'carrito/agregar/<int:producto_id>/',
        views.agregar_al_carrito,
        name='carrito_agregar',
    ),
    path('carrito/actualizar/', views.actualizar_carrito, name='carrito_actualizar'),
    path(
        'carrito/quitar/<int:producto_id>/',
        views.eliminar_del_carrito,
        name='carrito_eliminar',
    ),
    path('carrito/pagar/', views.pagar_carrito, name='carrito_pagar'),
    path('ayuda/', views.ayuda, name='ayuda'),
    path('terminos-y-condiciones/', views.terminos, name='terminos'),
    path(
        'reportes/resumen-categorias/',
        views.reporte_resumen_categorias,
        name='reporte_resumen_categorias',
    ),
    path(
        'reportes/stock-critico/',
        views.reporte_stock_critico,
        name='reporte_stock_critico',
    ),
    path(
        'productos/<int:producto_id>/comprar/',
        views.comprar_producto,
        name='comprar_producto',
    ),
    path('cuenta/registro/', views.registro, name='registro'),
    path(
        'cuenta/iniciar-sesion/',
        views.IniciarSesionView.as_view(),
        name='iniciar_sesion',
    ),
    path(
        'cuenta/cerrar-sesion/',
        views.CerrarSesionView.as_view(),
        name='cerrar_sesion',
    ),
    path('consultas/nueva/', views.CrearConsultaView.as_view(), name='consulta'),
    path(
        'consultas/enviada/',
        views.consulta_enviada,
        name='consulta_enviada',
    ),
    path('mi-cuenta/historial/', views.historial, name='historial'),
    path(
        'mi-cuenta/productos-guardados/',
        views.productos_guardados,
        name='productos_guardados',
    ),
    path(
        'mi-cuenta/notificaciones/',
        views.notificaciones,
        name='notificaciones',
    ),
    path(
        'mi-cuenta/configuracion/',
        views.configuracion,
        name='configuracion',
    ),
]
