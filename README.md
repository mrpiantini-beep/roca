# Sitio web JJ Roca & Asociados

Sitio estático publicado en cPanel (GoDaddy). Cada cambio en `main` se publica solo
(GitHub Actions → FTPS → `public_html`). Reglas de edición con Claude: ver `CLAUDE.md`.

- `index.html`, `assets/`, `guias/`: el sitio.
- `cpanel/.htaccess`: se publica como `public_html/.htaccess`.
- `cpanel/ig-sync.php`: sincronización de Instagram (Cron Job, fuera de `public_html`).
- `tools/build.sh`: convierte un HTML completo nuevo en el sitio optimizado.
- `tools/verificar.py`: freno de seguridad; si falla, no se publica.

## Configuración única
1. cPanel → Cuentas FTP → crear `deploy@DOMINIO` con directorio `public_html`.
2. GitHub → Settings → Secrets and variables → Actions → secrets:
   `FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD`.
   (Si el servidor no acepta FTPS: variable `FTP_PROTOCOL` = `ftp`.)
3. Primera publicación: Actions → "Publicar en cPanel" → Run workflow.

## Instagram (cPanel)
1. Subir `cpanel/ig-sync.php` a `/home/USUARIO/roca/` (fuera de `public_html`).
2. Crear `/home/USUARIO/roca/ig_token.txt` con el token de Instagram.
3. Cron Jobs, cada hora: `7 * * * * /usr/local/bin/php /home/USUARIO/roca/ig-sync.php`
4. Probar: `php /home/USUARIO/roca/ig-sync.php` y abrir `https://DOMINIO/ig/ig.json`.

Token: developers.facebook.com → app con caso "Manage messaging & content on Instagram" →
API setup with Instagram business login → Add account → Generate token.

## Si algo sale mal
- Volver atrás: GitHub → commit → Revert (o `git revert <commit>`). Se republica solo.
- Si falla una publicación, se abre un Issue en el repo y el sitio en línea no cambia.
- Sitio anterior (versión Dokploy): rama `backup/roca-v1-2026-12-14`.
