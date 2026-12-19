# PDFs de ROCA_PDF -> guias/, openPdf por URL, scripts inline grandes -> assets/*.js
import sys,os,re,base64,hashlib
W=sys.argv[1]; p=os.path.join(W,'index.html'); s=open(p,encoding='utf-8').read()
os.makedirs(f'{W}/guias',exist_ok=True)
m=re.search(r'<script>(window\.ROCA_PDF=window\.ROCA_PDF\|\|\{\};.*?)</script>',s,re.S); js=m.group(1)
d=dict(re.findall(r'ROCA_PDF\.([a-z_]+)="([^"]+)"',js))
for k,v in d.items(): open(f'{W}/guias/{k}.pdf','wb').write(base64.b64decode(v))
for k,src in re.findall(r'ROCA_PDF\.([a-z_]+)=window\.ROCA_PDF\.([a-z_]+);',js): open(f'{W}/guias/{k}.pdf','wb').write(base64.b64decode(d[src]))
s=s.replace(m.group(0),'')
old="""      const d = window.ROCA_PDF && g.key && (en ? window.ROCA_PDF[g.key + '_en'] : window.ROCA_PDF[g.key]);
      const fname = en && g.fileEn ? g.fileEn : g.file;
      if (d) { const bin = atob(d); const u = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i); blob = new Blob([u], { type: 'application/pdf' }); }
      else if (en) { throw 0; } else { const r = await fetch(g.pdf); if (!r.ok) throw 0; blob = new Blob([await r.blob()], { type: 'application/pdf' }); }"""
new="""      const fname = en && g.fileEn ? g.fileEn : g.file;
      const src = g.key ? 'guias/' + g.key + (en ? '_en' : '') + '.pdf' : g.pdf;
      if (!download) { const ok = await fetch(src, { method: 'HEAD' }); if (!ok.ok) throw 0; if (w) w.location.href = src; else window.open(src, '_blank'); return; }
      const r = await fetch(src); if (!r.ok) throw 0; blob = new Blob([await r.blob()], { type: 'application/pdf' });"""
assert s.count(old)==1; s=s.replace(old,new)
# enlaces pdf: apuntar a guias/<key>.pdf y borrar duplicados en assets
for key,path in re.findall(r"key: '([a-z_]+)', pdf: '(assets/[0-9a-f]+\.pdf)'",s):
    s=s.replace(f"key: '{key}', pdf: '{path}'",f"key: '{key}', pdf: 'guias/{key}.pdf'")
    if path not in s and os.path.exists(f'{W}/{path}'): os.remove(f'{W}/{path}')
# scripts inline grandes sin atributos -> archivos externos (mismo orden, síncronos)
moved=0
def rep(m):
    global moved
    body=m.group(1)
    if len(body)<20000: return m.group(0)
    name='assets/%s.js'%hashlib.sha1(body.encode()).hexdigest()[:16]
    open(f'{W}/{name}','w',encoding='utf-8').write(body); moved+=1
    return f'<script src="{name}"></script>'
s=re.sub(r'<script>(.*?)</script>',rep,s,flags=re.S)
open(p,'w',encoding='utf-8').write(s)
print('pdfs',sorted(os.listdir(f'{W}/guias')),'scripts externos',moved,'index',round(len(s)/1e6,2),'MB')
