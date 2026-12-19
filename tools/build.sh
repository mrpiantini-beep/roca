#!/bin/sh
# Convierte el HTML completo (todo incrustado) en el sitio optimizado del repo.
# Uso: sh tools/build.sh /ruta/al/index-completo.html
set -eu
SRC=$1; ROOT=$(cd "$(dirname "$0")/.." && pwd); TMP=$(mktemp -d)
python3 -I "$ROOT/tools/1_extraer_archivos.py" "$SRC" "$TMP"
python3 -I "$ROOT/tools/2_pdfs_y_scripts.py" "$TMP"
python3 -I "$ROOT/tools/3_movil.py" "$TMP"
python3 -I "$ROOT/tools/4_instagram.py" "$TMP"
rm -rf "$ROOT/assets" "$ROOT/guias"
cp -r "$TMP/assets" "$ROOT/assets"; cp -r "$TMP/guias" "$ROOT/guias"; cp "$TMP/index.html" "$ROOT/index.html"
chmod -R a+rX "$ROOT/index.html" "$ROOT/assets" "$ROOT/guias"
rm -rf "$TMP"; echo "Sitio actualizado. Revisar y hacer commit."
