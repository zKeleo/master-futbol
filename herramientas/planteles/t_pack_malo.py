# Un paquete con código escondido en cada campo: ¿se ejecuta algo en el juego? Local, contra la copia del repo.
import sys,asyncio,json,copy;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
async def m():
    F=sys.argv[1]
    async with async_playwright() as p:
        b,pg,err=await B.abre(p,844,390);html=open(F).read()
        async def idx(r): await r.fulfill(body=html.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
        await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.reload();await pg.wait_for_selector('.in-bt')
        ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
        pk=json.load(open('/home/claude/mundo-completo/mundo-completo.json'))
        base={k:pk[k] for k in pk if k!='extra'}
        PX='"><img src=x onerror="window.MALO=(window.MALO||[]).concat(\'%s\')">'
        def pone(o,cam,k):
            v=o.get(k)
            if isinstance(v,str): o[k]=v+PX%cam;return True
        campos=[('pack',k) for k in base if isinstance(base[k],str) and k!='formato']
        e0=base['equipos'][0];campos+=[('equipo',k) for k in e0 if isinstance(e0[k],str)]+[('equipo','escudo'),('equipo','c1')]
        cs=next(k for k in ('competiciones','torneos','comps') if k in base);campos+=[('comp',k) for k in base[cs][0] if isinstance(base[cs][0][k],str)];campos+=[('pais','n')]
        print('campos',len(campos))
        for t,k in campos:
            q=dict(base)
            if t=='pack':q[k]=str(q[k])+PX%k
            elif t=='equipo':q['equipos']=[dict(x) for x in base['equipos']];[x.__setitem__(k,(str(x.get(k) or ('data:image/png;base64,AAAA' if k=='escudo' else '#ff0000')))+PX%k) for x in q['equipos'][:400]]
            elif t=='comp':q[cs]=[dict(x) for x in base[cs]];[x.__setitem__(k,str(x.get(k))+PX%k) for x in q[cs]]
            else:q['paises']={a:n+PX%'pais' for a,n in base['paises'].items()}
            r=await ev("async pk=>{window.MALO=null;let er=[];window.confirm=()=>true;const g0=S;await cargarPack(async()=>pk);if(S===g0)er=[(ui.packMsg||{}).t||'no entró'];if(er.length)return['rechazado',er[0].slice(0,90)];S.sinElegir=false;for(const t of['ligas','copas','palmares','equipos','armado','temporada','inicio']){ui.tab=t;try{render()}catch(e){}await new Promise(r=>setTimeout(r,120));}try{const id=Object.keys(S.teams)[0];ui.panel={t:'equipo',id};render()}catch(e){}await new Promise(r=>setTimeout(r,150));return['aplicado',window.MALO]}",q)
            print(t,k,r,flush=True)
        tx=json.dumps(base).replace('"t1"',json.dumps('t1'+PX%'idtodo'))
        r=await ev("async pk=>{window.MALO=null;const g0=S;await cargarPack(async()=>pk);if(S===g0)return['no entró',(ui.packMsg||{}).t];S.sinElegir=false;for(const t of['ligas','copas','equipos','temporada','inicio']){ui.tab=t;try{render()}catch(e){}await new Promise(r=>setTimeout(r,150));}return['aplicado',window.MALO]}",json.loads(tx));print('id en todos lados',r)
        r=await ev("async pk=>{const g0=S;await cargarPack(async()=>pk);return[S!==g0,Object.keys(S.teams).length,S.comps.length,Object.keys(ESC).length,Object.values(S.jug||{}).flat().length,JSON.stringify(S).includes('<'),JSON.stringify(segLimpia(S)).length===JSON.stringify(S).length]}",base);print('sano',r)
        print('errores',err[:4]);await b.close()
asyncio.run(m())
