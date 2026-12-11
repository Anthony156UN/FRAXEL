# FRAXEL V3 — Bloque B

## Qué está listo
- Cotización opcional con selección del servicio, modalidad, nombre, negocio y descripción.
- Preparación local del mensaje; enlaces directos a WhatsApp, Gmail, correo habitual y copia manual.
- Horario de atención tomado del horario comercial anterior: confirmar antes de publicar.
- Tres demos ficticias renovadas; fotos de referencia de Pexels con enlaces de créditos. Las fotos se cargan desde el CDN externo; comprobar disponibilidad y descargar copias optimizadas permitidas antes de publicación.
- Las demos de carta y catálogo tienen cuatro fichas ilustrativas, búsqueda sin distinguir tildes, filtros, limpiar y estado vacío.
- Los enlaces de las demos seleccionan su servicio en la cotización.

## Receptor web: NO ACTIVADO
GitHub Pages no proporciona un backend para procesar formularios. El atributo `data-endpoint=""` de `#quote-form` mantiene oculto el envío directo. No se registra ni envía nada al preparar la consulta.
Para habilitarlo se necesita un servicio HTTPS bajo control del titular, con CORS restringido al origen autorizado, validación de campos y longitudes, límites de frecuencia, protección antispam del lado servidor, política de privacidad y almacenamiento o entrega comprobada. El endpoint debe aceptar JSON con service, payment, name, business, details, reply, consent y website. Responder con HTTP 2xx y JSON { "accepted": true, "reference": "identificador" } solo tras registrar efectivamente la solicitud. No colocar claves privadas en HTML ni JS. Probar errores 4xx, 5xx, desconexión, timeout, duplicados y confirmación antes de activar. Un receptor debe gestionar idempotencia y retención de datos; el honeypot cliente no es protección suficiente.

## Pruebas realizadas
- Sintaxis de los dos nuevos scripts validada.
- Pruebas de lógica mediante DOM simulado: selección desde demo y servicio, generación de WhatsApp/Gmail/mailto, actualización de mensaje, copia, receptor oculto; filtro de categoría, búsqueda sin tildes, estado vacío y limpiar.
- Anclas internas e IDs verificados estáticamente en las cuatro páginas.
- Pendiente: renderizado real, capturas de las demos, descarga local y optimización de fotos, dispositivos reales, conexión y prueba de receptor, revisión de tarifas y alcance. No fusionar con main hasta aprobación.
