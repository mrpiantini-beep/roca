# Sitio web ROCA

Sitio estático. Dominio actual: `roca.piantinihost.com` (Dokploy). Destino final: GoDaddy (cPanel).

- `index.html`: página.
- `assets/`: imágenes, fuentes y scripts (nombre = hash del contenido).
- `guias/`: PDFs de guías y publicaciones (`<clave>.pdf` y `<clave>_en.pdf`).
- `ig/` (generada en el servidor): `ig.json` + imágenes de Instagram. La galería está en
  Publicaciones → Videos y podcasts. Sin datos muestra "Síganos en Instagram".

## Instagram: token (una sola vez)
1. La cuenta `jjrocaasociados` debe ser profesional (Empresa o Creador).
2. developers.facebook.com → My Apps → Create App → caso "Manage messaging & content on Instagram".
3. Use cases → Customize → API setup with Instagram business login → Generate access tokens →
   Add account (`jjrocaasociados`) → Generate token. Copiarlo.
4. El token dura 60 días; los scripts lo renuevan solos cada día.

## Opción A: GoDaddy con cPanel
1. Administrador de archivos → subir a `public_html`: `index.html`, `assets/`, `guias/` y
   `cpanel/.htaccess` (como `public_html/.htaccess`).
2. Crear una carpeta FUERA de `public_html`, p. ej. `/home/USUARIO/roca/`, y subir ahí
   `cpanel/ig-sync.php`.
3. En esa carpeta crear `ig_token.txt` con el token (solo el token, sin espacios).
4. cPanel → Cron Jobs → cada hora:
   `7 * * * * /usr/local/bin/php /home/USUARIO/roca/ig-sync.php`
   (USUARIO = usuario de cPanel; la ruta de PHP aparece en la pantalla de Cron Jobs).
5. Probar una vez (cPanel → Terminal): `php /home/USUARIO/roca/ig-sync.php`
   Debe decir `N publicaciones`. Revisar `https://DOMINIO/ig/ig.json`.

Si el sitio no está en `public_html` (dominio adicional), indicar la carpeta en el cron:
`IG_OUT_DIR=/home/USUARIO/carpeta_del_dominio/ig /usr/local/bin/php /home/USUARIO/roca/ig-sync.php`

## Opción B: Dokploy (Docker)
- Build Type `Dockerfile`, Context `.`, puerto `80`.
- Environment: `IG_TOKEN=...`. Volumen montado en `/data`.
- `docker/ig-sync.sh` corre al iniciar y cada hora; nginx sirve `/ig/` desde `/data/ig`.

El sitio anterior está guardado en la rama `backup/roca-v1-2026-12-14`.
