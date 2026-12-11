# FRAXEL V3 — pendientes y criterios de publicación

## Decisiones comerciales (Anthony)
- [ ] Confirmar precios reales de los seis servicios y modalidades; no publicar tarifas académicas como definitivas.
- [ ] Aprobar alcance, revisiones, soporte, dominio, hosting, renovación y cancelación.
- [ ] Confirmar horario de atención.
- [ ] Elegir nombre derivado de Anthony Frank Ochupe Layme y verificar antecedentes en Indecopi, dominios y redes.
- [ ] Actualizar nombre, logotipo, metadatos, mensajes, redes y dominio solo cuando se apruebe la marca.

## Cotización y datos
- [ ] Seleccionar receptor HTTPS real, con CORS, validación y antispam del lado servidor, idempotencia y política de privacidad.
- [ ] Probar recepción persistente, confirmación, error, duplicados y desconexión; activar envío web solo después.
- [ ] Verificar WhatsApp, Gmail y correo habitual con un mensaje de prueba autorizado. Preparar consulta NO equivale a enviar.

## Recursos y QA
- [x] Descargar, comprimir y verificar carga de 13 fotografías WebP locales con créditos y fuente documentados.
- [ ] Revisar correspondencia definitiva de las fotos ilustrativas con cada ficha comercial.
- [x] Generar tres capturas auténticas y sustituir vistas ilustrativas de portada.
- [x] Revisar capturas generales de PC y móvil de la hoja única de CSS; hojas anteriores conservadas como respaldo.
- [ ] Revisión visual detallada en dispositivos reales, contraste y controles.
- [x] Ejecutar QA de Chromium y WebKit a 320, 360, 390, 430, 768, 1024, 1366 y 1920 px; menú, Escape y foco; cotización y filtros; recursos locales sin red externa.
- [ ] Completar zoom real al 200%, accesibilidad integral y pruebas de conexiones lentas.
- [ ] Probar dispositivos Android/iPhone reales y realizar sesiones de uso con diez compradores reales.
- [ ] Medir Lighthouse y rendimiento real; no presentar una puntuación 10/10 sin evidencia.
- [ ] Verificar metadatos de redes y enlaces externos en el sitio de prueba.
- [ ] Aprobar cambios y fusionar PR #1 solo después de verificar los requisitos de salida.

## Bloque C
- Consolidación de CSS con preservación de la cascada, eliminación de selectores de componentes ausentes y correcciones de foco.
- Navegación activa para secciones de distinta altura; menú con Escape y restauración de foco.
- Video diferido hasta que su sección sea visible, respeto a movimiento reducido.
- Pruebas automatizadas reproducibles en tools/qa_v3.py. Capturas y resultados dependen de ejecutar el script con navegadores instalados.
- Main permanece intacta; ningún despliegue autorizado.

## Primera ejecución de QA
- Run 48720608094: 78/80 aprobadas; dos fallos WebKit al seleccionar servicio desde demos.
- Capturas reales y resultados: https://github.com/Anthony156UN/FRAXEL/actions/runs/48720608094/artifacts/16490506074
- Las cuatro comprobaciones de fotos remotas aprobaron en esta ejecución. Pendiente almacenarlas localmente e integrar capturas reales en portada.
- Se ajustó la prueba para esperar la navegación y verificar el servicio exacto. Revisar el siguiente resultado antes de atribuir el fallo a sincronización o aplicación.

## Validación con recursos locales
- Segunda ejecución: 80/80, run 48721044920, tras corregir sincronización de la prueba WebKit.
- Preparación local inicial: 79/80, desbordamiento detectado en Chromium, demo empresarial a 390 px; no se guardaron los recursos por el fallo.
- Se protegió el reflujo de imágenes y se ajustó la espera de CSS en las pruebas.
- Ejecución de recursos locales: 80/80, run 48722022632. Confirmación: 13 fotos + 3 capturas WebP, 674878 bytes en total. Guardados en el commit 8407453845a3c538f6b000e8c1f2e217e870323d.
- Evidencia: https://github.com/Anthony156UN/FRAXEL/actions/runs/48722022632/artifacts/16489929556
- La rama main permanece intacta. No se ha conectado un receptor ni enviado consultas reales. No equivale a auditoría WCAG completa, Lighthouse ni prueba con compradores físicos.
