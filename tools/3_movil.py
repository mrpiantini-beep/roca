# Encabezado móvil: menú hamburguesa (<=900px), Buscar solo icono y sin sello 25 años (<=600px),
# y textos a ancho completo. Uso: 3_movil.py <dir_sitio>
import sys,os
p=os.path.join(sys.argv[1],'index.html'); s=open(p,encoding='utf-8').read()
if 'roca-mobile-fix' in s: sys.exit('ya aplicado')
assert s.count('</head>')==1
css='''<style id="roca-mobile-fix">
@media (max-width: 900px){
  [style*="max-width: min("],[style*="max-width:min("]{max-width:100% !important}
  header nav{flex:0 0 42px !important;order:5;width:42px;height:40px;overflow:visible !important;cursor:pointer;
    border:1px solid rgba(0,0,0,.3);
    background:linear-gradient(#333,#333) center calc(50% - 6px)/18px 2px no-repeat,
               linear-gradient(#333,#333) center/18px 2px no-repeat,
               linear-gradient(#333,#333) center calc(50% + 6px)/18px 2px no-repeat}
  header nav > div{display:none !important}
  html.roca-menu header nav{background:linear-gradient(45deg,transparent 45%,#333 45%,#333 55%,transparent 55%) center/18px 18px no-repeat,
               linear-gradient(-45deg,transparent 45%,#333 45%,#333 55%,transparent 55%) center/18px 18px no-repeat}
  html.roca-menu header nav > div{display:flex !important;flex-direction:column;flex-wrap:nowrap !important;gap:0 !important;position:absolute;top:100%;left:0;right:0;
    margin:0 !important;padding:8px 20px 20px;background:#fff;border-top:1px solid #E0E0E0;
    font-size:13px !important;white-space:normal !important;z-index:30;box-shadow:0 20px 40px rgba(0,0,0,.18)}
  html.roca-menu header nav > div > a{padding:14px 0 !important;border-bottom:1px solid #EDEDED !important;text-align:left}
  header nav + button{margin-left:auto !important}
}
@media (max-width: 600px){
  header div > span:has(> img){display:none !important}
  header nav + button{font-size:0 !important;letter-spacing:0 !important;padding:12px 13px !important;gap:0 !important}
  header nav + button + a{padding:11px 12px !important}
}
</style>'''
js='''<script id="roca-mobile-menu">
(function(){
  function onClick(e){
    var h=document.documentElement, nav=e.target.closest&&e.target.closest('header nav');
    if(!nav){h.classList.remove('roca-menu');return;}
    if(window.innerWidth>900)return;
    if(e.target.closest('a')){h.classList.remove('roca-menu');return;}
    e.preventDefault();h.classList.toggle('roca-menu');
  }
  function bind(){var h=document.documentElement;if(h&&h.getAttribute('data-roca-menu')!=='1'){h.setAttribute('data-roca-menu','1');document.addEventListener('click',onClick);}}
  bind();setInterval(bind,500);
  window.addEventListener('resize',function(){if(window.innerWidth>900)document.documentElement.classList.remove('roca-menu');});
})();
</script>'''
open(p,'w',encoding='utf-8').write(s.replace('</head>',css+js+'</head>',1)); print('movil ok')
