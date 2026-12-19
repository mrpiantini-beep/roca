# Extrae data URIs grandes a archivos en assets/. Uso: extract.py <index.html> <dir_salida>
import sys,os,hashlib,base64
src,out=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
EXT={'image/png':'png','image/jpeg':'jpg','image/webp':'webp','image/svg+xml':'svg','application/pdf':'pdf','font/woff2':'woff2','application/json':'json','image/gif':'gif','font/woff':'woff','font/ttf':'ttf'}
os.makedirs(os.path.join(out,'assets'),exist_ok=True)
parts=[];i=0;n=0;kept=0;saved=0;files=set()
while True:
    j=s.find('data:',i)
    if j<0: break
    k=s.find(';base64,',j,j+60)
    if k<0: parts.append(s[i:j+5]); i=j+5; continue
    e=k+8
    while e<len(s) and (s[e].isalnum() or s[e] in '+/='): e+=1
    mime=s[j+5:k]; b64=s[k+8:e]
    slot_state = s[max(0,j-6):j].endswith('"u":"')
    if len(b64)<4096 or mime not in EXT or slot_state:
        if slot_state: kept+=len(b64)
        parts.append(s[i:e]); i=e; continue
    raw=base64.b64decode(b64)
    name='assets/%s.%s'%(hashlib.sha1(raw).hexdigest()[:16],EXT[mime])
    if name not in files:
        open(os.path.join(out,name),'wb').write(raw); files.add(name)
    parts.append(s[i:j]); parts.append(name); i=e; n+=1; saved+=len(b64)
parts.append(s[i:])
h=''.join(parts)
open(os.path.join(out,'index.html'),'w',encoding='utf-8').write(h)
print(f'reemplazos {n}, archivos {len(files)}, extraido {saved/1e6:.1f} MB, slots conservados {kept/1e6:.2f} MB, index {len(h)/1e6:.2f} MB')
