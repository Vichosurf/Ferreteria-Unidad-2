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


### 6. Implementación de CRUD en la API REST

- **Prompt:** “Revisa el proyecto de Ferretería de la rama Vega-ti3041-es4 y completa los endpoints POST, PUT/PATCH y DELETE del recurso Producto, usando un serializer del modelo y respetando las validaciones existentes.”
- **Resumen de la respuesta:** Se utilizó ModelViewSet para exponer las operaciones CRUD y ModelSerializer para convertir los productos a JSON y validar los datos.
- **Uso y adaptación:** Se mantuvieron los campos y límites establecidos por el modelo Producto. Se agregaron pruebas automatizadas para creación, actualización, eliminación y rechazo de datos inválidos. No se modificó la base de datos ni se agregaron campos nuevos.

### 7. Autenticación JWT y seguridad

- **Prompt:** “Configura SimpleJWT para obtener y refrescar tokens. Mantén públicos los GET y exige un token Bearer válido para POST, PUT, PATCH y DELETE. Recomienda medidas de seguridad y contrástalas con la documentación oficial.”
- **Resumen de la respuesta:** Se propuso usar JWTAuthentication, IsAuthenticated para escritura y AllowAny para lectura. Se configuró una duración breve para el access token, renovación del refresh token y revocación del token anterior. La matriz pública consultada de SimpleJWT no incluye Django 6.1 y DRF 3.18, versiones fijadas en el repositorio; la combinación debe probarse localmente.
- **Uso y adaptación:** Se agregaron las rutas /api/token/ y /api/token/refresh/, la aplicación de lista de revocación y pruebas para los casos autenticados y no autenticados. Las recomendaciones se contrastaron con la documentación oficial de permisos y serializers de DRF y los ajustes de SimpleJWT; sus enlaces y la advertencia de compatibilidad quedaron anotados en el README.

### 8. Colección de pruebas de la API generada con IA

- **Prompt:** “Genera una colección Postman v2.1 para probar http://127.0.0.1:8000/api/productos/ con JWT en /api/token/. Debe incluir: obtención de token, listado, detalle existente, detalle inexistente (404), POST válido, POST inválido (400), PUT, PATCH, DELETE, POST sin token (401) y refresco del token. Usa variables de colección para la URL, credenciales, token y el ID del producto creado. Incluye una prueba automática para el código esperado de cada solicitud.”
- **Resumen de la respuesta:** Se preparó coleccion_api.postman_collection.json con solicitudes ordenadas, variables para guardar los tokens y el ID generado, y aserciones sobre los códigos HTTP.
- **Uso y adaptación:** Se incorporó la colección al repositorio y se creó pruebas_api.md con los pasos de ejecución y una tabla para registrar los códigos realmente obtenidos. La colección todavía debe ejecutarse en el entorno local para completar los resultados; no se inventaron respuestas. La API inicial de la etapa de lectura solo exponía GET; al incorporar la escritura se sustituyó la vista de solo lectura por ModelViewSet. No se registran fallos HTTP iniciales porque las solicitudes no se han ejecutado contra un servidor local.


### 9. Manejo de eliminación protegida

- **Prompt:** “Revisa el DELETE del recurso Producto. El modelo tiene compras asociadas con protección de borrado; evita que esa condición provoque un error 500 y devuelve una respuesta REST entendible, sin eliminar el producto.”
- **Resumen de la respuesta:** Se agregó manejo de `ProtectedError` y una respuesta `409 Conflict` cuando el producto tiene compras relacionadas.
- **Uso y adaptación:** Se conservó el DELETE normal con respuesta `204 No Content` para productos sin compras. Se añadió una prueba automatizada del conflicto y se actualizó README y pruebas_api.md. La prueba está escrita y aún requiere ejecución local.

### 10. Verificación continua de calidad

- **Prompt:** “Agrega un workflow de GitHub Actions para la rama Vega-ti3041-es4 que instale requirements.txt, compruebe Django, verifique migraciones, cargue la fixture y ejecute las pruebas. Permite también iniciarlo manualmente.”
- **Resumen de la respuesta:** Se creó el workflow Django API CI con eventos push, pull request y ejecución manual.
- **Uso y adaptación:** Se mantuvo limitado a la rama del proyecto. La automatización está configurada, pero debe ejecutarse desde la pestaña Actions; no se registra un resultado exitoso hasta que GitHub muestre una ejecución completada.
 

### 11. Ejecución de la colección Postman en integración continua

- **Prompt:** “Integra la colección Postman existente al workflow de GitHub Actions usando Newman. El job debe crear un superusuario temporal, iniciar Django, ejecutar las 11 solicitudes y publicar el resultado JSON como artefacto. No uses credenciales permanentes.”
- **Resumen de la respuesta:** Se añadió la instalación de Newman, la creación de un usuario temporal con variables de entorno, el levantamiento del servidor y la ejecución de la colección con un reporte JSON. La primera ejecución detectó que las solicitudes no tenían URL y que algunos scripts declaraban variables const repetidas; se corrigieron las URL de los 11 requests, se utilizaron variables var y se cambiaron las aserciones a comparaciones directas de pm.response.code.
- **Uso y adaptación:** El usuario y la contraseña de CI se definen solo dentro del job, no se guardan en el repositorio ni se reutilizan en la instalación local. La segunda ejecución debe revisarse en Actions; no se anticipan sus resultados hasta que termine.
 
## Parte 2: Explicación personal del proceso

Usé la IA como apoyo para revisar y completar el proyecto de catálogo de Ferretería.
Primero trabajé sobre el repositorio que ya tenía creado y mantuve la rama Vega-ti3041-es4.
Revisé la pauta de la Evaluación Sumativa 4 y la escala para identificar las evidencias que debía preparar.
Comprobé que el proyecto ya tenía Django REST Framework, el serializer y los endpoints GET de productos.
Después utilicé la IA para implementar las operaciones de creación, actualización y eliminación.
Revisé que las validaciones siguieran los límites de precio, stock y categorías definidos en el modelo.
También incorporé autenticación JWT para separar la lectura pública de la escritura protegida.
Para las recomendaciones de seguridad consulté la documentación de Django REST Framework y SimpleJWT.
La IA me ayudó a preparar una colección Postman con los casos exigidos por la evaluación.
Adapté las solicitudes para que usaran variables y guardaran los tokens y el ID del producto creado.
Preparé pruebas automatizadas para la lectura, el CRUD, los errores y la autenticación.
En la revisión detecté que un producto con compras asociadas no debía eliminarse; agregué una respuesta 409 para evitar un error interno.
También agregué una verificación continua en GitHub Actions para instalar dependencias, migrar y ejecutar los tests.
La primera versión de la API solo permitía GET; se amplió a CRUD y luego se protegió la escritura con JWT.
No registré resultados de ejecución local durante esta preparación, por lo que no inventé pruebas fallidas ni aprobadas.
Debo ejecutar Postman y la batería de Django en mi equipo, guardar los códigos obtenidos y adaptar este texto a mi experiencia real.
Aprendí que la IA sirve como copiloto, pero tengo que revisar el código, entender los permisos y comprobar las respuestas.
