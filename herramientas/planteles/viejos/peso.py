import asyncio,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page()
    async def idx(r):
      t=open('/home/claude/master-futbol/index.html').read(); await r.fulfill(body=t.replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
    await pg.route('**/index.html',idx); await pg.route('**/paquetes.json',lambda r:r.abort())
    await pg.goto('http://localhost:8765/index.html'); await pg.evaluate("j=>{window.PK=JSON.parse(j)}",open('/home/claude/datos/sudamerica.json').read())
    ev=lambda q:pg.evaluate('q=>__t(q)()',q)
    print(await ev("()=>{aplicarPack(window.PK);const k=o=>Math.round(JSON.stringify(o||'').length/1024),o=[];for(let i=0;i<50;i++){while(!S.se.fin)jugarFecha();if([0,9,24,49].includes(i)){const h=S.hist[S.hist.length-1];o.push({i:i+1,todo:k(S),hist:k(S.hist),h2h:k(S.h2h),se:k(S.se),teams:k(S.teams),camp:k(S.campeones),unH:{ligas:k(h.ligas),copas:k(h.copas),gol:k(h.gol),rec:k(h.rec),big:k(h.big)}})}nuevaTemporada();}return o}"))
    await b.close()
asyncio.run(main())
