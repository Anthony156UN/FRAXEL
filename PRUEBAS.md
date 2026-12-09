# Control de calidad local — FRAXEL V2.0

Pruebas Chromium en documento local autocontenido (HTML, CSS, JS e imágenes originales incrustadas para la prueba). La navegación directa localhost/file fue bloqueada por el entorno. Fuentes externas omitidas en las pruebas. No equivale a una prueba de despliegue o a medir conversiones.

| Ancho | Altura anterior | Altura nueva | Reducción | Desbordamiento |
|---:|---:|---:|---:|---|
| 320 px | 10410 px | 5850 px | 43.8 % | No |
| 375 px | 10043 px | 5562 px | 44.6 % | No |
| 390 px | 9968 px | 5411 px | 45.7 % | No |
| 430 px | 9858 px | 5238 px | 46.9 % | No |
| 640 px | 9451 px | 5080 px | 46.2 % | No |
| 768 px | 6875 px | 3841 px | 44.1 % | No |
| 1024 px | 6638 px | 3867 px | 41.7 % | No |
| 1440 px | 6402 px | 4176 px | 34.8 % | No |

Verificados: seis enlaces distintos con mensaje personalizado, tamaño de los botones >= 44 px, burbuja visible y centrada, anclas internas sin destinos faltantes, menú móvil y acordeón, filtros y búsqueda de las demos de carta y catálogo, navegación de demo web, rutas de archivos de la portada y nuevas demos. Sin errores JavaScript de página en estas pruebas.

Pendiente: probar sitio publicado, fuentes remotas, reproducción del video en los equipos del usuario, enlaces externos y envío real de consultas. Las capturas son locales.
