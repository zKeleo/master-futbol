import asyncio,json
from playwright.async_api import async_playwright
JS="""()=>{const mal=[],o=[],ver=(c,m)=>{if(!c&&mal.length<15)mal.push(m)};
for(let i=0;i<30;i++){while(!S.se.fin)jugarFecha();const h=S.hist[S.hist.length-1];
 for(const d of ligas()){const L=S.se.ligas[d.id];if(!L.etapas)continue;const l=h.ligas[d.id];
  ver(L.rounds.flat().every(m=>m[2]!=null),h.year+d.id+' partidos sin jugar');
  ver(l.tabla.length===L.teams.length&&new Set(l.tabla.map(r=>r[0])).size===L.teams.length,h.year+d.id+' tabla');
  for(const e of L.etapas){ver(e.cerro,h.year+d.id+e.id+' no cerro');if(e.tipo==='llave')ver(!!e.gana,h.year+d.id+e.id+' sin ganador');
    if(e.tipo==='todos'){const pj=tablasEtapa(L,{...e,puestos:null}).map(t=>[...new Set(t.map(r=>r.pj))]);if(!e._v)e._pj=pj;
      const ms=L.rounds.slice(e.desde,e.hasta);for(const r of ms){const u=r.flatMap(m=>[m[0],m[1]]);ver(new Set(u).size===u.length,h.year+d.id+e.id+' juega dos veces en la fecha');}}}
  ver(campeonesDe(l).length>0,h.year+d.id+' sin campeon');
  if(l.camp.find(x=>x[0]==='Campeón'))ver(l.tabla[0][0]===l.camp.find(x=>x[0]==='Campeón')[1],h.year+d.id+' campeon no es primero');
 }
 for(const d of ligas()){ver(d.teams.length===window.N0[d.id],h.year+d.id+' cambio de tamaño '+d.teams.length)}
 const c=k=>h.ligas[k].camp.map(x=>x[0]+': '+nombre(x[1])).join(', ');
 if(i<6)o.push([h.year,c('uru1'),'baja '+h.ligas.uru1.desc.map(nombre).join('/'),'ARG '+c('arg1'),'COL '+c('col1'),'PER '+c('per1'),'VEN '+c('ven1')].join(' | '));
 if(i<29)nuevaTemporada();}
 const L=S.se.ligas,pj={};for(const k in L)if(L[k].etapas)pj[k]=L[k].rounds.length+': '+L[k].etapas.map(e=>e.n+' '+(e.hasta-e.desde)+'f'+(e._pj?' pj'+JSON.stringify(e._pj):'')).join('; ');
 return{mal,o,pj,total:S.se.total,kb:Math.round(JSON.stringify(S).length/1024),pen:titulos()['t1']}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':844,'height':390}); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    async def idx(r):
      t=open('/home/claude/master-futbol/index.html').read(); await r.fulfill(body=t.replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
    await pg.route('**/index.html',idx); await pg.route('**/paquetes.json',lambda r:r.abort())
    await pg.goto('http://localhost:8765/index.html'); await pg.evaluate("j=>{window.PK=JSON.parse(j)}",open('/home/claude/datos/sudamerica.json').read())
    ev=lambda q:pg.evaluate('q=>__t(q)()',q)
    print(await ev("()=>{const e=aplicarPack(window.PK);window.N0=Object.fromEntries(ligas().map(l=>[l.id,l.teams.length]));return e}"))
    r=await ev(JS); print('MAL',r['mal']); print(*r['o'],sep='\n'); print(*[k+' '+v for k,v in r['pj'].items()],sep='\n'); print(r['total'],r['kb'],r['pen']); print(err); await b.close()
asyncio.run(main())
