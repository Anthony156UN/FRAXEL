# FRAXEL V2.0 — Optimización comercial

Sitio estático de FRAXEL. Versión basada en `FRAXEL-completo-actualizado(1).zip`.

## Cambios
- Portada breve y servicios inmediatamente después. Seis servicios agrupados en cuatro categorías, con enlace directo de cotización individual por WhatsApp.
- Beneficios resumidos, proceso de tres pasos y condiciones comerciales en las preguntas frecuentes. Sin nuevos precios comerciales.
- Tres demos ficticias interactivas en `demos/ejemplos/`. Se conserva la demo previa de Chifa Fayín sin enlazarla desde la portada.
- Se conserva el video original, logotipo, mascotas, iconos, efectos de iluminación y animaciones. Gallito de contacto apoyado en la tarjeta y burbuja de WhatsApp centrada en PC y móvil.
- Se conservan los destinos originales de WhatsApp y correo; se agregan los enlaces de redes compartidos previamente (verificar antes de publicar).

## Probar localmente
Descomprimir y abrir `FRAXEL/index.html` en un navegador o servir la carpeta con `python -m http.server 8000` y abrir `http://localhost:8000/`.

## Publicar en GitHub
1. Conservar el ZIP original como respaldo.
2. Copiar **el contenido de la carpeta FRAXEL** (no la carpeta exterior) a la raíz del repositorio existente. Conservar `.github/workflows/pages.yml` y `.nojekyll`.
3. Revisar el diff, hacer commit y push a `main`. GitHub Pages debe usar GitHub Actions como fuente.
4. Verificar en Actions la publicación y abrir https://anthony156un.github.io/FRAXEL/ desde móvil y PC.

## Límites
No se ha publicado esta versión. Los precios comerciales, la titularidad del número, los perfiles externos y la entrega real de mensajes no se comprobaron. No se ha añadido carrito, pago ni backend. El formulario anterior que estaba fuera de servicio se retiró del HTML de la portada; sus archivos de origen permanecen en el ZIP de respaldo.
