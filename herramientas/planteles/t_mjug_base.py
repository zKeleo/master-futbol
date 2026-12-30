# Base de las pruebas de Mi jugador: abre el juego, elige el modo con toques y deja la pantalla de crear. cuerpo(pg,ev,foto)
import asyncio,sys
from playwright.async_api import async_playwright
RAW='https://raw.githubusercontent.com/zKeleo/master-futbol-paquetes/main/';D='/home/claude/pq/'
# lo que se sale de la pantalla, se corta o se encima
MIRA='''()=>{const o=[],W=innerWidth,H=innerHeight,vis=e=>{const c=getComputedStyle(e);return c.visibility!=='hidden'&&c.display!=='none'&&+c.opacity>0},raiz=document.querySelector('#panel.ab')||document.body,desp=e=>{for(let p=e.parentElement;p;p=p.parentElement){const c=getComputedStyle(p);if(/auto|scroll/.test(c.overflowY+c.overflowX)&&(p.scrollHeight>p.clientHeight+2||p.scrollWidth>p.clientWidth+2)&&!p.matches('.mcw,html,body,#rueda'))return true;}return false;};
const T=[];for(const e of raiz.querySelectorAll('*')){if(!vis(e)||e.closest('svg,defs,#velo,option,select,.estadio,.jg')||(raiz===document.body&&e.closest('#panel'))||e.matches('main,script,style'))continue;const r=e.getBoundingClientRect();if(!r.width||!r.height||desp(e))continue;const q=(e.className+'').slice(0,18)+' "'+(e.textContent||'').trim().slice(0,24)+'"',txt=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
if((txt||e.matches('button,.dot,.cam'))&&(r.right>W+1||r.bottom>H+1||r.left<-1||r.top<-1))o.push('fuera '+q+' '+[r.left,r.top,r.right,r.bottom].map(Math.round));
if(txt){const c=getComputedStyle(e),g=document.createRange();g.selectNodeContents(e);const b=g.getBoundingClientRect();if(!e.matches('em,.pu,.nv,input')){if(c.overflow!=='visible'&&(b.right>r.right+1.5||b.bottom>r.bottom+3))o.push('cortado '+q);let p=e.parentElement;for(let i=0;i<4&&p;i++,p=p.parentElement){const z=getComputedStyle(p),k=p.getBoundingClientRect();if(z.overflow!=='visible'&&!/auto|scroll/.test(z.overflowY)&&(b.right>k.right+1.5||b.left<k.left-1.5||b.bottom>k.bottom+2)){o.push('tapado '+q);break;}}}
T.push([q,b,e]);}}
for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const[a,x,e]=T[i],[b,y,f]=T[j];if(e.contains(f)||f.contains(e)||e.closest('.ju')||f.closest('.ju'))continue;const w=Math.min(x.right,y.right)-Math.max(x.left,y.left),h=Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top);if(w>3&&h>Math.min(x.height,y.height)*.34)o.push('encima '+a+' / '+b);}
return o.slice(0,14)}'''
async def abre(p,W,H,archivo=None):
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.5,service_workers='block');pg=await c.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:err.append('consola: '+m.text) if m.type=='error' and 'favicon' not in m.text and 'Failed to load' not in m.text else None);pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
    async def idx(r): await r.fulfill(body=open('/home/claude/master-futbol/index.html').read().replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
    await pg.route('**/index.html',idx)
    async def ruta(r):
        try: await r.fulfill(body=open(D+r.request.url.split('/')[-1].split('?')[0],'rb').read(),headers={'access-control-allow-origin':'*'})
        except FileNotFoundError: await r.abort()
    await pg.route(RAW+'**',ruta);await pg.goto('http://localhost:8765/index.html');await pg.wait_for_selector('.in-bt');return b,pg,err
def corre(cuerpo,W=844,H=390,pq='sudamerica'):
    async def main():
        async with async_playwright() as p:
            b,pg,err=await abre(p,W,H);ev=lambda q:pg.evaluate('q=>__t(q)()',q)
            async def foto(n,mira=True):
                await pg.wait_for_timeout(300);await pg.screenshot(path=f'/home/claude/ref/mjug-{n}{"" if W==844 else "-"+str(W)}.png')
                if mira:
                    x=await pg.evaluate(MIRA)
                    if x: print('  MIRAR',n,x)
            await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await foto('0modo');await pg.click('[data-act=nmModo][data-v=mj]')
            await pg.wait_for_selector('[data-act=pkJugar]');await pg.click('[data-act=pkJugar]');await pg.wait_for_selector('.mj-cr',timeout=60000) # desde la v68 se arranca con el mundo inventado
            try: await cuerpo(pg,ev,foto)
            finally:
                print('errores',err[:6]);await b.close()
    asyncio.run(main())
