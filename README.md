# Sitio web ROCA

Sitio estático servido con nginx. Dominio: `roca.piantinihost.com`.

- `index.html`: página.
- `assets/`: imágenes, fuentes y scripts extraídos del HTML original (nombre = hash del contenido).
- `guias/`: PDFs de guías y publicaciones (`<clave>.pdf` y `<clave>_en.pdf`).

## Despliegue en Dokploy
- Build Type: `Dockerfile`, Docker File: `Dockerfile`, Context: `.`
- Puerto del contenedor: `80`

El sitio anterior está guardado en la rama `backup/roca-v1-2026-12-14`.
