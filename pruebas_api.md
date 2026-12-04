# Pruebas de la API REST - Evaluación Sumativa 4

**Proyecto:** Catálogo Online - Ferretería  
**Base URL:** http://127.0.0.1:8000  
**Colección:** coleccion_api.postman_collection.json  
**Rama:** Vega-ti3041-es4

## Preparación

1. Instalar dependencias con python -m pip install -r requirements.txt.
2. Ejecutar python manage.py migrate.
3. Cargar los 40 productos con python manage.py loaddata productos.
4. Crear un usuario administrador con python manage.py createsuperuser.
5. Levantar el servidor con python manage.py runserver.
6. Importar la colección Postman y completar username, password y producto_id_existente.
7. Ejecutar las solicitudes en el orden definido.

## Casos cubiertos y registro de resultados

La columna Obtenido debe completarse después de ejecutar cada solicitud contra el servidor local. No se consignan códigos como obtenidos sin haber ejecutado la solicitud.

| N.º | Solicitud | Esperado | Obtenido | Estado |
|---:|---|---:|---|---|
| 1 | POST /api/token/ con credenciales válidas | 200 | 200 OK | Aprobado - Newman |
| 2 | GET /api/productos/ sin token | 200 | 200 OK | Aprobado - Newman |
| 3 | GET /api/productos/1/ con ID existente | 200 | 200 OK | Aprobado - Newman |
| 4 | GET /api/productos/999999/ inexistente | 404 | 404 Not Found | Aprobado - Newman |
| 5 | POST /api/productos/ con JWT y datos válidos | 201 | 201 Created | Aprobado - Newman |
| 6 | POST /api/productos/ con datos inválidos | 400 | 400 Bad Request | Aprobado - Newman |
| 7 | PUT /api/productos/41/ con JWT | 200 | 200 OK | Aprobado - Newman |
| 8 | PATCH /api/productos/41/ con JWT | 200 | 200 OK | Aprobado - Newman |
| 9 | DELETE /api/productos/41/ con JWT | 204 | 204 No Content | Aprobado - Newman |
| 10 | POST /api/productos/ sin token | 401 | 401 Unauthorized | Aprobado - Newman |
| 11 | POST /api/token/refresh/ con refresh vigente | 200 | 200 OK | Aprobado - Newman |
| 12 | DELETE de producto con compras asociadas | 409 | 409 Conflict | Aprobado - Django APITestCase |

## Pruebas automatizadas incluidas

catalogo/test_api.py contiene pruebas para lectura pública, detalle existente e inexistente, obtención y refresco de tokens, revocación del refresh anterior, creación, actualización completa y parcial, eliminación, validaciones 400, protección 401 sin token y conflicto 409 cuando existen compras asociadas.

Ejecutar:

```powershell
python manage.py test catalogo.test_api
python manage.py test catalogo
```

## Observaciones de ejecución

**Resultado de ejecución verificado:** GitHub Actions ejecutó la batería Django y la colección Postman con Newman contra un servidor Django temporal levantado desde esta rama. La batería Django informó `Ran 49 tests ... OK`. Newman ejecutó 11 requests, 11 scripts y 15 assertions; obtuvo 0 requests fallidos y 0 assertions fallidas. El usuario de prueba fue temporal y se creó dentro del job CI. La tabla consigna los códigos observados en el log del run. Para la evidencia de evaluación, el estudiante también puede repetir la colección desde su instalación local y comparar los resultados.


## Verificación continua (GitHub Actions)

El repositorio incluye el workflow `.github/workflows/django-ci.yml`. Desde GitHub se puede abrir **Actions → Django API CI → Run workflow**, seleccionar `Vega-ti3041-es4` y ejecutar las comprobaciones automatizadas. Registra el enlace y el resultado del run cuando se haya ejecutado. Mientras no exista una ejecución finalizada, no debe marcarse como aprobado.


## Evidencia automatizada Django

En la ejecución de GitHub Actions **#47433171002** (commit `9b248f5`) el job finalizó correctamente. Se instalaron las dependencias, `pip check`, `manage.py check`, la comprobación de migraciones, las migraciones de base de datos y la carga del catálogo finalizaron sin error. La batería ejecutó **49 pruebas Django y obtuvo OK**.

Registro del run: https://github.com/Vichosurf/Ferreteria-Unidad-2/actions/runs/47433171002

## Evidencia de colección Postman

El workflow ejecutó la colección `coleccion_api.postman_collection.json` con Newman contra un servidor Django temporal. La primera ejecución detectó dos defectos en la colección (URL ausentes y scripts con declaraciones const repetidas); se corrigieron las 11 URL y los scripts de prueba. La segunda ejecución finalizó con 11 requests, 15 assertions y 0 fallas. Los códigos reales están consignados en la tabla.
