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
- [ ] Verificar todas las fotos externas, sus créditos y correspondencia; descargar y comprimir copias autorizadas localmente.
- [ ] Generar capturas auténticas de las tres demos y sustituir las vistas ilustrativas de portada.
- [ ] Revisar visualmente la nueva hoja única de CSS; las hojas anteriores se conservan como respaldo, no se cargan en index.
- [ ] Ejecutar QA de navegador: Chromium y WebKit; 320, 360, 390, 430, 768, 1024, 1366, 1920 px; zoom al 200%, teclado, contraste completo, conexiones lentas.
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
