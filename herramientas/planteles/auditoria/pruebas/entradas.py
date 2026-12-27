# RECORRIDO: ensucia los textos de la partida y los campos con marcas, camina todas las pantallas y anota dónde una marca se volvió HTML.
# python3 entradas.py CARPETA MODO(sim|mc|mj|nueva) SEGUNDOS [semilla] [limpio]
import asyncio,sys,json,re;from aud_base import *
async def corre(car,modo,seg,sem=7,sucio=True,tienda=True,html=None,W=844,H=390,pq='sudamerica'):
    s=sirve(car)
    async with async_playwright() as p:
        # la partida ya jugada (genera.py) se pone en su lugar: no depende de cómo sea la pantalla de empezar. 'nueva' arranca de cero, en los paquetes y el creador
        J=Juego(car,html,W=W,H=H);J.b=await p.chromium.launch();J.c=await J.b.new_context(viewport={'width':W,'height':H},service_workers='block',bypass_csp=True);cu=engancha(J.html)
        await J.c.route(lambda u:not u.startswith(f'http://127.0.0.1:{PUERTO}/') and not u.startswith(('data:','blob:')),J._fuera);await J.c.route(re.compile(r'^http://127\.0\.0\.1:%d/(index\.html)?(\?.*)?$'%PUERTO),lambda r:r.fulfill(body=cu,content_type='text/html; charset=utf-8'))
        pg=J.pg=await J.c.new_page();pg.on('pageerror',lambda e:J.err.append((str(e)+' @ '+' < '.join(re.findall(r'at (?:async )?(\w+)',e.stack or '')[:6]))[:260]));await pg.goto(f'http://127.0.0.1:{PUERTO}/manifest.webmanifest')
        if modo!='nueva':await pg.evaluate("L=>{for(const k in L)localStorage.setItem(k,L[k])}",json.load(open(os.path.dirname(AQUI)+f'/salida/partida-{modo}.json')))
        await pg.add_init_script(MARCAS);await pg.goto(f'http://127.0.0.1:{PUERTO}/index.html'+('?tienda=prueba' if tienda else ''));await pg.wait_for_selector('#vista [data-act]',timeout=30000);await pg.evaluate("()=>__t('cargaLista')(true)");await pg.wait_for_timeout(600)
        cam={k:i for i,k in enumerate('pfN mjN mcN fuN fuCiu fuIni tNombre lNombre cNombre emN crNom crCN ptNombre eqQ mrcQ crTxt nuevoNom *'.split(),1)}
        marca={k:f'"><m-{i}>' for k,i in cam.items()} if sucio else None
        rec=open(AQUI+'/recorre.js').read().split('\n',1)[1]
        nomb={}
        if sucio:
            # antes de seguir, los textos que vienen en la partida: cada uno con su marca
            nomb=await J.ev("""()=>{let n=100;const D={},p=(o,k,q)=>{if(typeof o[k]==='string'&&o[k]){D[q]=D[q]||n++;o[k]+='"><m-'+D[q]+'>';}};
              for(const t of Object.values(S.teams)){p(t,'n','equipo.n');if(t.info)for(const k in t.info)p(t.info,k,'equipo.info.'+k);}
              for(const c of S.comps){p(c,'name','comp.name');for(const k of['sede','premio','desc','nota'])p(c,k,'comp.'+k);for(const e of c.etapas||[]){p(e,'n','etapa.n');p(e,'titulo','etapa.titulo');if(e.nombres)e.nombres.forEach((_,i)=>p(e.nombres,i,'etapa.nombres'));}if(c.cada)p(c.cada,'n','comp.cada.n');}
              for(const k in S.paises)p(S.paises,k,'pais');for(const c of S.clasicos||[])p(c,2,'clasico');for(const k of['nombre','autor','descripcion'])p(S.pack,k,'pack.'+k);for(const c of S.continentes||[])p(c,0,'continente');
              let q=0;for(const L of Object.values(S.jug||{}))for(const j of L)p(j,0,'jugador');
              usarPaises(S.paises);CLAS_DE=null;PLANT.clear();S.jugN=(S.jugN||0)+1;armarTemporada();render();return D;}""")
        inv={v:k for k,v in {**{'campo '+k:i for k,i in cam.items()},**nomb}.items()}
        total=0;t=seg*1000;paso=8000;k=0
        while total<t:
            try:r=await pg.evaluate('(q)=>('+rec.strip()+')(q)',{'ms':min(paso,t-total),'sem':sem+k,'marca':marca,**({'no':'packArchivo|partidaArchivo|bvCancelar|reset|paBorrar|cfBorra|cfCompras|hastaFin|varias|copiar|cargar|pkArch.*|pkFoto.*|pkBaja.*|pkComp.*'} if modo=='nueva' else {})})
            except Exception as e:J.err.append('se cayó: '+str(e)[:200]);break
            total+=paso;k+=1
            # adelantar el año para llegar a las pantallas de fin de temporada, copas, ofertas…
            await J.ev("""k=>{try{if(!S||S.sinElegir)return;S.config.ritmo='todos';if(k%2===1){let i=0;const g=S.se.total/5;while(!S.se.fin&&i++<g)jugarFecha();ui.rev=null;}ui.panel=null;render();}catch(e){(window.ER_=window.ER_||[]).push('avance '+e+' @ '+(String(e.stack).match(/at (\\w+)/g)||[]).slice(0,7).join(' '))}}""",k)
        M=await pg.evaluate('()=>[M_,V_,window.ER_||[],Object.keys(RC_).length,window.AL_||[]]')
        todas=sorted(set(re.findall(r'\bfunction (v[A-Z]\w*)\([^()]*\)\{',J.html)))
        await J.cierra()
    s.shutdown();s.server_close()
    hall={}
    for n,c in M[0]:hall.setdefault(inv.get(n,'?'+str(n)),[]).append(c)
    return dict(modo=modo,hall=hall,vistas=sorted(M[1]),sin=[v for v in todas if v not in M[1]],err=sorted(set(J.err+M[2])),botones=M[3],fuera=J.fuera,avisos=sorted(set(M[4])))
if __name__=='__main__':
    car,modo,seg=sys.argv[1],sys.argv[2],float(sys.argv[3]);sem=int(sys.argv[4]) if len(sys.argv)>4 else 7
    r=asyncio.run(corre(car,modo,seg,sem,'limpio' not in sys.argv));json.dump(r,open(f'{os.path.dirname(AQUI)}/salida/rec-{modo}-{sem}.json','w'),ensure_ascii=False,indent=1)
    print(modo,'botones',r['botones'],'pantallas',len(r['vistas']),'sin ver',r['sin'])
    for k,v in r['hall'].items():print('  HTML',k,len(v),v[:4])
    print('errores',len(r['err']),r['err'][:12]);print('afuera',r['fuera'][:4],'avisos',r['avisos'][:6])
