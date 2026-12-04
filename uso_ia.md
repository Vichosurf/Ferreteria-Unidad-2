# Documento de uso de IA

## Parte 1: Registro de consultas

### 1. Carro de compras

- **Prompt:** “Agregue un carro de supermercado en el navbar para crear una lista de productos, mostrar el detalle del carro y habilitar el botón Pagar cuando la lista esté lista.”
- **Resumen de la respuesta:** Se creó un carro basado en sesión con agregar, actualizar, quitar, total y pago de demostración. También se agregó el ícono del carro al navbar.
- **Uso y adaptación:** Cambié el flujo para que el catálogo agregara productos al carro en vez de comprar inmediatamente. Conservé la compra directa anterior para no romper funcionalidades existentes y agregué pruebas del nuevo flujo.

### 2. Reserva y devolución de stock

- **Prompt:** “Cuando agregue una unidad al carro debe restarse del stock y, si quito el producto o reduzco la cantidad, debe volver al stock original.”
- **Resumen de la respuesta:** La reserva se descuenta al agregar, se devuelve al quitar o reducir y el pago no vuelve a descontar las unidades.
- **Uso y adaptación:** Revisé una primera condición de stock que podía contar dos veces las unidades ya reservadas y la corregí para comparar solo contra el stock restante. Agregué transacciones y pruebas para agregar, quitar, pagar y devolver stock.

### 3. Tema visual para administradores

- **Prompt:** “Cuando inicie sesión como administrador, cambie el fondo a cyan y use azul oscuro en footer, navbar y botones, mezclado con morado oscuro.”
- **Resumen de la respuesta:** Se agregó una clase visual para usuarios administradores con fondo cyan, navbar y footer en degradado azul oscuro–morado, y botones con la misma combinación.
- **Uso y adaptación:** Apliqué el tema únicamente cuando `user.is_staff` está autenticado y verifiqué en las pruebas que la plantilla incluya la clase `tema-administrador`.

### 4. Reemplazo del logo

- **Prompt:** “Reemplace la imagen naranja con la letra F por la imagen proporcionada y use un fondo celeste.”
- **Resumen de la respuesta:** Se agregó la imagen del logo a los archivos estáticos y se reemplazó la F del navbar y del footer.
- **Uso y adaptación:** Ajusté el tamaño, el recorte y el fondo celeste con CSS para que el logo se vea correctamente en ambas ubicaciones. No cambié el contenido de los productos ni la estructura de la navegación.

### 5. Productos guardados, notificaciones e historial

- **Prompt:** “Agregue productos guardados en el navbar, cambie avisos por notificaciones con un ícono, deje avisos en el footer y muestre el historial de compras como tarjetas.”
- **Resumen de la respuesta:** Se agregó el guardado de productos por usuario, una vista para consultarlos y quitarlos, el acceso visual a notificaciones, avisos en el footer y tarjetas para cada compra del historial.
- **Uso y adaptación:** Revisé el modelo existente de avisos, agregué el modelo `ProductoGuardado` con restricción para evitar duplicados, incorporé migración y probé los flujos de guardar, quitar, notificar y mostrar compras.

### 6. Revisión e implementación de la API REST

- **Prompt técnico reconstruido (no es cita literal):** “Inspecciona el modelo `Producto` existente. Expón sus campos mediante un `ModelSerializer` y agrega el recurso a la API usando un `ModelViewSet` y un router de DRF. Conserva las validaciones del modelo y permite listar, consultar, crear, actualizar y eliminar productos con respuestas JSON.”
- **Resumen de la respuesta:** DRF usa el serializer para representar y validar los campos del producto, y el `ModelViewSet` proporciona las operaciones CRUD. El router registra las rutas de listado y detalle bajo `/api/productos/`.
- **Uso y adaptación:** Se reutilizó `Producto`, sin crear tablas para la API. El serializer publica `id`, `nombre`, `categoria`, `precio` y `stock`, deja el ID como solo lectura y limpia/rechaza nombres vacíos. Se verificaron respuestas 200, 201, 204, 400 y 404.

### 7. Seguridad de JWT y validación de documentación

- **Prompt técnico reconstruido (no es cita literal):** “Configura SimpleJWT para emitir access y refresh tokens. Deja GET/HEAD/OPTIONS públicos y exige autenticación para los demás métodos del recurso. Configura expiración breve, rotación y blacklist del refresh; usa las respuestas de error de DRF y contrasta los ajustes con la documentación oficial.”
- **Resumen de la respuesta:** Se añadieron los endpoints de obtención y renovación de tokens. Los permisos distinguen métodos seguros de escritura; SimpleJWT maneja expiración, renovación y revocación del refresh anterior.
- **Uso y adaptación:** `ProductoViewSet.get_permissions()` asigna `AllowAny` a `SAFE_METHODS` y `IsAuthenticated` al resto. En la versión publicada, el access dura 15 minutos y el refresh un día; la rotación y blacklist están habilitadas. Se verificaron 401 para credenciales/token inválidos y 400 para datos inválidos. Los ajustes se contrastaron con la documentación de [permisos DRF](https://www.django-rest-framework.org/api-guide/permissions/) y [SimpleJWT](https://django-rest-framework-simplejwt.readthedocs.io/en/latest/settings.html); no se registraron credenciales ni tokens.
- **Revisión de compatibilidad:** Se contrastaron las versiones fijadas con la [tabla de soporte de Django](https://www.djangoproject.com/download/), los [requisitos publicados de DRF 3.18.3](https://pypi.org/project/djangorestframework/3.18.3/) y los [clasificadores de SimpleJWT 5.5.1 en PyPI](https://pypi.org/project/djangorestframework-simplejwt/5.5.1/). Se cambió Django a 5.2.20 LTS; se mantuvieron DRF 3.18.3 y SimpleJWT 5.5.1. PyPI incluye Django 5.2 para ambos paquetes, aunque la página de requisitos de ReadTheDocs de SimpleJWT todavía no lo enumera. Se declaró esta diferencia en README y se verificó la instalación, `check`, el estado de migraciones y las pruebas.

### 8. Colección de solicitudes para probar la API

- **Prompt técnico reconstruido (no es cita literal):** “Genera una colección Postman v2.1 para el CRUD de productos con JWT. Añade requests de listado, detalle existente/no existente, token, refresh, POST válido/inválido, PUT, PATCH, DELETE y POST sin token. Usa variables para la URL, credenciales, access/refresh y el ID del producto de prueba; valida el estado HTTP esperado.”
- **Resumen de la respuesta:** La colección organiza las solicitudes y usa variables para encadenar la autenticación y las operaciones sobre el producto recién creado.
- **Uso y adaptación:** Se guardó como `coleccion_api.postman_collection.json`. Para la evidencia ejecutada se preparó también una secuencia `curl.exe` en `pruebas_api.md`. Las operaciones de actualización y borrado apuntan al ID retornado por el POST de prueba, no a un producto existente.

### 9. Ejecución y corrección de las pruebas HTTP

- **Prompt técnico reconstruido (no es cita literal):** “Ejecuta la colección HTTP contra el servidor Django. Para cada request compara el estado esperado con el real y registra ambos. Si falla la conexión o una solicitud, comprueba el servidor y los datos de prueba, corrige el procedimiento y vuelve a correr la colección.”
- **Resumen de la respuesta:** La primera ejecución no conectó porque `runserver` estaba apagado. Tras iniciarlo, la secuencia completa pasó. En una prueba anterior se detectó que dos servidores podían responder en el mismo puerto; se aisló la verificación de la versión publicada en el puerto 8001.
- **Uso y adaptación:** Se ejecutaron 12 requests y se obtuvieron, en orden, 200, 200, 404, 401, 200, 200, 201, 400, 200, 200, 204 y 401. Se usaron un usuario y un producto temporales, que se eliminaron al finalizar. Las 12 pruebas de API aprobaron; la suite completa dio 46 pruebas en la copia publicada y 47 en una ejecución local posterior. Tras fijar Django 5.2.20, se repitieron `check`, la comprobación de migraciones, la suite completa y las 12 solicitudes HTTP: no hubo errores ni cambios de migración; las 46 pruebas y las 12 solicitudes aprobaron. Los resultados quedaron en `pruebas_api.md`.

### 10. Ajuste final de la trazabilidad Git

- **Prompt (reconstruido a partir de la solicitud):** “Actualiza la rama `Vega-ti3041-es4`, conserva los cinco commits de etapa que aparecen en la pauta y evita dejar un commit adicional separado para la documentación de pruebas.”
- **Resumen de la respuesta:** Se comprobó el historial remoto y se integraron los cambios documentales de las pruebas en el commit existente `entrega-final`, evitando crear un sexto commit para la ES4.
- **Uso y adaptación:** Se verificó que los cinco commits de esta evaluación fueran `etapa-0-drf`, `etapa-1-lectura`, `etapa-2-escritura`, `etapa-3-jwt` y `entrega-final`. La rama conserva además los commits anteriores de ES3 como historia base. Los cambios locales ajenos a la entrega no se incluyeron.

## Parte 2: Explicación del proceso

Para la ES4 trabajé sobre el catálogo de ferretería y el modelo `Producto` que ya tenía el proyecto.
Primero revisé cómo exponer sus campos en JSON sin duplicar el modelo ni perder sus validaciones.
El serializer usa `ModelSerializer` y el `ModelViewSet` conecta las operaciones CRUD con las rutas del router.
Con eso, el listado y el detalle quedaron disponibles por GET, y los cambios se hacen con POST, PUT, PATCH y DELETE.
Después configuré JWT para separar la lectura pública de las operaciones que modifican productos.
Los métodos seguros usan permiso público y las escrituras requieren un usuario autenticado.
También quedaron las rutas para obtener tokens y renovar el access token.
Contrasté expiración, rotación y blacklist con la documentación de SimpleJWT.
La colección Postman guarda variables para los tokens y para el ID del producto creado.
Además preparé comandos curl para ver directamente el estado HTTP de cada caso.
Al principio las pruebas no conectaron porque el servidor estaba apagado, así que lo inicié y repetí la secuencia.
Para PUT, PATCH y DELETE usé un producto temporal en vez de modificar artículos del catálogo.
Los doce requests terminaron con los códigos esperados y luego limpié los datos temporales.
También corrí las pruebas automatizadas: 46 en la copia publicada y 47 en la ejecución local posterior.
Al final revisé el historial y dejé la documentación dentro de `entrega-final`, no en un sexto commit de la ES4.
La IA me ayudó con la estructura y las pruebas; la validación la hice ejecutando los requests y los tests.
Antes de entregar, debo poder explicar cómo el permiso JWT protege las escrituras y cómo se serializa un producto.
