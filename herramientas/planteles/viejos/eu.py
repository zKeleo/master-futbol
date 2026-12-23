import asyncio,json,sys
from playwright.async_api import async_playwright
PK=json.load(open('/home/claude/datos/europa.json'))
J=r"""()=>{const mal=[],av=(c,m)=>{if(!c&&mal.length<25)mal.push(m)},inf={},t0=performance.now();const pr={};
 for(let y=0;y<12;y++){let g=0;
  for(const id in S.se.copas){const k=S.se.copas[id];if(k.teams)av(new Set(k.teams).size===k.teams.length,id+' repetidos');}
  const E=['champions','europaleague','conference'].map(c=>S.se.copas[c]).filter(Boolean);const all=E.flatMap(k=>k.teams);av(new Set(all).size===all.length,'uno juega dos copas europeas '+S.year);
  for(const k of E){inf[k.def.id]=(inf[k.def.id]||[]);inf[k.def.id].push(k.n);av(k.L,k.def.id+' sin etapas n='+k.n);}
  while(!S.se.fin&&g++<200)jugarFecha();av(S.se.fin,'no termina');
  for(const id in S.se.copas){const k=S.se.copas[id];av(k.champ,id+' sin campeon '+k.n);if(k.def.etapas)av(k.L,id+' sin L n='+k.n);if(k.L){const u=k.L.rounds.some(r=>{const x=r.flatMap(m=>[m[0],m[1]]);return new Set(x).size!==x.length});av(!u,id+' juega dos veces');}if(k.def.p!=='INT'&&k.def.fuentes.length)av(!k.teams.some(t=>S.teams[t].filial),id+' filial');}
  const h=S.hist[S.hist.length-1];for(const id in h.ligas){const l=h.ligas[id];(pr[id]=pr[id]||[]).push(S.teams[campeonesDe(l)[0]].n);if(l.par)av(l.desc.length===h.ligas[l.par].asc.length&&l.desc.length>1,id+' '+l.desc.length+' '+h.ligas[l.par].asc.length);av(!l.tabla.some(r=>id.endsWith('1')&&S.teams[r[0]].filial),'filial en primera');}
  for(const id in h.copas)(pr[id]=pr[id]||[]).push(S.teams[h.copas[id].champ].n+' '+h.copas[id].fin);
  if(y<2)for(const tb of['inicio','temporada','ligas','copas','palmares','equipos','armado']){ui.tab=tb;ui.panel=null;render();}
  if(!y)for(const c of S.comps){abrir(c.type,c.id);if(c.type==='copa'){ui.tab='copas';ui.copa=c.id;ui.panel=null;render();}else{ui.tab='ligas';ui.pais=c.p;ui.liga=c.id;ui.panel=null;render();}}
  if(!y)for(const t in S.teams)abrir('equipo',t);ui.panel=null;
  if(y===11)inf.total=S.se.total,inf.kb=Math.round(JSON.stringify(S).length/1024);nuevaTemporada();}
 inf.ms=Math.round(performance.now()-t0);
 // mismo país en fase de liga
 const k=S.se.copas.champions;if(k&&k.L)inf.mismo=k.L.rounds.slice(0,8).flat().filter(m=>S.teams[m[0]].p===S.teams[m[1]].p).length;
 return{mal,inf,pr}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':844,'height':390});err=[];pg.on('pageerror',lambda e:err.append(str(e)))
    async def idx(r):
      t=open('/home/claude/master-futbol/index.html').read();await r.fulfill(body=t.replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
    await pg.route('**/index.html',idx);await pg.route('**/paquetes.json',lambda r:r.abort());pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
    await pg.goto('http://localhost:8765/index.html')
    print(await pg.evaluate('pk=>__t("(pk)=>{const e=aplicarPack(pk);delete S.sinElegir;S.miPais=\'ENG\';return e}")(pk)',PK))
    r=await pg.evaluate('q=>__t(q)()',J);print(*r['mal'],sep='\n');print(r['inf']);
    for k,v in r['pr'].items(): print(k,v[:7])
    await pg.evaluate('q=>__t(q)()',"()=>{S.miPais='ENG';while(S.se.fecha<24)jugarFecha();}")
    for i,q in enumerate(["ui.tab='copas';ui.copa='champions';ui.etapa={};ui.rCopa=null","ui.tab='equipos'","ui.tab='ligas';ui.pais='SCO';ui.liga='sco1'","abrir('equipo',Object.values(S.teams).find(t=>t.n==='Liverpool').id)","ui.panel=null;ui.tab='temporada'","ui.panel=null;ui.tab='copas';ui.copa='promo-eng'"]):
      await pg.evaluate('q=>__t(q)()',"()=>{%s;render();}"%q);await pg.wait_for_timeout(200);await pg.screenshot(path=f'/home/claude/img/eu{i}.png',full_page=(i==0))
    print('err',err);await b.close()
asyncio.run(main())
