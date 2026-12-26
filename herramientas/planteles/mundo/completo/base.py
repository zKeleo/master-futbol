import asyncio,json,sys,subprocess,time,os
from playwright.async_api import async_playwright
AQ='/home/claude/mundo-completo/';J=AQ+'foto/juego/';D=AQ+'foto/paquetes/'
RAW='https://raw.githubusercontent.com/zKeleo/master-futbol-paquetes/main/';U='http://localhost:8771/index.html'
SEM="let __s=1;const __m=()=>{__s=(__s+0x6D2B79F5)|0;let t=Math.imul(__s^__s>>>15,1|__s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};window.__sem=n=>{__s=n;Math.random=__m;};"
class Srv:
    def __enter__(s): s.p=subprocess.Popen([sys.executable,'-m','http.server','8771','--directory',J],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1);return s
    def __exit__(s,*a): s.p.terminate();s.p.wait()
async def pagina(b,red=True,vp=(844,390)):
    c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},service_workers='block',accept_downloads=True);pg=await c.new_page()
    pg.err=[];pg.pide=[];pg.dial=[]
    pg.on('pageerror',lambda e:pg.err.append(str(e)))
    async def di(d): pg.dial.append(d.message);await d.accept()
    pg.on('dialog',lambda d:asyncio.ensure_future(di(d)))
    await pg.add_init_script(SEM)
    async def idx(r): await r.fulfill(body=open(J+'index.html').read().replace('let grande=false;','window.__t=c=>eval(c);let grande=false;',1),content_type='text/html')
    await pg.route('**/index.html',idx)
    async def ruta(r):
        n=r.request.url.split('/')[-1].split('?')[0];pg.pide.append(n)
        if red: await r.fulfill(body=open(D+n,'rb').read(),headers={'access-control-allow-origin':'*'})
        else: await r.abort()
    await pg.route(RAW+'**',ruta)
    pg.ev=lambda q:pg.evaluate('q=>__t(q)()',q)
    return pg
