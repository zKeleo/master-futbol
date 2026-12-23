import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':844,'height':390}); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    async def idx(r):
      t=open('/home/claude/master-futbol/index.html').read(); await r.fulfill(body=t.replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
    await pg.route('**/index.html',idx); await pg.route('**/paquetes.json',lambda r:r.abort())
    await pg.goto('http://localhost:8765/index.html'); await pg.evaluate("j=>{window.PK=JSON.parse(j)}",open('/home/claude/datos/sudamerica.json').read())
    ev=lambda q:pg.evaluate('q=>__t(q)()',q)
    await ev("()=>{aplicarPack(window.PK);delete S.sinElegir;S.miPais='URU';usarMiPais();S.config.ritmo='todos';for(let i=0;i<22;i++)jugarFecha();}")
    for t in ['temporada','ligas','copas','palmares','equipos']:
      await ev("()=>{ui.tab='%s';render()}"%t); await pg.wait_for_timeout(300); await pg.screenshot(path=f'/home/claude/img/c-{t}.png')
    print(err); await b.close()
asyncio.run(main())
