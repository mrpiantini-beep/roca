# Sitio web JJ Roca & Asociados — reglas para Claude

Este repositorio ES el sitio web en producción. Todo lo que entra en `main` se publica solo
en el servidor (cPanel de GoDaddy) en 1–2 minutos mediante `.github/workflows/deploy-cpanel.yml`.
Escribe siempre al usuario en español, con frases cortas.

## Cómo trabajar
- Trabaja directamente en la rama `main`. Antes de cambiar nada: `git pull origin main`.
- Haz cambios pequeños y un commit por cambio, con un mensaje claro en español que diga
  QUÉ cambió y DÓNDE (ej. "Equipo: actualizar cargo de Ileana Ortega").
- Después del commit, `git push origin main`. Dile al usuario que en 1–2 minutos estará en línea
  y que puede ver el estado en la pestaña Actions de GitHub.
- Si el usuario pide deshacer algo: usa `git revert <commit>` (nunca `reset --hard` ni `push --force`).

## Estructura
- `index.html`: la página completa (plantilla + lógica en `<script type="text/x-dc">`).
  Textos y datos (equipo, áreas, publicaciones, novedades) están en ese archivo.
- `assets/`: imágenes, fuentes y scripts. El nombre es el hash del contenido: si cambias un
  archivo, guárdalo con un nombre NUEVO y actualiza la referencia en `index.html`
  (los navegadores guardan estos archivos un año en caché).
- `guias/`: PDFs (`<clave>.pdf` español, `<clave>_en.pdf` inglés).
- Traducciones al inglés: diccionario en el script de `assets/` que contiene
  `"Asesoría jurídica integral."`. Si agregas textos visibles nuevos, agrega su traducción ahí
  (y renombra el archivo como se indica arriba).
- `cpanel/`: `.htaccess` (se publica en la raíz) e `ig-sync.php` (sincronización de Instagram;
  se instala en el servidor fuera de `public_html`, NO se publica).
- `tools/`: scripts para convertir un HTML completo nuevo (`sh tools/build.sh archivo.html`)
  y `tools/verificar.py`, el freno de seguridad del despliegue.

## Reglas obligatorias
- NO borres secciones, páginas ni archivos sin que el usuario lo confirme explícitamente.
- NO toques `.github/`, `cpanel/`, `tools/` ni este archivo salvo que el usuario lo pida
  expresamente y entienda el efecto.
- NUNCA subas contraseñas, tokens ni datos privados al repositorio.
- NO uses `git push --force`, `git reset --hard` sobre `main` ni borres ramas.
- Antes de cada commit ejecuta `python3 tools/verificar.py .` — si falla, corrige antes de subir.
- Revisa que el cambio se vea bien en móvil (ancho 390 px): el menú hamburguesa y los estilos
  móviles están en `<style id="roca-mobile-fix">` dentro de `index.html`.
- Si una imagen nueva pesa más de 500 KB, optimízala (JPG/WebP, máx. ~1600 px de ancho).
