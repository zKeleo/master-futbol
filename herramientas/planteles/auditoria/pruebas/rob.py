# ROBUSTEZ: partidas dañadas, guardados que fallan, base trabada, dos pestañas, cierre a mitad de guardar.
# python3 rob.py CARPETA [index.html] — cada renglón: BIEN o MAL, qué pasó
import asyncio,json,sys,time,os,signal,tempfile,shutil
from aud_base import *
SAL=os.path.dirname(AQUI)+'/salida/';P=json.load(open(SAL+'partida-mc.json'));PS=json.load(open(SAL+'partida-sim.json'));K='fechaafecha.v1'
PON="""(async L=>{localStorage.clear();for(const k in L.ls)localStorage.setItem(k,L.ls[k]);if(L.db)await new Promise((ok,mal)=>{const r=indexedDB.open('master-futbol-escudos',2);r.onupgradeneeded=()=>{for(const k of['e','partidas','packs'])if(!r.result.objectStoreNames.contains(k))r.result.createObjectStore(k)};r.onsuccess=()=>{const t=r.result.transaction('partidas','readwrite');for(const k in L.db)t.objectStore('partidas').put(L.db[k],k);t.oncomplete=()=>{r.result.close();ok()};t.onerror=mal}});})"""
DB="""(()=>new Promise(ok=>{const r=indexedDB.open('master-futbol-escudos',2);r.onerror=()=>ok({});r.onsuccess=()=>{const d=r.result;if(!d.objectStoreNames.contains('partidas')){d.close();return ok({})}const t=d.transaction('partidas').objectStore('partidas'),o={};t.openCursor().onsuccess=e=>{const c=e.target.result;if(c){o[c.key]=c.value;c.continue()}else{d.close();ok(o)}}}}))()"""
CORTO=os.environ.get('AUD_CORTO')=='1'
R=[]
def di(ok,n,x=''):R.append((ok,n));print("BIEN" if ok else "MAL ",n,"|",str(x)[:900],flush=True)
class Rob:
    def __init__(s,car,html):s.car=car;s.html=html
    async def nuevo(s,ls=None,db=None,extra='',ruta='/index.html'):
        s.J=J=Juego(s.car,s.html);J.b=s.b;J.c=await s.b.new_context(viewport={'width':844,'height':390},service_workers='block');J.err=[]
        await J.c.route(lambda u:not u.startswith(f'http://127.0.0.1:{PUERTO}/') and not u.startswith(('data:','blob:')),J._fuera)
        cu=engancha(s.html);await J.c.route(re.compile(r'^http://127\.0\.0\.1:%d/(index\.html)?(\?.*)?$'%PUERTO),lambda x:x.fulfill(body=cu,content_type='text/html; charset=utf-8'))
        pg=J.pg=await J.c.new_page();pg.on('pageerror',lambda e:J.err.append(str(e)[:160]));J.av=[]
        async def dlg(d):J.av.append(d.message[:140]);await d.accept()
        pg.on('dialog',lambda d:asyncio.ensure_future(dlg(d)))
        await pg.goto(f'http://127.0.0.1:{PUERTO}/manifest.webmanifest');await pg.evaluate(PON+'(%s)'%json.dumps(dict(ls=ls or {},db=db)))
        if extra:await pg.add_init_script(extra)
        await pg.goto(f'http://127.0.0.1:{PUERTO}{ruta}');return J
    async def abrio(s,seg=9):
        # ¿hay algo para tocar? (juego o pantalla de rescate)
        for _ in range(int(seg*5)):
            await asyncio.sleep(.2)
            try:
                r=await asyncio.wait_for(s.J.pg.evaluate("()=>{const v=e=>{const r=e.getBoundingClientRect();return r.width>5&&r.height>5};const q=document.querySelector('#rescate');if(q)return'rescate';return[...document.querySelectorAll('#vista [data-act]')].some(v)&&document.querySelector('#vista').children.length?'juego':''}"),4)
                if r:return r
            except Exception:pass
        return ''
    async def ls(s,k=K):return await s.J.pg.evaluate('k=>localStorage.getItem(k)',k)
    async def db(s):return await s.J.pg.evaluate(DB)
    async def fin(s):await s.J.c.close()
    # el texto original sigue en algún lado
    async def esta(s,tx):
        if await s.ls()==tx:return'en su lugar'
        for k,v in(await s.db()).items():
            if v==tx or isinstance(v,dict) and tx in v.values():return'apartada en '+k
        return''
def quita(tx,f):o=json.loads(tx);f(o);return json.dumps(o,ensure_ascii=False,separators=(',',':'))
async def danadas(r):
    G=P[K];C={'cortada a la mitad':G[:len(G)//2],'vacía':'','no es una partida':'{"v":1}','versión más nueva':G.replace('"v":1','"v":2',1),'sin competiciones':quita(G,lambda o:o.pop('comps')),
     'sin equipos':quita(G,lambda o:o.pop('teams')),'temporada vacía':quita(G,lambda o:o.__setitem__('se',{})),'sin configuración':quita(G,lambda o:o.pop('config')),'sin historia':quita(G,lambda o:o.pop('hist')),
     'club propio que no existe':quita(G,lambda o:o['mc'].__setitem__('club','zz')),'sin planteles':quita(G,lambda o:o.pop('jug')),'una liga con un equipo que no existe':quita(G,lambda o:o['comps'][0]['teams'].append('nadie')),
     'sin paquete':quita(G,lambda o:o.pop('pack')),'sin países':quita(G,lambda o:o.pop('paises')),'nivel que no es número':quita(G,lambda o:[t.__setitem__('lv','x') for t in o['teams'].values()])}
    if CORTO:C={k:C[k] for k in('cortada a la mitad','sin equipos','sin configuración')}
    for n,tx in C.items():
        J=await r.nuevo({**P,K:tx});a=await r.abrio();await asyncio.sleep(.4);e=await r.esta(tx) if tx else 'nada que cuidar'
        # si el juego la abrió bien puede haberla completado: vale si sigue siendo la misma partida
        if a=='juego' and not e:
            q=await r.ls();e='la misma, puesta al día' if q and '"hist":[' in q and len(q)>9e5 and '"club"' in q else ''
        di(bool(a and e),'dañada: '+n,f'abre={a or "NO"} original={e or "SE PERDIÓ"} errores={J.err[:1]}');await r.fin()
async def otras(r):
    # las demás claves con basura: el juego tiene que abrir igual
    for k in('master-futbol.partidas','master-futbol.perfil','master-futbol.ajustes','master-futbol.medallas','master-futbol.lista','master-futbol.compras','master-futbol.compras-prueba'):
        mal=[]
        for v in('null','5','"x"','[null]','{"l":[null]}','{"l":[{}]}','{"lg":[]}','[{}]','{cortado'):
            J=await r.nuevo({**P,k:v,**({'master-futbol.prueba':'1'} if 'compras' in k else {})});a=await r.abrio(3)
            if a!='juego':mal.append((v,(J.err or ['nada en pantalla'])[0][:60]))
            await r.fin()
        di(not mal,'otra clave con basura: '+k,mal)
TRABA="""(()=>{const o=indexedDB.open.bind(indexedDB);indexedDB.open=function(){if(window.TR_)return{};return o(...arguments)};window.TR_=%s})()"""
FALLA="indexedDB.open=function(){throw new DOMException('no','InvalidStateError')};"
CUOTA="""(()=>{const o=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(window.LLENO_&&String(v).length>window.LLENO_)throw new DOMException('x','QuotaExceededError');return o.call(this,k,v)}})()"""
AVZ="()=>{S.config.ritmo='todos';for(let i=0;i<3&&!S.se.fin;i++)jugarFecha(true);if(S.se.fin){nuevaTemporada()}ui.rev=null;S.marcaAud=(S.marcaAud||0)+1;render();guardarYa();return S.marcaAud}"
async def guardar(r):
    # lleno: pasa a la base y se vuelve a abrir
    J=await r.nuevo(P,extra=CUOTA);await r.abrio();await J.pg.evaluate('()=>{LLENO_=5e5}');m=await J.ev(AVZ);await asyncio.sleep(1.5);await J.pg.reload();a=await r.abrio();q=await J.ev('()=>S&&S.marcaAud');di(q==m,'almacenamiento lleno: sigue en la base',f'abre={a} avisos={J.av}');await r.fin()
    J=await r.nuevo(P,extra=CUOTA+';'+FALLA);await r.abrio();await J.pg.evaluate('()=>{LLENO_=5e5}');await J.ev(AVZ);await asyncio.sleep(1.5);x=bool(J.av) or await J.pg.evaluate("()=>!!document.querySelector('#noguarda')");di(x,'lleno y sin base: avisa',J.av)
    v=await r.ls();di(v==P[K] or 'marcaAud' in (v or ''),'lleno y sin base: la última guardada sigue sana');await r.fin()
    if CORTO:
        J=await r.nuevo({**P,K:'{"v":1,"grande":1}'},{'p7':P[K]});a=await r.abrio(14);di(bool(a),'partida grande que ya no está en la base: hay salida',a);await r.fin();return
    J=await r.nuevo(P,extra=CUOTA+';'+TRABA%'false');await r.abrio();await J.pg.evaluate('()=>{LLENO_=5e5;TR_=true}');await J.ev(AVZ);await asyncio.sleep(12);x=bool(J.av);di(x,'lleno y con la base colgada: avisa',J.av);await r.fin()
    J=await r.nuevo(P,extra="(()=>{const o=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(window.NO_)throw new DOMException('x','SecurityError');return o.call(this,k,v)}})()");await r.abrio();await J.pg.evaluate('()=>{NO_=1}');await J.ev(AVZ);await asyncio.sleep(1.5)
    x=bool(J.av);d=await r.db();di(x or 'marcaAud' in str(d.get('actual','')),'el guardado falla por otra cosa (no por lugar): avisa',J.av);await r.fin()
    # partida grande con la base colgada o vacía al abrir
    G={**P,K:'{"v":1,"grande":1}'}
    J=await r.nuevo(G,{'actual':P[K]});a=await r.abrio();di(a=='juego','partida grande: abre',a);await r.fin()
    J=await r.nuevo(G,{'actual':P[K]},extra=TRABA%'true');a=await r.abrio(45);di(bool(a),'partida grande con la base colgada: hay salida',a or 'queda en "Abriendo tu partida" para siempre');await r.fin()
    J=await r.nuevo(G,{'p7':P[K]});a=await r.abrio(14);di(bool(a),'partida grande que ya no está en la base: hay salida',a or 'no abre nunca más');await r.fin()
async def pestanas(r):
    # una pestaña vieja no tiene que pisar lo jugado en la nueva
    J=await r.nuevo(P);await r.abrio();p2=await J.c.new_page();await p2.goto(f'http://127.0.0.1:{PUERTO}/index.html');await asyncio.sleep(3)
    E=lambda pg,q:pg.evaluate('q=>__t(q)()',q)
    for _ in range(3):n=await E(p2,AVZ)
    await asyncio.sleep(.5);await E(J.pg,AVZ);await asyncio.sleep(.6);v=json.loads(await r.ls());v2=v.get('marcaAud');x=await J.pg.evaluate("()=>!!document.querySelector('#otra')");di(v2==n,'dos pestañas: la vieja no pisa a la nueva',f'quedó {v2} de {n}, aviso={x}');await r.fin()
async def corte(r,car,veces=6):
    # se mata el navegador mientras guarda una partida grande. Al volver tiene que abrir entera
    mal=[];Srv.otra['/index.html']=Srv.otra['/']=(200,'text/html; charset=utf-8',engancha(r.html).encode())
    for i in range(veces):
        d=tempfile.mkdtemp(prefix='aud-corte-')
        async with async_playwright() as p:
            c=await p.chromium.launch_persistent_context(d,viewport={'width':844,'height':390},service_workers='block');pg=c.pages[0];await c.route(lambda u:'127.0.0.1' not in u and not u.startswith(('data:','blob:')),lambda x:x.abort())
            await pg.goto(f'http://127.0.0.1:{PUERTO}/manifest.webmanifest');await pg.evaluate(PON+'(%s)'%json.dumps(dict(ls=P,db=None)));await pg.goto(f'http://127.0.0.1:{PUERTO}/index.html');await asyncio.sleep(9 if i<veces else 2)  # Chromium tarda unos segundos en bajar localStorage al disco
            await pg.evaluate("q=>__t(q)()","()=>{const m=%d;let n=0;setInterval(()=>{LIMITE_TXT=m===0?1e5:m===1?1e9:n%%2?1e5:1e9;S.marcaAud=++n;guardarYa()},%d)}"%(i%3,15+i*9+(120 if i%3==2 else 0)));await asyncio.sleep(.7+i*.13+(6 if i%3==2 else 0))
            pid=[int(x) for x in os.listdir('/proc') if x.isdigit() and d.encode() in open(f'/proc/{x}/cmdline','rb').read()] if True else []
            for x in pid:
                try:os.kill(x,signal.SIGKILL)
                except ProcessLookupError:pass
            await asyncio.sleep(.5)
        async with async_playwright() as p:
            c=await p.chromium.launch_persistent_context(d,viewport={'width':844,'height':390},service_workers='block');pg=c.pages[0];await c.route(lambda u:'127.0.0.1' not in u and not u.startswith(('data:','blob:')),lambda x:x.abort());await pg.goto(f'http://127.0.0.1:{PUERTO}/index.html');await asyncio.sleep(3.5)
            try:q=await pg.evaluate("q=>__t(q)()","()=>[S&&S.year,S&&S.hist.length,S&&S.marcaAud,!!(S&&S.sinElegir)]")
            except Exception as e:q=str(e)[:80]
            if not(isinstance(q,list) and q[0]==2028 and q[1]==2 and not q[3]):mal.append((i,q))
            await c.close()
        shutil.rmtree(d,ignore_errors=True)
    Srv.otra.clear();di(not mal,f'cierre de golpe a mitad de guardar ({veces} veces)',mal)
async def main(car,html,partes):
    s=sirve(car);r=Rob(car,html);t=time.time()
    async with async_playwright() as p:
        r.b=await p.chromium.launch()
        for n,f in dict(danadas=danadas,otras=otras,guardar=guardar,pestanas=pestanas).items():
            if n in partes:
                try:await f(r)
                except Exception as e:di(False,n+' se cortó',repr(e)[:200])
        await r.b.close()
    if 'corte' in partes:await corte(r,car)
    s.shutdown();s.server_close();print('--',sum(1 for x in R if x[0]),'bien,',sum(1 for x in R if not x[0]),'mal,',round(time.time()-t),'s');return R
if __name__=='__main__':
    car=sys.argv[1];h=next((x for x in sys.argv[2:] if x.endswith('.html')),car+'/index.html');pt=[x for x in sys.argv[2:] if not x.endswith('.html')] or['danadas','otras','guardar','pestanas','corte']
    asyncio.run(main(car,open(h,encoding='utf-8').read(),pt))
