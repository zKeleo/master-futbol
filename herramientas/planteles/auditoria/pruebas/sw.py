# SERVICE WORKER: actualizar, versión rota y vuelta atrás, copias envenenadas, cachés de otros. python3 sw.py CARPETA [index.html] [sw.js]
import asyncio,sys,re,time
from aud_base import *
from rob import R,di,CORTO
MINI=lambda sw:sw  # se usa la lista completa de archivos, como en la realidad
async def main(car,html,sw):
    s=sirve(car);t0=time.time();V=lambda h,n:re.sub(r'const JUEGO_V=\d+',f'const JUEGO_V={n}',h);W=lambda n:re.sub(r'master-futbol-v\d+',f'master-futbol-v{n}',sw)
    def pon(n,idx=None,sws=None):
        b=(200,'text/html; charset=utf-8',(V(html,n) if idx is None else idx).encode());Srv.otra['/']=Srv.otra['/index.html']=b;Srv.otra['/sw.js']=(200,'text/javascript',(sws or W(n)).encode())
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1','--no-proxy-server'])
        U=f'http://127.0.0.1:{PUERTO}/'
        async def ctx():return await b.new_context(viewport={'width':844,'height':390})
        async def abre(c,seg=3.0 if CORTO else 5.0):
            pg=await c.new_page();v='no abre'
            try:
                await pg.goto(U,timeout=15000);await asyncio.sleep(seg);v=await pg.evaluate("()=>document.querySelector('#rescate')?'rescate':document.querySelector('#vista [data-act]')?JUEGO_V:'no abre'")
            except Exception as e:v='no abre'
            await pg.close();return v
        async def hasta(c,q,n=5):
            L=[]
            for _ in range(n):
                L.append(await abre(c))
                if L[-1]==q:break
            return L
        pon(67);c=await ctx();a=await hasta(c,67);
        pg=await c.new_page();await pg.goto(U);await asyncio.wait_for(pg.evaluate("async()=>{await navigator.serviceWorker.ready}"),20);await pg.evaluate("async()=>{const c=await caches.open('otro-juego-v1');await c.put('/x',new Response('1'))}");await asyncio.sleep(2);await pg.close()
        await c.set_offline(True);x=await abre(c);await c.set_offline(False);di(x==67,'sin internet abre',x)
        pon(68);L=await hasta(c,68);di(L[-1]==68 and len(L)<=2,'actualiza a la versión nueva',f'aperturas: {L}')
        pg=await c.new_page();await pg.goto(U);k=await pg.evaluate('()=>caches.keys()');await pg.close();di('otro-juego-v1' in k,'no borra las copias de otros juegos del mismo sitio',k)
        async def rota(nom,idx=None,sws=None,tope=3,esp=0):
            nonlocal c
            await c.close();c=await ctx();pon(68);await hasta(c,68)
            pon(69,idx,sws);A=[await abre(c),await abre(c)];pon(70);L=await hasta(c,70)
            if L[-1]!=70 and esp:await asyncio.sleep(esp);L+=['(espera %d s)'%esp]+await hasta(c,70)
            di(L[-1]==70 and(len(L)<=tope or bool(esp)),nom,f'con la rota: {A}; después de publicar la vuelta atrás: {L}')
        await rota('versión rota (error en el juego) y vuelta atrás',html.replace('let grande=false;','let grande=(;',1))
        if not CORTO:await rota('versión rota (página vacía) y vuelta atrás','<html></html>')
        if not CORTO:await rota('versión con el sw roto y vuelta atrás',None,W(69).replace("if (e.request.method","e.respondWith(Promise.reject(1));return;if (e.request.method",1),esp=45)
        # un archivo de la lista no está: la nueva no se instala y queda la de antes
        await c.close();c=await ctx();pon(70);await hasta(c,70)
        pon(71);Srv.otra['/per/f3.webp']=(404,'text/plain',b'no');A=[await abre(c),await abre(c)];await c.set_offline(True);x=await abre(c);await c.set_offline(False);del Srv.otra['/per/f3.webp'];di(x!='no abre','falta un archivo al publicar: sigue abriendo',f'{A}, sin internet {x}')
        await c.close();c=await ctx();pon(71);await hasta(c,71)
        # el sitio contesta "todo bien" pero manda otra página (portal de un wifi, error con código 200)
        mal=(200,'text/html; charset=utf-8',b'<html><body><h1>Iniciar sesion en el wifi</h1></body></html>');G=dict(Srv.otra)
        for f in('/','/index.html','/jugadas.json','/datos26.txt','/jugadas.js','/puestos.txt'):Srv.otra[f]=mal
        A=[await abre(c)];await c.set_offline(True);x=await abre(c);y='';pg=await c.new_page()
        try:
            await pg.goto(U);y=await pg.evaluate("async()=>{const o=[];for(const f of['jugadas.json','datos26.txt','jugadas.js','puestos.txt']){const t=await fetch(f).then(r=>r.text(),()=>'');if(t.includes('wifi'))o.push(f)}return o}")
        except Exception as e:y='no abre'
        await pg.close();await c.set_offline(False);di(x==71 and y==[],'respuestas equivocadas con código 200: no pisan la copia buena',f'sin internet después: {x}; archivos pisados: {y}')
        Srv.otra.clear();Srv.otra.update(G);L=await hasta(c,71);di(L[-1]==71 and len(L)<=2,'y se cura solo al volver la conexión',L)
        # la lista de la comunidad: siempre la de internet, nunca una copia
        LI='''async()=>{const u='comunidad.json';let t='';try{t=await fetch(u).then(r=>r.text())}catch(e){t='sin red'}let g=0;for(const k of await caches.keys())if(await(await caches.open(k)).match(u,{ignoreSearch:true}))g++;return[t,g]}'''
        O=[];pg=await c.new_page();await pg.goto(U)
        for x in('uno','dos'):Srv.otra['/comunidad.json']=(200,'application/json',x.encode());O.append(await pg.evaluate(LI))
        await c.set_offline(True);O.append(await pg.evaluate(LI));await c.set_offline(False);di(O==[['uno',0],['dos',0],['sin red',0]],'comunidad.json: siempre fresca y sin copia',O)
        await b.close()
    s.shutdown();s.server_close();print('--',sum(1 for x in R if x[0]),'bien,',sum(1 for x in R if not x[0]),'mal,',round(time.time()-t0),'s')
if __name__=='__main__':
    car=sys.argv[1];h=next((x for x in sys.argv[2:] if x.endswith('.html')),car+'/index.html');w=next((x for x in sys.argv[2:] if x.endswith('.js')),car+'/sw.js');asyncio.run(main(car,open(h,encoding='utf-8').read(),open(w,encoding='utf-8').read()))
