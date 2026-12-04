# Colección de pruebas de la API

Base URL: `http://127.0.0.1:8000`

Inicia la aplicación con `python manage.py runserver`. Usa un superusuario
local; reemplaza `USUARIO`, `CLAVE`, `ID_EXISTENTE`, `ACCESS`, `REFRESH` e
`ID_NUEVO` por los valores de tus respuestas. No guardes contraseñas ni tokens
reales en el repositorio. Los comandos usan `curl.exe` en PowerShell.

## Requests

### 1. Listar productos — esperado: 200

```powershell
curl.exe -i http://127.0.0.1:8000/api/productos/
```

Toma un `id` del JSON para las pruebas de detalle.

### 2. Ver un producto existente — esperado: 200

```powershell
curl.exe -i http://127.0.0.1:8000/api/productos/ID_EXISTENTE/
```

### 3. Ver un producto inexistente — esperado: 404

```powershell
curl.exe -i http://127.0.0.1:8000/api/productos/999999999/
```

### 4. Intentar crear sin token — esperado: 401

```powershell
curl.exe -i -X POST http://127.0.0.1:8000/api/productos/ -H "Content-Type: application/json" -d '{"nombre":"Producto sin token","categoria":"Herramientas manuales","precio":4990,"stock":8}'
```

### 5. Obtener access y refresh con el superusuario — esperado: 200

```powershell
curl.exe -i -X POST http://127.0.0.1:8000/api/token/ -H "Content-Type: application/json" -d '{"username":"USUARIO","password":"CLAVE"}'
```

Usa los tokens solo localmente. Nunca los agregues al repositorio ni a
capturas compartidas.

### 6. Renovar los tokens — esperado: 200

```powershell
curl.exe -i -X POST http://127.0.0.1:8000/api/token/refresh/ -H "Content-Type: application/json" -d '{"refresh":"REFRESH"}'
```

Guarda el nuevo `access` para las operaciones siguientes. Conserva el
`REFRESH` original para probar su reutilización en la prueba 12; debe quedar
invalidado después de esta solicitud.

### 7. Crear un producto válido autenticado — esperado: 201

```powershell
curl.exe -i -X POST http://127.0.0.1:8000/api/productos/ -H 'Authorization: Bearer ACCESS' -H "Content-Type: application/json" -d '{"nombre":"Producto API de prueba","categoria":"Herramientas manuales","precio":4990,"stock":8}'
```

Guarda el `id` devuelto como `ID_NUEVO`; las solicitudes de actualización y
eliminación deben usar ese producto temporal, no un producto real existente.

### 8. Crear un producto inválido — esperado: 400

```powershell
curl.exe -i -X POST http://127.0.0.1:8000/api/productos/ -H 'Authorization: Bearer ACCESS' -H "Content-Type: application/json" -d '{"nombre":"Producto inválido","categoria":"No existe","precio":0,"stock":8}'
```

### 9. Actualizar con PUT — esperado: 200

```powershell
curl.exe -i -X PUT http://127.0.0.1:8000/api/productos/ID_NUEVO/ -H 'Authorization: Bearer ACCESS' -H "Content-Type: application/json" -d '{"nombre":"Producto API actualizado","categoria":"Herramientas manuales","precio":5990,"stock":7}'
```

### 10. Actualizar con PATCH — esperado: 200

```powershell
curl.exe -i -X PATCH http://127.0.0.1:8000/api/productos/ID_NUEVO/ -H 'Authorization: Bearer ACCESS' -H "Content-Type: application/json" -d '{"stock":6}'
```

### 11. Eliminar el producto temporal — esperado: 204

```powershell
curl.exe -i -X DELETE http://127.0.0.1:8000/api/productos/ID_NUEVO/ -H 'Authorization: Bearer ACCESS'
```

### 12. Intentar reutilizar el refresh anterior — esperado: 401

```powershell
curl.exe -i -X POST http://127.0.0.1:8000/api/token/refresh/ -H "Content-Type: application/json" -d '{"refresh":"REFRESH_ANTERIOR"}'
```

## Ejecución manual registrada

Ejecutado contra la versión de la rama en `http://127.0.0.1:8001` con
`curl.exe` el 8 de diciembre de 2026. Se creó temporalmente un superusuario y
un producto de prueba; ambos se eliminaron al finalizar. Los tokens y
credenciales no se guardaron.

| Prueba | Esperado | Obtenido |
|---|---:|---:|
| GET listado | 200 | 200 |
| GET detalle existente | 200 | 200 |
| GET detalle inexistente | 404 | 404 |
| POST sin token | 401 | 401 |
| POST obtener token | 200 | 200 |
| POST refrescar token | 200 | 200 |
| POST creación válida autenticada | 201 | 201 |
| POST creación inválida autenticada | 400 | 400 |
| PUT actualización autenticada | 200 | 200 |
| PATCH actualización autenticada | 200 | 200 |
| DELETE eliminación autenticada | 204 | 204 |
| Reutilizar refresh anterior | 401 | 401 |

Resultado: **12 de 12 solicitudes coincidieron con el código esperado**.
No fue necesario corregir la API ni los requests.

## Pruebas automatizadas

También se ejecutaron las pruebas Django:

```text
python manage.py test catalogo.test_api
Ran 12 tests
OK

python manage.py test catalogo
Ran 46 tests
OK
```

La colección HTTP se volvió a ejecutar contra esta misma combinación en
`http://127.0.0.1:8002`, con un usuario temporal y un producto temporal que se
eliminaron al terminar. Resultado, en el orden de las solicitudes 1 a 12:

```text
Esperado: 200, 200, 404, 401, 200, 200, 201, 400, 200, 200, 204, 401
Obtenido: 200, 200, 404, 401, 200, 200, 201, 400, 200, 200, 204, 401
Resultado: 12/12 solicitudes coinciden.
```

Las pruebas automatizadas cubren además PUT, PATCH y DELETE sin token (401),
token inválido (401), rechazo de credenciales incorrectas y errores de
validación (400).

### Revalidación de dependencias

El 10 de diciembre de 2026 se volvió a validar la rama con Django 5.2.20,
DRF 3.18.3 y SimpleJWT 5.5.1:

```text
python manage.py check
System check identified no issues (0 silenced).

python manage.py makemigrations --check --dry-run
No changes detected

python manage.py test catalogo
Ran 46 tests
OK
```
