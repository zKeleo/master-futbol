import asyncio,json
from playwright.async_api import async_playwright
SNAP="()=>{const q=document.documentElement.cloneNode(true);const a=document.querySelectorAll('input'),b=q.querySelectorAll('input');a.forEach((x,i)=>b[i].setAttribute('value',x.value));q.querySelectorAll('script,link').forEach(e=>e.remove());return q.outerHTML}"
FUZZ=r"""()=>{const mal=[],R=n=>Math.floor(Math.random()*n),av=(c,m)=>{if(!c&&mal.length<12)mal.push(m)};let casos=0;
const probar=(t,et)=>{ui.cr.torneos=[t];ui.cr.sel=null;const pk=crPack(),er=aplicarPack(pk);if(er.length){av(0,et+' valida: '+er);return;}delete S.sinElegir;S.miPais='MIO';const k=ui.cr;ui.cr=null;
  try{const L0=S.se.ligas[t.id],pr=L0.etapas?crPartidos({teams:t.teams,etapas:t.etapas}):null;
   for(let y=0;y<2;y++){let g=0;while(!S.se.fin&&g++<400){jugarFecha();if(g%7===0){ui.tab='ligas';ui.liga=t.id;ui.pais='MIO';ui.etapa={};vLigas();}}
    const L=S.se.ligas[t.id],h=S.hist[S.hist.length-1].ligas[t.id];av(S.se.fin,et+' no termina');
    if(L.etapas)for(const e of L.etapas){av(e.cerro,et+' '+e.id+' no cerro');}
    for(const r of L.rounds){const u=r.flatMap(m=>[m[0],m[1]]);av(new Set(u).size===u.length,et+' juega dos veces');av(r.every(m=>m[2]!=null),et+' sin jugar');}
    av(h.tabla.length===t.teams.length&&new Set(h.tabla.map(r=>r[0])).size===t.teams.length,et+' tabla');av(campeonesDe(h).every(Boolean)&&campeonesDe(h).length,et+' sin campeon');
    const jug=L.rounds.flat().length,ser=L.etapas&&L.etapas.some(e=>e.mejor||e.mejorF||e.dir);if(pr!=null&&!et.startsWith('azar')&&!ser&&!(t.etapas||[]).some(e=>e.cruza))av(jug===pr,et+` partidos ${jug} vs ${pr}`);
    for(const tb of['inicio','temporada','ligas','copas','palmares','equipos','armado']){ui.tab=tb;ui.panel=null;render();}
    if(L.etapas)for(const e of L.etapas){ui.tab='ligas';ui.etapa={[t.id]:e.id};render();}abrir('liga',t.id);abrir('equipo',t.teams[0]);ui.panel=null;ui.etapa={};
    if(!y)nuevaTemporada();}
  }catch(x){av(0,et+' ERROR '+x.message+' '+(x.stack||'').split('\n')[1]);}
  ui.cr=k;casos++;};
ui.cr=crNuevo();
for(const m of MODELOS)for(const n of[2,3,4,5,6,7,8,9,10,11,12,13,16,18,20,24,29,30,32,36,40]){if(n<m[4])continue;ui.cr=crNuevo();crTorneo();const t=crSel();crCantidad(t,n);ponerModelo(t,m[0]);probar(t,m[0]+n);}
// al azar: etapas con opciones mezcladas
for(let q=0;q<2500;q++){ui.cr=crNuevo();crTorneo();const t=crSel();crCantidad(t,4+R(26));const ne=1+R(4);t.etapas=[];t.modelo='medida';
 for(let i=0;i<ne;i++){const e={id:'e'+i,n:'E'+i,tipo:R(2)?'todos':'llave'};if(e.tipo==='todos'){if(i&&!R(4)&&t.etapas.some(x=>x.tipo==='todos')){const m=2+R(t.teams.length-3);e.puestos=[[1,m],[m+1,t.teams.length]];e.arrastra=['todo','mitad','nada'][R(3)];e.vueltas=1+R(2);}else{e.vueltas=1+R(4);e.zonas=1+R(5);if(!R(3))e.partidos=1+R(8);e.reparto=R(2)?'orden':'sorteo';if(!R(4))e.suma=false;if(!R(3))e.extra=R(3);}}
  else{e.iv=!!R(2);e.finalIV=!!R(2);if(!R(4))e.mejor=[3,5,7][R(3)];if(!R(4))e.mejorF=[3,5,7][R(3)];e.golVis=!!R(2);e.tercero=!!R(2);if(!R(4))e.rondas=1+R(2);e.cruces=R(2)?'sorteo':'posicion';if(!R(5))e.total=2+R(8);}
  if(i&&!e.puestos&&R(4)){e.entran=[];for(let z=0;z<=R(2);z++){const a=1+R(3),o=R(5)?t.etapas[R(i)].id:'anual';e.entran.push({e:o,desde:a,hasta:a+R(6),...(R(3)?{}:{mejores:1+R(4)})});}}
  t.etapas.push(e);}
 t.campeon=['anual','titulos','e'+(ne-1)][R(3)];if(t.campeon==='titulos')t.etapas[ne-1].titulo='T';if(!R(3))t.puntos=[2,1,0];t.desempate=['dg','victorias','entre'][R(3)];
 if(revisarEtapas({...t}).length)continue;probar(t,'azar'+q+JSON.stringify(t.etapas).slice(0,260));}
ui.cr=null;return{casos,mal}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    pg=await b.new_page(viewport={'width':844,'height':390}); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    async def idx(r):
      t=open('/home/claude/master-futbol/index.html').read(); await r.fulfill(body=t.replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
    await pg.route('**/index.html',idx); await pg.route('**/paquetes.json',lambda r:r.abort()); pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
    ev=lambda q:pg.evaluate('q=>__t(q)()',q)
    await pg.goto('http://localhost:8765/index.html'); r=await ev(FUZZ); print(r['casos'],*r['mal'],sep='\n'); print('err',err); await b.close()
asyncio.run(main())
