# Catálogo Online - Ferretería

Aplicación web desarrollada con Django para administrar y consultar un catálogo
de productos de ferretería. El proyecto usa SQLite, Django ORM y Django Admin.

## Requisitos

- Python 3.12 o una versión compatible con Django indicada en `requirements.txt`.
- Git para clonar el repositorio.

## Instalación en Windows

Abre PowerShell en la carpeta donde quieras guardar el proyecto y ejecuta:

```powershell
git clone https://github.com/Vichosurf/Ferreteria-Unidad-2.git
cd Ferreteria-Unidad-2
git switch Vega-ti3041-es4
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata productos
python manage.py createsuperuser
python manage.py runserver
```

Si PowerShell bloquea la activación del entorno virtual, puedes ejecutar los
comandos de instalación y Django usando directamente
`.venv\Scripts\python.exe`.

Abre <http://127.0.0.1:8000/> para ver la aplicación y
<http://127.0.0.1:8000/admin/> para entrar al panel administrativo.

## Verificación de etapa 0

Después de cargar la fixture, comprueba los productos persistidos y que la
portada los muestra desde la base de datos:

```powershell
python manage.py shell -c "from catalogo.models import Producto; print(Producto.objects.count())"
python manage.py test catalogo.tests.CatalogoTests.test_portada_muestra_productos_de_la_base_de_datos
```

Inicia el servidor y abre <http://127.0.0.1:8000/> para comprobar el catálogo
en el navegador.

## Funcionalidades

- La portada (`/`) muestra directamente el catálogo, que también está
  disponible en `/comprar/`. Se puede explorar como invitado, buscar productos,
  filtrar por categoría y abrir el detalle de cada producto.
- El personal autorizado puede crear, editar y eliminar productos desde el
  catálogo. Para evitar cambios no autorizados, estas acciones requieren una
  cuenta marcada como personal; eliminar un producto con compras asociadas no
  está permitido.
- Las personas pueden crear una cuenta e iniciar o cerrar sesión. No hace falta
  iniciar sesión para explorar; sí se requiere para registrar una compra de
  demostración.
- Para registrar una compra de demostración hay que iniciar sesión o crear una
  cuenta. No se solicitan datos de pago ni se procesa ningún cobro; una compra
  válida es simulada, descuenta unidades del stock y se guarda en el historial
  del usuario.
- El formulario de consultas se encuentra en `/consultas/nueva/` y requiere
  iniciar sesión. El usuario puede revisar sus compras y notificaciones desde
  las páginas de su cuenta.
- El panel Django Admin permite administrar productos y revisar consultas,
  compras y notificaciones. La configuración del sitio permite cambiar el color
  de fondo.
- Las preferencias de idioma, tema y notificaciones se guardan en la sesión del
  navegador. La navegación y el pie de página incluyen accesos a contacto,
  ayuda, configuración, términos y condiciones, información de la empresa y
  servicio al cliente.

El superusuario es local a cada instalación. Créalo con
`python manage.py createsuperuser`; no se incluyen credenciales en el repositorio.

## Productos iniciales

La fixture `catalogo/fixtures/productos.json` contiene los 40 productos de la
variante A. Se carga con:

```powershell
python manage.py loaddata productos
```

Existe también una fixture opcional con cinco productos adicionales:

```powershell
python manage.py loaddata productos_adicionales
```

## Pruebas y verificaciones

Ejecuta las pruebas de la aplicación:

```powershell
python manage.py test catalogo
```

Comprueba la configuración y que no falten migraciones:

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
```

## API REST del catálogo

La API expone el modelo Producto mediante Django REST Framework y responde en JSON.

| Método | Ruta | Acceso | Respuesta esperada |
|---|---|---|---|
| GET | /api/productos/ | Público | 200; listado |
| GET | /api/productos/<id>/ | Público | 200 o 404 |
| POST | /api/productos/ | JWT requerido | 201 o 400 |
| PUT/PATCH | /api/productos/<id>/ | JWT requerido | 200, 400 o 404 |
| DELETE | /api/productos/<id>/ | JWT requerido | 204 o 404 |
| POST | /api/token/ | Credenciales | 200 con access y refresh, o 401 |
| POST | /api/token/refresh/ | Refresh token | 200 con tokens nuevos, o 401 |

### Obtener un token

Con el servidor levantado, solicita tokens con un usuario activo (por ejemplo, el superusuario creado localmente):

```powershell
curl.exe -X POST http://127.0.0.1:8000/api/token/ -H "Content-Type: application/json" -d '{"username":"TU_USUARIO","password":"TU_CLAVE"}'
```

Para escribir, incluye el access token en el encabezado Authorization:

```powershell
curl.exe -X POST http://127.0.0.1:8000/api/productos/ -H "Authorization: Bearer TU_ACCESS_TOKEN" -H "Content-Type: application/json" -d '{"nombre":"Taladro API","categoria":"Herramientas eléctricas","precio":49990,"stock":8}'
```

La configuración usa access tokens de 15 minutos, refresh tokens de un día y rotación con revocación del refresh token anterior. La aplicación rest_framework_simplejwt.token_blacklist está habilitada; ejecuta python manage.py migrate después de instalar las dependencias.

La implementación se contrastó con la [guía de permisos de DRF](https://www.django-rest-framework.org/api-guide/permissions/), la [guía de serializers y validación de DRF](https://www.django-rest-framework.org/api-guide/serializers/) y la [documentación de configuración de SimpleJWT](https://django-rest-framework-simplejwt.readthedocs.io/en/stable/settings.html). La matriz publicada de versiones oficialmente soportadas por SimpleJWT no incluye Django 6.1 ni DRF 3.18, que son las versiones fijadas en este proyecto. Por tanto, la compatibilidad de esa combinación debe validarse ejecutando las pruebas localmente y no se presenta como oficialmente certificada.

**Seguridad:** no guardes contraseñas ni tokens en el repositorio. En producción, configura DJANGO_SECRET_KEY como variable de entorno, desactiva DEBUG y utiliza HTTPS. La clave de desarrollo de respaldo no debe utilizarse en producción.

### Validaciones

ProductoSerializer utiliza el modelo Producto y conserva sus restricciones de nombre, categoría, precio y stock; además, limpia los espacios al inicio y final del nombre. Los datos inválidos deben producir 400 Bad Request con errores por campo.

## Pruebas de la ES4

Ejecuta estas comprobaciones en el entorno local:

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test catalogo
python manage.py test catalogo.test_api
```

Importa coleccion_api.postman_collection.json en Postman y configura las variables base_url, username, password y producto_id_existente. Ejecuta las solicitudes en orden. Registra los códigos realmente obtenidos en pruebas_api.md.

## Trazabilidad ES4

Repositorio: https://github.com/Vichosurf/Ferreteria-Unidad-2  
Rama: Vega-ti3041-es4  
No se incluyen credenciales; cada instalación crea su propio superusuario.


La API también evita un error interno cuando se intenta eliminar un producto que tiene compras asociadas: responde `409 Conflict` y conserva el registro. Un DELETE de un producto sin compras responde `204 No Content`.


### Verificación automática en GitHub Actions

El workflow **Django API CI** está disponible en la pestaña Actions. Se activa con nuevos pushes y pull requests hacia Vega-ti3041-es4. También puede ejecutarse manualmente: abre Actions, selecciona Django API CI, pulsa Run workflow y elige la rama Vega-ti3041-es4. La ejecución comprueba dependencias, configuración, migraciones, carga de la fixture y pruebas de Django. La última ejecución aprobada completó 49 pruebas Django y la colección Newman (11 requests, 15 assertions, 0 fallas). Revisa el run y el artefacto JSON para conservar la evidencia.


Ejecución CI aprobada: https://github.com/Vichosurf/Ferreteria-Unidad-2/actions/runs/47433171002
