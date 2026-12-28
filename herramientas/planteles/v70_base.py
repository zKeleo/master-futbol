import asyncio,json,subprocess,sys,time
from playwright.async_api import async_playwright
J='/home/claude/trofeos/juego'
async def corre(modo,cuerpo,W=844,H=390,partida=None,dsf=1):
    srv=subprocess.Popen([sys.executable,'-m','http.server','8784','-d',J],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);err=[]
    html=open(J+'/index.html').read().replace('let grande=false;','window.__t=c=>eval(c);let grande=false;')
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch();c=await b.new_context(viewport={'width':W,'height':H},service_workers='block',device_scale_factor=dsf);pg=await c.new_page();pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:m.type=='error' and err.append(m.text));pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
            async def idx(r):await r.fulfill(body=html,content_type='text/html')
            await pg.route('**/index.html',idx);
            async def raw(r):
                import os
                f='/home/claude/master-futbol-paquetes/'+r.request.url.split('?')[0].rsplit('/',1)[1]
                await (r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/plain'}) if os.path.exists(f) else r.abort())
            await pg.route('**raw.githubusercontent.com/**',raw);await asyncio.sleep(.6);await pg.goto('http://localhost:8784/sw.js')
            L=partida if partida is not None else json.load(open(f'/home/claude/cuelgue/salida/partida-{modo}.json')) if modo else {}
            await pg.evaluate("L=>{for(const k in L)localStorage.setItem(k,L[k])}",L);await pg.goto('http://localhost:8784/index.html');await pg.wait_for_timeout(2600)
            ev=lambda q,*a:pg.evaluate('q=>__t(q)()',q)
            await cuerpo(pg,ev);await b.close()
    finally:srv.terminate();srv.wait()
    print('errores',len(err),err[:5]);return err
