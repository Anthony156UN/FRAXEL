# FRAYNOX V4.2 — candidata de desarrollo

Diseño aprobado a partir del prototipo integral. No desplegar todavía. Historial y respaldo: `respaldo-fraxel-v3-antes-fraynox`.

Ejecutar `python -m http.server 8000` desde la raíz. Abrir http://localhost:8000/.

- index.html: contenido comercial, seis servicios, contacto y metodología.
- css/: base, ajedrez y responsive.
- js/: interacciones, cotización, ajedrez y movimiento.
- assets/: manos aprobadas y recursos visuales.
- demos/ejemplos/: cinco ejemplos; rutas históricas conservadas. Demo chifa conservada por compatibilidad.
- legal/: aviso preliminar.
- tools/: QA.

No se implementan panel, portal, pagos ni comprobantes. No se transmiten consultas desde el sitio ni se inventan tarifas. Redes actuales conservadas hasta aprobar migración.

Antes de publicar: validar marca, dominio/hosting, privacidad, metadatos/social card, QR final, pruebas con dispositivos físicos y compradores. Retirar noindex y bloqueo robots únicamente con autorización. No fusionar automáticamente.

## V4.2.1
Señalización del servicio seleccionado, enlaces a las cinco demos en servicios y portafolio, navegación sin JS, ajustes de orientación horizontal, reducción de partículas en móvil y pausa fuera de pantalla. Pruebas de contraste/axe y Lighthouse añadidas al flujo de QA. El SEO de laboratorio puede penalizar el noindex deliberado; no retirarlo antes de autorización.

La pausa global detiene la reproducción del tablero; la navegación manual de etapas sigue disponible. Sin JavaScript se mantienen visibles los canales y se solicita indicar manualmente el servicio.
