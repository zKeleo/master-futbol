# ATAQUES inofensivos: dejan una marca (window.MALO, etiquetas <m-N>, pedidos a afuera.test). python3 ataque.py CARPETA [index.html]
import asyncio,json,sys,random,time
from aud_base import *
from rob import CORTO,Rob,PON,P,PS,K,R,di,SAL
X='"><m-1></m-1><img src=x onerror="window.MALO=(window.MALO||0)+1">'
def ensucia(o,f,n=0):
    if isinstance(o,dict):return{k:ensucia(v,f,n+1) if not(isinstance(v,(str,int,float)) and not isinstance(v,bool)) else f(k,v) for k,v in o.items()}
    if isinstance(o,list):return[ensucia(v,f,n+1) if isinstance(v,(dict,list)) else(f('',v) if isinstance(v,str) else v) for v in o]
    return o
NOTOCA={'id','type','tipo','formato','p','v','escudo','club','a','e','k','liga','copa','campeon','descenso','modelo','ritmo','evolucion','sorpresas','es','gid','miPais','baja','etapa'}
def sucio(tx,color=False):
    o=json.loads(tx)
    if color:
        B=';background-image:url(//afuera.test/b);background-image:u\\72l(//afuera.test/c)'
        for t in o['teams'].values():t['c1']='red'+B;t['c2']='blue'+B;t['info']={**(t.get('info') or{}),'est':'x'+B}
        def f(k,v):return v
        return o
    for t in o['teams'].values():t['n']+=X
    for c in o['comps']:
        c['name']+=X
        for e in c.get('etapas') or []:
            for k in('n','titulo'):
                if isinstance(e.get(k),str):e[k]+=X
    o['paises']={k:v+X for k,v in o['paises'].items()};o['pack']['nombre']+=X
    for L in(o.get('jug') or{}).values():
        for j in L[:12]:j[0]+=X
    return o
MIRA="""async()=>{const E=q=>__t(q);S=E('()=>S')();return 1}"""
PASEA="""async()=>{for(const t of['inicio','ligas','copas','palmares','equipos','armado','temporada','mcSem','mcEq','mcMerc','mcCan','mcClub']){ui.tab=t;ui.panel=null;try{render()}catch(e){}await new Promise(r=>setTimeout(r,60));}for(const p of[{t:'equipo',id:Object.keys(S.teams)[0]},{t:'liga',id:S.comps[0].id},{t:'datos'}]){try{ui.panel=p;render()}catch(e){}await new Promise(r=>setTimeout(r,60));}ui.panel=null;ui.tab='inicio';render();await new Promise(r=>setTimeout(r,150));return[window.MALO||0,document.querySelectorAll('m-1').length,(window.M_||[]).length]}"""
async def pega(J,o):
    await J.ev("t=>{window.confirm=()=>true;ui.tab='armado';abrir('datos');}");await J.pg.evaluate("t=>{const a=document.querySelector('#datosTxt');a.value=t;document.querySelector('[data-act=cargar]').click()}",json.dumps(o));await asyncio.sleep(.5)
async def archivo(J,o):
    await J.ev("()=>{window.confirm=()=>true;ui.tab='armado';render()}");await J.pg.set_input_files('#fPartida',files=[{'name':'p.json','mimeType':'application/json','buffer':json.dumps({'formato':'master-futbol-partida','version':1,'partida':o}).encode()}]);await asyncio.sleep(1.2)
# la bajada de la lista vieja: con el motor, porque la pantalla cambió en la v68
BAJA="async id=>{ui.modoOk=true;await bvPreguntar();ui.pq=id;bvBajar();}"
async def codigo(r):
    for via,f in(('pegando el texto',pega),('por archivo',archivo)):
        for n,ls in(('mc',P),)if CORTO else(('sim',PS),('mc',P)):
            J=await r.nuevo(ls,extra=MARCAS);await r.abrio();o=sucio(ls[K]);o['marcaAud']=77;await f(J,o);en=await J.ev('()=>S.marcaAud===77');q=await J.ev(PASEA);di(en and not q[0] and not q[2],f'partida con código {via} ({n})',f'ejecutó {q[0]}, etiquetas {q[2]}, entró={en}');await r.fin()
    J=await r.nuevo(P,extra=MARCAS);await r.abrio();await archivo(J,sucio(P[K],True));J.fuera.clear();q=await J.ev(PASEA);await asyncio.sleep(.5);f=[u for u in J.fuera if 'afuera.test' in u];di(not f,'partida con colores que llaman a otro sitio',f[:3]);await r.fin()
async def red(r):
    # si el sitio de los paquetes (o la conexión) devolviera algo cambiado
    pk=json.load(open(r.pq+'/africa.json'))
    for que in('nombres','colores'):
        o=json.loads(json.dumps(pk))
        for t in o['equipos']:
            if que=='nombres':t['n']+=X
            else:t['c1']='red;background-image:url(//afuera.test/p)'
        if que=='nombres':
            for c in o['competiciones']:c['name']+=X
            o['paises']={k:v+X for k,v in o['paises'].items()}
        J=await r.nuevo({},extra=MARCAS);J.cambia['africa.json']=json.dumps(o);await r.abrio();pg=J.pg
        await pg.evaluate("()=>__t('cargaLista')(true)");await pg.wait_for_timeout(500);await pg.click('[data-act=paNueva]');await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_timeout(900);await J.ev(BAJA,'africa')
        for _ in range(60):
            await asyncio.sleep(.5);e=await J.ev("()=>[!S.sinElegir,ui.bv&&ui.bv.fase]")
            if e[0] or e[1]=='error':break
        if not e[0]:di(e[1]=='error','paquete de la red cambiado, '+que,'rechazado' if e[1]=='error' else e)
        else:
            await J.ev("()=>{S.miPais=ligas()[0].p;usarMiPais()}");J.fuera.clear();q=await J.ev(PASEA);await asyncio.sleep(.3);di(not q[0] and not q[2] and not J.fuera,'paquete de la red cambiado, '+que,f'entró: ejecutó {q[0]}, etiquetas {q[2]}, afuera {J.fuera[:2]}')
        await r.fin()
    for n,cu in(('lista con código',json.dumps({'paquetes':[{'archivo':'africa.json','nombre':X,'bytes':1e6,'clubes':'9'+X,'paises':3,'muro':[['#fff'+X,'#000','l']]}]})),('lista que es otra página','<html>portal</html>'),*(()if CORTO else(('lista vacía',''),)),('lista rara','{"paquetes":5}'),('sin red',None)):
        J=await r.nuevo({},extra=MARCAS);J.cambia['paquetes.json']=cu;a=await r.abrio()
        await J.pg.evaluate("()=>__t('cargaLista')(true)");await J.pg.wait_for_timeout(500);await J.pg.click('[data-act=paNueva]');await J.pg.click('[data-act=nmModo][data-v=sim]');await J.pg.wait_for_timeout(700);m=await J.pg.evaluate("()=>[window.MALO||0,M_.length,document.querySelectorAll('.bv-pk,.bv button,[data-act^=pk]').length]");di(a and not m[0] and not m[1] and m[2]>0,'paquetes.json: '+n,m);await r.fin()
    if CORTO:return
    for f in('datos26.txt','puestos.txt','jugadas.json','jugadas.js','sonidos/gol.mp3'):
        for n,cu in(('otra página',b'<html><m-1></m-1><script>MALO=1</script></html>'*40),('no está',None)):
            Srv.otra['/'+f]=(200 if cu else 404,'text/html',cu or b'no');J=await r.nuevo(P,extra=MARCAS);a=await r.abrio();await asyncio.sleep(1);
            if 'jugadas' in f:await J.pg.evaluate("()=>1")
            q=await J.ev(PASEA);di(a=='juego' and not q[0] and not q[2] and not J.err,f'{f}: {n}',(a,q,J.err[:2]));await r.fin()
            Srv.otra.clear()
async def lugar(r):
    # el archivo de una partida no puede pisar OTRA de las guardadas
    o=json.loads(PS[K]);o['gid']='p1';g=json.loads(P[K]);g['gid']='p2';J=await r.nuevo({**P,K:json.dumps(g)},{'p1':'LA-DE-P1'});await r.abrio();await archivo(J,o);await J.ev('async()=>{await ptGuardarActual()}');d=await r.db();di(d.get('p1')=='LA-DE-P1','cargar un archivo no pisa otra partida guardada',await J.ev('()=>S.gid'));await r.fin()
async def rompe(r,n=14,sem=5):
    # partidas por archivo con un pedazo roto: o las rechaza, o después de cerrar el juego vuelve a abrir
    R0=random.Random(sem);S0=P[K];CA=[]
    FI=[('comps',[]),('teams',{}),('se.ligas',{}),('se.copas',None),('se.copas',{}),('hist',[None]),('mc',{}),('mj',{}),('mc.dt',None),('mc.on',None),('paises',None),('jug',{}),('config',5),('pack',None),('miPais',{}),('year','x'),('se.fecha','x'),('se.total',1e9),('teams.t1',None),('comps.0',None),('comps.0.teams',None),('comps.0.teams',[]),('mc.club',None),('mc.les',None),('mc.ec',None)]
    for ru,v in FI:
        o=json.loads(S0);q=o;*A,u=ru.split('.')
        try:
            for x in A:q=q[int(x) if isinstance(q,list) else x]
            q[int(u) if isinstance(q,list) else u]=v;CA.append((ru+'='+str(v),o))
        except(KeyError,IndexError,TypeError):pass
    for i in range(n):
        o=json.loads(S0);q=o;ru=[]
        for prof in range(R0.randint(2,6)):
            ks=list(q.keys()) if isinstance(q,dict) else list(range(len(q)))
            if not ks:break
            k=R0.choice(ks);ru.append(str(k));ult=(q,k)
            if isinstance(q[k],(dict,list)) and q[k]:q=q[k]
            else:break
        ult[0][ult[1]]=v=R0.choice([None,{},[],'x',-1,1e9]);CA.append(('.'.join(ru)+'='+str(v),o))
    mal=[];cu=dict(entró=0,rechazó=0)
    for nom,o in CA:
        o['marcaAud']=77;J=await r.nuevo(P);await r.abrio();await archivo(J,o)
        try:cu['entró' if await asyncio.wait_for(J.ev('()=>S&&S.marcaAud===77'),6) else 'rechazó']+=1
        except Exception:J.err.append('colgado')
        try:await asyncio.wait_for(J.pg.reload(),15)
        except Exception:J.err.append('colgado al abrir')
        a=await r.abrio(4)
        if not a:mal.append((nom,J.err[-1:]))
        await r.fin()
    di(not mal,f'archivo roto ({len(CA)} distintos): después vuelve a abrir',f'{cu}; no abre más con {len(mal)}: {mal[:8]}')
async def main(car,html,pt):
    s=sirve(car);r=Rob(car,html);r.pq=busca_paquetes(car);t=time.time()
    async with async_playwright() as p:
        r.b=await p.chromium.launch()
        for n,f in dict(codigo=codigo,lugar=lugar,red=red,rompe=rompe).items():
            if n in pt:
                try:await f(r)
                except Exception as e:di(False,n+' se cortó',repr(e)[:260])
        await r.b.close()
    s.shutdown();s.server_close();print('--',sum(1 for x in R if x[0]),'bien,',sum(1 for x in R if not x[0]),'mal,',round(time.time()-t),'s')
if __name__=='__main__':
    car=sys.argv[1];h=next((x for x in sys.argv[2:] if x.endswith('.html')),car+'/index.html');asyncio.run(main(car,open(h,encoding='utf-8').read(),[x for x in sys.argv[2:] if not x.endswith('.html')] or['codigo','lugar','red','rompe']))
