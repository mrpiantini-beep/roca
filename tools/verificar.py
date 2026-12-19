# Freno de seguridad antes de publicar: si algo falla, el despliegue se detiene.
# Uso: python3 tools/verificar.py <carpeta_del_sitio>
import sys,os,re
D=sys.argv[1] if len(sys.argv)>1 else '.'
errores=[]
p=os.path.join(D,'index.html')
if not os.path.isfile(p): errores.append('Falta index.html')
else:
    s=open(p,encoding='utf-8',errors='replace').read()
    if len(s)<50_000: errores.append(f'index.html demasiado pequeño ({len(s)} bytes): ¿se borró contenido?')
    for clave in ['JJ Roca','<x-dc','Nuestro Equipo','Contacto','roca-mobile-fix']:
        if clave not in s: errores.append(f'index.html no contiene "{clave}"')
    if '</html>' not in s: errores.append('index.html está cortado (falta </html>)')
    refs=set(re.findall(r'(?:assets|guias)/[A-Za-z0-9_.-]+\.[a-z0-9]+',s))
    faltan=[r for r in sorted(refs) if not os.path.isfile(os.path.join(D,r))]
    if faltan: errores.append('Archivos referenciados que no existen: '+', '.join(faltan[:15]))
    print(f'index.html {len(s)/1e6:.2f} MB, {len(refs)} archivos referenciados')
if errores:
    print('NO SE PUBLICA:'); [print(' -',e) for e in errores]; sys.exit(1)
print('Verificación correcta')
