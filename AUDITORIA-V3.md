# Auditoría FRAXEL V3 — 11 de diciembre de 2026

## Base y límites
Base revisada: 41b23924d8442f2eaf6c1194ca008a871899dfc4, rama v3-bloque-a. Main al inicio: f34a7bee15edd5a38b3973ed6b8b65f526bffb20. PR #1 en borrador. Sin publicación, sin envíos reales, sin precios nuevos ni cambio de nombre.

## Correcciones
Contacto directo antes del preparador; textos honestos sobre transferencia al proveedor; mensaje editable sincronizado con los tres enlaces; receptor web retirado; WhatsApp flotante oculto al llegar a contacto; carta ficticia con nombres coherentes con fotografías locales. Conservados mascota, videos, contacto, CSS consolidado y capturas auténticas.

## Pruebas y reproducibilidad
- Local: Chromium headless mediante @sparticuz/chromium; 44/44 comprobaciones funcionales y de disposición tras corregir la simulación del portapapeles en la prueba.
- Ocho anchos: 320, 360, 390, 430, 768, 1024, 1366 y 1920; cuatro páginas. Sin scroll horizontal detectado ni errores JS. Fotos locales comprobadas.
- Axe-core 4.14.1: cuatro páginas a 390 y 1366, tags WCAG 2 A/AA, 2.1 A/AA y 2.2 AA; cero infracciones automáticas en ocho análisis. Hay comprobaciones manuales que axe no resuelve.
- Inspección visual de capturas de las cuatro páginas y del contacto móvil; corregida correspondencia de fotos de carta. No equivale a teléfonos físicos.
- QA por defecto: `python tools/qa_v3.py`, Chromium y WebKit, 84 comprobaciones esperadas. Variante local: `QA_ENGINES=chromium CHROMIUM_PATH=/ruta/chromium python tools/qa_v3.py`.
- Axe: instalar axe-core@4.14.1; `python tools/audit_v3.py`. AXE_PATH y CHROMIUM_PATH permiten dependencias externas locales. Resultados/capturas en qa-resultados; se adjuntan como artefacto de Actions, no como recursos públicos.
- QA usa recursos locales y bloquea externos: no certifica disponibilidad de Google Fonts, redes, Gmail ni WhatsApp. No se descargaron otra vez las fotografías.

## Automatizaciones
QA tiene contents:read y solo corre en v3-bloque-a o por ejecución manual. Se añadió axe sin permisos de escritura. prepare-v3-assets no cambia ni se ejecuta. pages.yml publica por push a main; no se ha invocado. No se fusiona el PR.

## Salida pendiente
Ver PENDIENTES-V3.md: decisiones comerciales y nombre, horario, revisión de dispositivos/canales reales y compradores (o piloto autorizado), aprobación final. La recepción web y el panel NO bloquean el lanzamiento.

## Rendimiento local medido
Lighthouse 13.8.0, portada en servidor HTTP local Python, Chromium headless, 11/12/2026. Configuración móvil predeterminada con throttling simulado; escritorio con desktop-config oficial. Los JSON registran fetchTime, navegador, métricas y configuración completa.

| Perfil | Rendimiento | Accesibilidad | Buenas prácticas | SEO |
|---|---:|---:|---:|---:|
| Móvil | 100 | 100 | 100 | 100 |
| Escritorio | 100 | 100 | 100 | 100 |

Las primeras mediciones detectaron Google Fonts inaccesible y nombres accesibles distintos del texto visible; se corrigieron. Outfit y DM Sans pasan a WOFF2 variables locales, con licencias SIL en fonts/. No se cambia la identidad. Las puntuaciones corresponden al laboratorio local, no a datos de usuarios ni al sitio público. Caché/compresión del servidor local difieren de GitHub Pages. Las demos llevan noindex deliberadamente.

Reproducir: instalar lighthouse@13.8.0 y ejecutar `node tools/lighthouse_v3.mjs`; también se ejecuta en QA sin publicar. Informes JSON y capturas quedan en el artefacto de Actions. Una puntuación máxima no elimina la revisión manual ni los pendientes físicos/comerciales.
