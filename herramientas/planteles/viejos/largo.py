import asyncio,json
from playwright.async_api import async_playwright
A=json.load(open('/home/claude/datos/sudamerica.json'));B=json.load(open('/home/claude/datos/europa.json'))
ia={t['id'] for t in A['equipos']};ib={t['id'] for t in B['equipos']};print('choque ids',len(ia&ib),{c['id'] for c in A['competiciones']}&{c['id'] for c in B['competiciones']})
M=dict(A,nombre='Mundo',anio=2027,paises={**A['paises'],**B['paises']},equipos=[{k:v for k,v in t.items() if k!='escudo'} for t in A['equipos']+B['equipos']],competiciones=A['competiciones']+B['competiciones'],clasicos=A['clasicos']+B['clasicos'],campeones={**A.get('campeones',{}),**B['campeones']})
J=r"""()=>{const o=[],mal=[];for(let y=0;y<130;y++){let g=0;while(!S.se.fin&&g++<200)jugarFecha();
 if(y===2){const a=JSON.stringify(S.hist),b=JSON.stringify(normalizar(JSON.parse(partidaTxt())).hist);const ord=x=>x&&typeof x==='object'?Array.isArray(x)?x.map(ord):Object.fromEntries(Object.keys(x).sort().map(k=>[k,ord(x[k])])):x;if(JSON.stringify(ord(S.hist))!==JSON.stringify(ord(normalizar(JSON.parse(partidaTxt())).hist)))mal.push('no vuelve igual');const A=JSON.parse(JSON.stringify(S)),B=normalizar(JSON.parse(partidaTxt()));for(const k in A)if(JSON.stringify(A[k])!==JSON.stringify(B[k]))mal.push('dif '+k);}
 const t=performance.now();guardarYa();const ms=Math.round(performance.now()-t);if(y%15===0||y>125)o.push([S.year,Math.round(partidaTxt().length/1024),Math.round(JSON.stringify(S).length/1024),ms,S.hist.filter(h=>h.fino).length,localStorage.getItem(CLAVE).length>>10]);nuevaTemporada();}
 ui.tab='palmares';render();for(const x of S.comps.slice(0,60)){ui.histLiga=x.id;ui.palComp=x.id;render();}for(const t of Object.keys(S.teams).slice(0,80))abrir('equipo',t);
 const pp={},q=JSON.parse(partidaTxt()),u=q.hist[q.hist.length-1],w=q.hist[3];for(const k in u)pp[k]=[JSON.stringify(u[k]).length,JSON.stringify(w[k]||0).length];return{pp,h2h:JSON.stringify(S.h2h).length,o,mal,av:avisoLugar}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for fr in (1,):
      pg=await b.new_page(viewport={'width':844,'height':390})
      async def idx(r): await r.fulfill(body=open('/home/claude/master-futbol/index.html').read().replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
      await pg.route('**/index.html',idx);await pg.route('**/paquetes.json',lambda r:r.abort());pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
      await pg.goto('http://localhost:8765/index.html');cd=await pg.context.new_cdp_session(pg);await cd.send('Emulation.setCPUThrottlingRate',{'rate':fr})
      print(await pg.evaluate('pk=>__t("(pk)=>{const e=aplicarPack(pk);delete S.sinElegir;S.miPais=\'URU\';return e}")(pk)',M))
      r=await pg.evaluate('q=>__t(q)()',J);print('freno',fr);print(*r.pop('o'),sep='\n');print(r)
    await b.close()
asyncio.run(main())
