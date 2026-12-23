import asyncio,json
from playwright.async_api import async_playwright
PK=json.load(open('/home/claude/datos/sudamerica.json'))
CH=[{"id":"fl","n":"Fase de liga","tipo":"todos","partidos":8,"vueltas":1},
 {"id":"rep","n":"Repechaje","tipo":"llave","iv":True,"finalIV":True,"rondas":1,"entran":[{"e":"fl","desde":9,"hasta":24}]},
 {"id":"fin","n":"Fase final","tipo":"llave","iv":True,"entran":[{"e":"fl","desde":1,"hasta":8},{"e":"rep","desde":1,"hasta":8}]}]
T=r"""(CH)=>{const mal=[],av=(c,m)=>{if(!c)mal.push(m)},inf=[];
 const c=copas().find(c=>/Libertadores/.test(c.name));c.formato='todos';c.etapas=CH;c.puntos=null;
 const l=ligas().filter(l=>l.tier===1);c.fuentes=l.slice(0,9).map(x=>({liga:x.id,desde:1,hasta:4}));
 nuevaTemporada&&0;S.se=null;(window.__ini||(()=>{}))();return[contar(c),revisarEtapas({etapas:CH,campeon:'fin',teams:Array(36).fill(0)}),resumenFormato(c,contar(c)),plan(c,36).slots.length,CH.map(e=>cantEtapa(e,{etapas:CH,teams:Array(36).fill(0)}))]}"""
J=r"""()=>{const mal=[],av=(c,m)=>{if(!c&&mal.length<15)mal.push(m)},inf=[];const c=copas().find(c=>/Libertadores/.test(c.name));
 for(let y=0;y<4;y++){let g=0;while(!S.se.fin&&g++<200){jugarFecha();ui.tab='copas';ui.copa=c.id;ui.etapa={};render();ui.tab='inicio';render();ui.tab='temporada';render();}
  const k=S.se.copas[c.id];if(k&&k.L){av(k.L.etapas.every(e=>e.cerro),'no cerro');av(k.champ,'sin campeon');av(rankingCopa(k).length===k.n&&new Set(rankingCopa(k)).size===k.n,'ranking');
   const cu={};k.L.rounds.slice(0,8).flat().forEach(m=>{cu[m[0]]=(cu[m[0]]||0)+1;cu[m[1]]=(cu[m[1]]||0)+1});inf.push([k.n,k.L.rounds.map(r=>r.length).join(' '),[...new Set(Object.values(cu))].join(),S.teams[k.champ].n,k.finalTxt,estadoCopa(k).replace(/<[^>]+>/g,'')]);}else inf.push('sin L '+(k&&k.n));
  for(const e of CH0){ui.tab='copas';ui.copa=c.id;ui.etapa={[c.id]:e};render();}ui.panel=null;ui.etapa={};
  localStorage.setItem('x',JSON.stringify(S));nuevaTemporada();}
 return{inf,mal}}""".replace('CH0','["fl","rep","fin"]')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':844,'height':390});err=[];pg.on('pageerror',lambda e:err.append(str(e)))
    async def idx(r):
      t=open('/home/claude/master-futbol/index.html').read();await r.fulfill(body=t.replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
    await pg.route('**/index.html',idx);await pg.route('**/paquetes.json',lambda r:r.abort());pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
    await pg.goto('http://localhost:8765/index.html')
    c=[c for c in PK['competiciones'] if 'Libertadores' in c['name']][0];l=[x for x in PK['competiciones'] if x['type']=='liga' and x['tier']==1]
    c.update(etapas=CH,campeon='fin',fuentes=[{'liga':x['id'],'desde':1,'hasta':4} for x in l[:9]])
    print(await pg.evaluate('pk=>__t("(pk)=>{const e=aplicarPack(pk);delete S.sinElegir;return e}")(pk)',PK))
    print(json.dumps(await pg.evaluate('q=>__t(q)()',J),ensure_ascii=False,indent=0))
    for et in('fl','rep','fin'):
      await pg.evaluate('q=>__t(q)()',"()=>{while(S.se.fecha<30)jugarFecha();ui.tab='copas';ui.copa=copas().find(c=>/Libertadores/.test(c.name)).id;ui.etapa={[ui.copa]:'%s'};ui.rCopa=null;render();}"%et)
      await pg.wait_for_timeout(300);await pg.screenshot(path=f'/home/claude/img/cp-{et}.png')
    print('err',err);await b.close()
asyncio.run(main())
