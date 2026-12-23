import asyncio,json
from playwright.async_api import async_playwright
A=json.load(open('/home/claude/datos/sudamerica.json'));B=json.load(open('/home/claude/datos/europa.json'))
ia={t['id'] for t in A['equipos']};ib={t['id'] for t in B['equipos']};print('choque ids',len(ia&ib),{c['id'] for c in A['competiciones']}&{c['id'] for c in B['competiciones']})
M=dict(A,nombre='Mundo',anio=2027,paises={**A['paises'],**B['paises']},equipos=[{k:v for k,v in t.items() if k!='escudo'} for t in A['equipos']+B['equipos']],competiciones=A['competiciones']+B['competiciones'],clasicos=A['clasicos']+B['clasicos'],campeones={**A.get('campeones',{}),**B['campeones']})
J=r"""()=>{const o=[];for(let y=0;y<4;y++){const f=[];let g=0;const t0=performance.now();while(!S.se.fin&&g++<200){const t=performance.now();jugarFecha();f.push(performance.now()-t);}
 const tj=performance.now()-t0,tt=performance.now(),j=JSON.stringify(S),ts=performance.now()-tt;const seK=JSON.stringify(S.se).length/1024,hK=JSON.stringify(S.hist).length/1024;
 const tr=performance.now();render();const r=performance.now()-tr;const tn=performance.now();nuevaTemporada();
 o.push({fechas:f.length,media:Math.round(tj/f.length),max:Math.round(Math.max(...f)),guardar:Math.round(ts),dibujar:Math.round(r),nueva:Math.round(performance.now()-tn),kb:Math.round(j.length/1024),se:Math.round(seK),hist:Math.round(hK)});}
 const h=S.hist[S.hist.length-1],sz=(x)=>Math.round(JSON.stringify(x).length/102.4)/10;const partes={};for(const k in h)partes[k]=sz(h[k]);const S2={};for(const k in S)S2[k]=sz(S[k]);
const kk=Object.keys(S.h2h).slice(0,3).map(k=>[k,S.h2h[k]]);const tam={};for(const id in S.se.ligas)for(const k in S.se.ligas[id])tam[k]=(tam[k]||0)+JSON.stringify(S.se.ligas[id][k]).length;const tc={};for(const id in S.se.copas)for(const k in S.se.copas[id])tc[k]=(tc[k]||0)+JSON.stringify(S.se.copas[id][k]||0).length;return{o:[1],kk,n:Object.keys(S.h2h).length,tam,tc,se:Object.keys(S.se).map(k=>[k,JSON.stringify(S.se[k]).length]),team:S.teams.t1001,gol:JSON.stringify(S.hist[0].gol).slice(0,300)}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for fr in (1,6):
      pg=await b.new_page(viewport={'width':844,'height':390})
      async def idx(r): await r.fulfill(body=open('/home/claude/master-futbol/index.html').read().replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
      await pg.route('**/index.html',idx);await pg.route('**/paquetes.json',lambda r:r.abort());pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
      await pg.goto('http://localhost:8765/index.html');cd=await pg.context.new_cdp_session(pg);await cd.send('Emulation.setCPUThrottlingRate',{'rate':fr})
      print(await pg.evaluate('pk=>__t("(pk)=>{const e=aplicarPack(pk);delete S.sinElegir;S.miPais=\'URU\';return e}")(pk)',M))
      r=await pg.evaluate('q=>__t(q)()',J);print('freno',fr);print(*r.pop('o'),sep='\n');print(r)
    await b.close()
asyncio.run(main())
