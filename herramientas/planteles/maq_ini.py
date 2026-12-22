# Dibujos para el lienzo: carga nueva, inicio con configuración y perfil, y esas dos pantallas. Usa la página real como base.
import re,base64,sys
I='/home/claude/img/';M='/home/claude/marca/'
b64=lambda f:'data:image/webp;base64,'+base64.b64encode(open(M+f,'rb').read()).decode()
ico=lambda d,t=22:f'<svg width="{t}" height="{t}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
CONF=ico('<path d="M10.19 5.24L10.33 2.55L13.67 2.55L13.81 5.24L15.50 5.94L17.51 4.14L19.86 6.49L18.06 8.50L18.76 10.19L21.45 10.33L21.45 13.67L18.76 13.81L18.06 15.50L19.86 17.51L17.51 19.86L15.50 18.06L13.81 18.76L13.67 21.45L10.33 21.45L10.19 18.76L8.50 18.06L6.49 19.86L4.14 17.51L5.94 15.50L5.24 13.81L2.55 13.67L2.55 10.33L5.24 10.19L5.94 8.50L4.14 6.49L6.49 4.14L8.50 5.94z"/><circle cx="12" cy="12" r="3"/>',24)
COPA='<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5c0 3 1.300 4.500 3.200 4.800M16 6h3c0 3-1.300 4.500-3.200 4.800"/><path d="M12 13v4M8.500 20h7M10 17h4v3h-4z"/>'
VOLV=ico('<path d="M15 5l-7 7 7 7"/>')
esc=lambda t,k='a':f'<svg width="{t}" height="{round(t*54/46)}" viewBox="0 0 46 54" aria-hidden="true"><clipPath id="pf{k}"><path d="M3 5C10 5 17 4 23 1c6 3 13 4 20 4v22c0 13-9 21-20 26C12 48 3 40 3 27z"/></clipPath><g clip-path="url(#pf{k})"><rect width="46" height="54" fill="#F2F4F8"/><path d="M0 6L10 0 46 40 40 50z" fill="#4FB3F0"/></g><path d="M3 5C10 5 17 4 23 1c6 3 13 4 20 4v22c0 13-9 21-20 26C12 48 3 40 3 27z" fill="none" stroke="#F2F4F8" stroke-width="2.400"/></svg>'
CSS='''.it{position:absolute;z-index:2;left:max(18px,env(safe-area-inset-left));right:max(18px,env(safe-area-inset-right));top:max(14px,env(safe-area-inset-top));display:flex;justify-content:space-between;pointer-events:none}
.ih{box-sizing:border-box;position:relative;isolation:isolate;pointer-events:auto;display:flex;align-items:center;height:44px;border:0;padding:0;background:none;color:var(--texto);cursor:pointer}.ih::before{content:"";position:absolute;inset:0;z-index:-1;transform:skewX(-14deg);border-radius:7px;border:1.5px solid var(--marca);background:linear-gradient(rgba(35,54,100,.9) 50%,rgba(22,36,70,.9) 50%)}
.ih.cf{width:54px;justify-content:center;margin-left:6px}.ih.pf{gap:10px;padding:0 16px 0 18px;margin-right:6px;text-align:right}.ih.pf b{display:block;font:700 18px/1 var(--tit)}.ih.pf small{display:block;margin-top:3px;font-size:12px;line-height:1;color:var(--texto2)}
@media(min-width:1000px) and (min-height:600px){.it{top:24px;left:28px;right:28px}.ih{height:56px}.ih.cf{width:68px}.ih.pf b{font-size:23px}.ih.pf small{font-size:14px}}
.p2{display:grid;gap:12px;margin:auto 0;width:100%;max-width:1080px;min-height:0}.p2>section{background:rgba(23,37,72,.97);border-radius:18px;padding:14px 18px;min-width:0}
.pfg{grid-template-columns:232px minmax(0,1fr)}.pfy{display:flex;flex-direction:column;align-items:center;text-align:center}.pfy>b{font:800 26px/1.05 var(--tit);margin-top:8px}.pfy>p{margin:2px 0 0;font-size:13px;color:var(--texto2)}.pfy .lk{min-height:40px;border:0;background:none;color:var(--texto);font-size:13.5px;text-decoration:underline;text-underline-offset:3px}
.bg{box-sizing:border-box;width:100%;min-height:46px;margin-top:auto;border-radius:12px;border:1.5px solid var(--texto);background:none;color:var(--texto);font:700 17px/1 var(--tit);display:flex;align-items:center;justify-content:center;gap:9px}
.pn{display:grid;grid-template-columns:repeat(4,auto);justify-content:space-between;gap:8px;padding-bottom:12px;border-bottom:1px solid var(--linea)}.pn b{display:block;font:800 34px/1 var(--tit);font-variant-numeric:tabular-nums}.pn span{font-size:13px;color:var(--texto2)}
.pc{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:22px;padding-top:12px}.pc h2{margin:0 0 6px;font:700 17px/1.1 var(--tit)}.pc h2::after{display:none}.tr{display:flex;align-items:center;gap:9px;min-height:30px;font-size:14px}.tr svg{color:#F2C230;flex:none}.tr b{margin-left:auto;font:800 20px/1 var(--tit)}.pc p{margin:0 0 10px;font-size:14px;line-height:1.4}.pc p small{display:block;font-size:13px;color:var(--texto2)}
.md{display:flex;gap:5px;margin-top:3px}.md i{width:19px;height:19px;border-radius:50%;box-sizing:border-box;border:1.5px solid var(--marca)}.md i.si{background:#F2C230;border-color:#F7D259}
.cfg{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr)}.cfg h2{margin:0 0 4px;font:700 18px/1.1 var(--tit)}.cfg h2::after{display:none}.cr2{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:50px;border-top:1px solid var(--linea);font-size:14.5px}.cr2 small{display:block;font-size:12.5px;color:var(--texto2);margin-top:1px}.cr2 .b2{flex:none;min-height:40px;padding:0 14px;border-radius:99px;border:1px solid var(--marca);background:var(--panel2);color:var(--texto);font-size:13.5px;font-weight:600}
.cr2.col{flex-direction:column;align-items:stretch;gap:7px;padding:9px 0 11px}.sg{display:grid;grid-template-columns:repeat(3,1fr);background:var(--fondo);border-radius:99px;padding:3px}.sg button{min-height:38px;border:0;border-radius:99px;background:none;color:var(--texto2);font-size:13px;font-weight:600}.sg .on{background:var(--texto);color:var(--fondo)}
.sw{flex:none;width:48px;height:28px;border-radius:99px;background:var(--texto);position:relative}.sw::after{content:"";position:absolute;right:3px;top:3px;width:22px;height:22px;border-radius:50%;background:var(--fondo)}
.cgx{position:absolute;inset:0;z-index:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3.500vh}.cgx img{height:72vh;width:auto;display:block}.cgb{position:relative;width:min(300px,40vw);height:16px;transform:skewX(-14deg);border-radius:5px;border:1.5px solid #EEFFC0;background:rgba(14,26,54,.85);overflow:hidden}.cgb i{position:absolute;inset:2px auto 2px 2px;width:64%;border-radius:2px;background:linear-gradient(#D3F768 50%,#B9E63C 50%)}
@media(min-width:1000px) and (min-height:600px){.cgx img{height:60vh}.cgb{width:420px;height:22px}}
'''
TOP=f'<div class="it"><button class="ih cf" aria-label="Configuración">{CONF}</button><button class="ih pf"><span><b>Bruno Olivera</b><small>4 títulos</small></span>{esc(27)}</button></div>'
def pag(src,dst,f):
    s=open(I+src+'.html').read().replace('</head>','<style>'+CSS+'</style></head>');s=f(s);open(I+dst+'.html','w').write(s)
def dentro(tit,cuerpo):
    return lambda s:re.sub(r'(<div class="inicio">.*?</svg>)<div class="bv-velo"></div>.*?</main>',lambda m:m[1]+f'<div class="bv-velo"></div><div class="pa"><div class="pa-cab"><button class="casa" aria-label="Volver">{VOLV}</button><h1>{tit}</h1></div>{cuerpo}</div></div></main>',s,count=1,flags=re.S)
for w in('844','1180'):
    pag('n-i'+w,'n-h'+w,lambda s:s.replace('<div class="in-c">',TOP+'<div class="in-c">',1))
    pag('n-i'+w,'n-c'+w,lambda s:re.sub(r'<div class="in-c">.*?</nav></div>',lambda m:f'<div class="cgx"><img src="{b64("escudo.webp")}" alt="Master Fútbol"><div class="cgb"><i></i></div></div>',s,count=1,flags=re.S))
tr=lambda n,k:f'<div class="tr">{ico(COPA,20)}<span>{n}</span><b>{k}</b></div>'
PERF=f'''<div class="p2 pfg"><section class="pfy">{esc(74,'b')}<b>Bruno Olivera</b><p>Técnico desde 2027</p><button class="lk">Cambiar nombre y escudo</button><button class="bg">Entrar con Google Play</button></section>
<section><div class="pn"><div><b>12</b><span>temporadas</span></div><div><b>486</b><span>partidos</span></div><div><b>241</b><span>ganados</span></div><div><b>4</b><span>títulos</span></div></div>
<div class="pc"><div><h2>Tus trofeos</h2>{tr('Primera División de Uruguay',2)}{tr('Copa AUF Uruguay',1)}{tr('Copa Libertadores',1)}</div><div><h2>Tu mejor campaña</h2><p>Campeón de la Libertadores<small>Con Boston River, en 2033</small></p><h2>Retos cumplidos: 3 de 10</h2><div class="md">{'<i class="si"></i>'*3}{'<i></i>'*7}</div></div></div></section></div>'''
CFG='''<div class="p2 cfg"><section><h2>El juego</h2><div class="cr2 col"><span>Cómo aparecen los resultados</span><div class="sg"><button class="on">De a uno</button><button>Tocando</button><button>Todos juntos</button></div></div><div class="cr2"><span>Animaciones</span><i class="sw"></i></div><div class="cr2"><span>Paquetes bajados<small>Sudamérica y Europa, 7,4 MB</small></span><button class="b2">Ver</button></div></section>
<section><h2>Tu cuenta y tus partidas</h2><div class="cr2"><span>Google Play<small>Sin conectar</small></span><button class="b2">Entrar</button></div><div class="cr2"><span>Copia de tus partidas</span><button class="b2">Guardar</button></div><div class="cr2"><span>Recuperar compras</span><button class="b2">Recuperar</button></div><div class="cr2"><span>Créditos y privacidad<small>Versión 26</small></span><button class="b2">Leer</button></div></section></div>'''
pag('n-inm','n-perfil',dentro('Mi perfil',PERF));pag('n-inm','n-config',dentro('Configuración',CFG))
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,w,h in(('c844',844,390),('h844',844,390),('perfil',844,390),('config',844,390),('c1180',1180,820),('h1180',1180,820)):
        s=open(I+f'n-{k}.html').read();s=re.sub(r'url\("?(fuentes/[^)"]+)"?\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open('/home/claude/master-futbol/'+m.group(1),'rb').read()).decode()+')',s)
        g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1.5);g.set_content(s);g.wait_for_timeout(400);g.screenshot(path=I+f'n-{k}.png');g.close()
R=Image.new('RGB',(2552,1190+850))
for n,(k,x,y) in enumerate((('c844',0,0),('h844',1286,0),('perfil',0,605),('config',1286,605))):R.paste(Image.open(I+f'n-{k}.png').convert('RGB'),(x,y))
for k,x in(('c1180',0),('h1180',1286)):R.paste(Image.open(I+f'n-{k}.png').convert('RGB').resize((1200,834)),(x,1206))
R.save(I+'maqi.png')
