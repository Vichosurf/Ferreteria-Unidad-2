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
| 1 | POST /api/token/ con credenciales válidas | 200 | Pendiente ejecución local | Pendiente |
| 2 | GET /api/productos/ sin token | 200 | Pendiente ejecución local | Pendiente |
| 3 | GET /api/productos/1/ con ID existente | 200 | Pendiente ejecución local | Pendiente |
| 4 | GET /api/productos/999999/ inexistente | 404 | Pendiente ejecución local | Pendiente |
| 5 | POST /api/productos/ con JWT y datos válidos | 201 | Pendiente ejecución local | Pendiente |
| 6 | POST /api/productos/ con datos inválidos | 400 | Pendiente ejecución local | Pendiente |
| 7 | PUT /api/productos/{{producto_creado_id}}/ con JWT | 200 | Pendiente ejecución local | Pendiente |
| 8 | PATCH /api/productos/{{producto_creado_id}}/ con JWT | 200 | Pendiente ejecución local | Pendiente |
| 9 | DELETE /api/productos/{{producto_creado_id}}/ con JWT | 204 | Pendiente ejecución local | Pendiente |
| 10 | POST /api/productos/ sin token | 401 | Pendiente ejecución local | Pendiente |
| 11 | POST /api/token/refresh/ con refresh vigente | 200 | Pendiente ejecución local | Pendiente |
| 12 | DELETE de producto con compras asociadas | 409 | Pendiente ejecución local | Pendiente |

## Pruebas automatizadas incluidas

catalogo/test_api.py contiene pruebas para lectura pública, detalle existente e inexistente, obtención y refresco de tokens, revocación del refresh anterior, creación, actualización completa y parcial, eliminación, validaciones 400, protección 401 sin token y conflicto 409 cuando existen compras asociadas.

Ejecutar:

```powershell
python manage.py test catalogo.test_api
python manage.py test catalogo
```

## Observaciones de ejecución

**Estado al preparar esta entrega:** la colección y los casos automatizados están preparados, pero los códigos de la columna Obtenido aún requieren ejecución local en el equipo donde se instalará Django y se levantará el servidor. Deben reemplazarse los estados pendientes por los códigos reales y agregar las observaciones correspondientes antes de presentar la evaluación. No se afirma que estas solicitudes hayan sido ejecutadas en un servidor que no estuvo disponible durante esta preparación.


## Verificación continua (GitHub Actions)

El repositorio incluye el workflow `.github/workflows/django-ci.yml`. Desde GitHub se puede abrir **Actions → Django API CI → Run workflow**, seleccionar `Vega-ti3041-es4` y ejecutar las comprobaciones automatizadas. Registra el enlace y el resultado del run cuando se haya ejecutado. Mientras no exista una ejecución finalizada, no debe marcarse como aprobado.


## Evidencia automatizada Django

En la ejecución de GitHub Actions **#47432620210** (commit `20eb55a`) el job finalizó correctamente. Se instalaron las dependencias, `pip check`, `manage.py check`, la comprobación de migraciones, las migraciones de base de datos y la carga del catálogo finalizaron sin error. La batería ejecutó **49 pruebas Django y obtuvo OK**. Esta ejecución valida el código API y las pruebas automatizadas incorporadas en ese commit.

Registro del run: https://github.com/Vichosurf/Ferreteria-Unidad-2/actions/runs/47432620210

## Evidencia de colección Postman

El workflow ahora ejecuta la colección `coleccion_api.postman_collection.json` con Newman contra un servidor local temporal. Después de la primera ejecución completada de ese nuevo paso, completa la tabla de los 11 requests con los códigos observados y conserva el enlace del run. Hasta que el paso Newman aparezca exitoso, los resultados Postman siguen pendientes aunque las pruebas Django hayan aprobado.
