# FRAXEL V3 — Contacto y ejemplos

## Implementado
- Seis servicios con WhatsApp y Gmail directos. Preparar una consulta es opcional.
- Contacto directo antes del preparador en el orden del documento, también en móvil.
- Preparador local: servicio, modalidad y campos opcionales. El mensaje se puede editar; WhatsApp, Gmail, correo habitual y copia usan esa edición.
- Copia manual seleccionando texto si el navegador deniega el portapapeles.
- Tres ejemplos ficticios interactivos con fotografías locales WebP y créditos en img/demos/creditos.json. La portada usa capturas reales, no clientes inventados.
- Etiquetas de la carta corregidas para corresponder a sus fotos (entrada, hamburguesa y pasta). Precios de las demos son ficticios; no son tarifas FRAXEL.
- Horario conservado, pendiente de reconfirmación comercial.

## Decisión del 11 de diciembre de 2026
La recepción directa desde la web, el almacenamiento y el seguimiento de cotizaciones se posponen junto con el panel administrativo. NO bloquean V3. Se retiró #quote-web, data-endpoint y el código fetch inactivo: no hay receptor, claves ni botones de envío web. Las pruebas verifican su ausencia.

Abrir una aplicación pasa el mensaje al proveedor; el cliente debe revisarlo y enviarlo allí. No se afirma recepción. No se enviaron mensajes reales durante QA. Sin JavaScript siguen disponibles WhatsApp, Gmail y mailto, y el contenido de los ejemplos.

## Validación
Consultar AUDITORIA-V3.md y PENDIENTES-V3.md para resultados y límites. El QA sigue separado de Pages; main no se modifica sin autorización.
