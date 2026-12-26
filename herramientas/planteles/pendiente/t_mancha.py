# ¿Qué textos de la partida llegan a la pantalla sin pasar por esc()? Se ensucia TODO texto de la partida con una etiqueta y se recorren las pantallas de los tres modos.
from base import *
MODOS=sys.argv[2].split(',') if len(sys.argv)>2 else ['sim','mc','mj']
HTML=sys.argv[1] if len(sys.argv)>1 else J+'index.html'
MANCHA=r'''()=>{
 // ids y claves del motor: no se tocan. Lo demás que parezca texto, sí
 const ids=new Set([...Object.keys(S.teams),...S.comps.map(c=>c.id),...Object.keys(PAISES)]);let n=0;
 const M=k=>'\'"><b class="MALO" data-f="'+k+'">x</b>';
 const T=(o,k)=>{o[k]=o[k]+M(String(k));n++;};
 const ing=(o,ks)=>{if(o)for(const k of ks)if(typeof o[k]==='string'&&o[k])T(o,k);};
 for(const t of Object.values(S.teams)){ing(t,['n','s']);if(t.info){ing(t.info,['completo','apodo','ciudad','estadio']);if(t.info.gol)T(t.info.gol,0);}}
 for(const c of S.comps){ing(c,['name']);for(const e of c.etapas||[]){ing(e,['n','titulo']);if(e.nombres)e.nombres.forEach((_,i)=>T(e.nombres,i));}}
 for(const L of Object.values(S.se.ligas))for(const e of L.etapas||[]){ing(e,['n','titulo']);if(e.nombres)e.nombres.forEach((_,i)=>T(e.nombres,i));}
 for(const c of Object.values(S.se.copas)){if(c.def)ing(c.def,['name']);if(c.L)for(const e of c.L.etapas||[])ing(e,['n','titulo']);ing(c,['finalTxt']);}
 for(const k in S.paises){S.paises[k]+=M('pais');n++;}usarPaises(S.paises);
 (S.clasicos||[]).forEach(c=>T(c,2));(S.continentes||[]).forEach(c=>T(c,0));
 for(const k in S.campeones||{})S.campeones[k].forEach(r=>{if(!ids.has(r[1]))T(r,1);});
 ing(S.pack,['nombre','autor','descripcion']);
 for(const h of S.hist){for(const g of['ligas','copas'])for(const id in h[g]){ing(h[g][id],['name','fin']);(h[g][id].camp||[]).forEach(c=>c[0]!=='Campeón'&&T(c,0));}}
 const J=new Map();for(const t in S.jug||{})for(const j of S.jug[t]){const a=j[0]+'|'+j[4];j[0]+=M('jugador');J.set(a,j[0]+'|'+j[4]);j[3]=j[3];n++;}
 // las claves nombre|año de Mi club y Mi jugador
 if(J.size&&S.mc){let s=JSON.stringify(S.mc);const mios=S.jug[S.mc.club].map(j=>[j[0].split('\'"><b')[0]+'|'+j[4],j[0]+'|'+j[4]]);const w=o=>{if(typeof o==='string'){const r=J.get(o);return r&&mios.some(m=>m[1]===r)?r:o;}if(!o||typeof o!=='object')return o;if(Array.isArray(o))return o.map(w);const q={};for(const k in o)q[w(k)]=w(o[k]);return q;};S.mc=w(S.mc);}
 if(S.mc){ing(S.mc.dt,['n']);ing(S.mc,['nom']);}if(S.mj){ing(S.mj,['n']);}
 CLAS_DE=null;PLANT.clear();
 for(const x of PT.l){ing(x,['n','mcn','pack','pais','camp']);(x.top||[]).forEach(t=>{if(t.c)t.c=t.c.map(c=>c+M('color'));});}
 return n;}'''
MIRA='()=>[...document.querySelectorAll(".MALO")].map(e=>{const p=e.parentElement;return e.dataset.f+" @"+(p?p.tagName+"."+String(p.className.baseVal??p.className).slice(0,24):"")+" <"+((p&&p.closest("[data-act]")||{dataset:{}}).dataset.act||"")+">"})'
TABS=['inicio','temporada','ligas','copas','palmares','equipos','armado','mcSem','mjYo','mjEq','mjCar','mcMerc','mcEq','mcClub','mcOf','mcCan','mcPrb','mcDec','mjLes','mjConv','mjTor','mjPre']
NO=set('reset packArchivo partidaArchivo packLink packBajar partidaGuardar copiar cargar cambiarPack paAbrir paBorrar paNueva nmModo bvBajar crAzar crEmpezar pfSale mjRetira cambiarPais borrarLiga borrarCopa seguir jugar'.split())
async def crawl(pg,H,modo,vueltas=3):
    vis=set()
    async def ve(donde):
        for x in await pg.evaluate(MIRA): H.setdefault(x.split(' <')[0],set()).add(modo+':'+donde)
    for t in [x for x in TABS if modo[:3]!="sim" and not (modo[:2]=="mc" and x[:2]=="mj") or x[:2] not in("mc","mj")]:
        r=await pg.ev("t=>{ui.panel=null;ui.partidas=false;ui.pf=null;ui.tab=t;ui.rev=null;try{render();return 0}catch(e){return e.message.slice(0,90)}}",t)
        if r: H.setdefault('ERROR '+t+' '+r,set()).add(modo)
        await pg.wait_for_timeout(60);await ve(t)
        for _ in range(vueltas):
            acts=await pg.evaluate("()=>[...document.querySelectorAll('#vista [data-act],#panel [data-act],#top [data-act]')].map((e,i)=>[e.dataset.act,i,(e.dataset.v||e.dataset.id||'').slice(0,14)])")
            nuevo=[a for a in acts if (t,a[0]) not in vis and a[0] not in NO][:14]
            if not nuevo: break
            for a in nuevo:
                vis.add((t,a[0]))
                try: await pg.evaluate("([a])=>{const e=[...document.querySelectorAll('#vista [data-act],#panel [data-act],#top [data-act]')].find(e=>e.dataset.act===a&&!e.disabled);if(e)e.click();}",[a[0]])
                except Exception as e: pass
                await pg.wait_for_timeout(45);await ve(t+'>'+a[0])
                if not await pg.ev("()=>!!S&&!!S.se"): return
            # paneles que quedaron abiertos: seguir una vuelta más con lo que hay
        await pg.ev("()=>{ui.panel=null;ui.ti=null;ui.pvf=null}")
    for q in ["()=>{ui.panel={t:'equipo',id:S.mc?S.mc.club:Object.keys(S.teams)[0]};render()}","()=>{const t=S.mc?S.mc.club:Object.keys(S.teams)[0];if(S.jug)ui.panel={t:'jugador',id:t,i:0};render()}","()=>{ui.panel={t:'liga',id:ligas()[0].id};render()}","()=>{const c=copas()[0];if(c)ui.panel={t:'copa',id:c.id};render()}","()=>{ui.panel=null;ui.partidas=true;ui.tab='inicio';render()}","()=>{ui.partidas=false;ui.elige=null;const m=S.miPais;S.miPais=null;render();S.miPais=m}","()=>{ui.portal=true;ui.tab='ligas';render()}"]:
        try: await pg.ev(q)
        except Exception as e: H.setdefault('ERROR '+q[:60]+str(e)[:120],set()).add(modo)
        await pg.wait_for_timeout(80);await ve(q[5:50])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();H={}
    for modo in MODOS:
        pg=await pagina(b,HTML);await pg.goto(U);await pg.wait_for_selector('.in-bt')
        await pg.ev("async([m,pk])=>{__sem(5);ui.mcModo=m==='mc';ui.mjModo=m==='mj';ui.nm=false;const e=aplicarPack(pk);if(e.length)throw e;bvTermina();S.config.ritmo='todos';if(m==='sim'){S.miPais='URU';usarMiPais();}render();}",[modo,json.load(open(D+'sudamerica.json'))])
        if modo=='mc':
            await pg.fill('.mc-form input','Prueba');await pg.click('[data-act=mcAClub]');await pg.click('[data-act=mcVerClubes]');await pg.click('[data-act=mcFirma]');await pg.click('[data-act=mcFirma]')
        if modo=='mj': await pg.ev("()=>{Object.assign(S.mjN,{n:'Prueba Uno',p:'URU',pu:9,nu:9});mjPrimeras();mjArranca(S.mjN.of[0]);render()}")
        for fase,q in(('inicio',"()=>{for(let i=0;i<8;i++)jugarFecha();guardarYa()}"),('mitad',"()=>{if(S.se.fin)nuevaTemporada();while(!S.se.fin)jugarFecha();guardarYa()}"),('otra',"()=>{try{nuevaTemporada()}catch(e){}for(let i=0;i<20&&!S.se.fin;i++)jugarFecha();guardarYa()}")):
            await pg.ev(q);foto=await pg.ev("()=>JSON.stringify(S)")
            n=await pg.ev(MANCHA);await crawl(pg,H,modo+'/'+fase);print(modo,fase,'textos manchados',n,'huecos hasta ahora',len(H),flush=True)
            await pg.ev("t=>{S=normalizar(JSON.parse(t));CLAS_DE=null;PLANT.clear();ui.panel=null;ui.tab='inicio';render()}",foto)
        print(modo,'errores de página',len(pg.err),sorted(set(pg.err))[:8]);await pg.context.close()
    await b.close()
    for k in sorted(H):print(k,'|',', '.join(sorted(H[k]))[:170])
    print('TOTAL',len([k for k in H if not k.startswith('ERROR')]))
if __name__=='__main__':
    with Srv(): asyncio.run(main())
