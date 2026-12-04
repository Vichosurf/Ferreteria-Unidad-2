"""
URL configuration for the Ferretería catalog project.
"""

from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from catalogo import views

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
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
