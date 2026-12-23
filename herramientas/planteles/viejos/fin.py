import asyncio,json
from playwright.async_api import async_playwright
RAW='https://raw.githubusercontent.com/zKeleo/master-futbol-paquetes/main/';D='/home/claude/master-futbol-paquetes/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for dev,w,h in [('tel',844,390),('tab',1180,820)]:
      c=await b.new_context(viewport={'width':w,'height':h},service_workers='block');pg=await c.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
      async def idx(r): await r.fulfill(body=open('/home/claude/master-futbol/index.html').read().replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
      await pg.route('**/index.html',idx)
      async def ruta(r): await r.fulfill(body=open(D+r.request.url.split('/')[-1].split('?')[0],'rb').read(),headers={'access-control-allow-origin':'*'})
      await pg.route(RAW+'**',ruta);ev=lambda q:pg.evaluate('q=>__t(q)()',q);k=0
      async def foto(n): await pg.wait_for_timeout(300);await pg.screenshot(path=f'/home/claude/img/f-{dev}-{n}.png')
      await pg.goto('http://localhost:8765/index.html');await pg.wait_for_selector('.bv-pk[data-v=europa]');await foto(0)
      await pg.click('.bv-pk[data-v=europa]');await foto(1);await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.elige',timeout=15000);await foto(2)
      await pg.click('.pais[data-v=ENG]');await pg.click('[data-act=miPais]');await ev("()=>{S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();guardarYa();render()}");await foto(3)
      await ev("()=>{ui.tab='ligas';ui.pais='ITA';ui.liga='ita1';render()}");await foto(4)
      await ev("()=>{ui.tab='copas';ui.copa='champions';render()}");await foto(5)
      await pg.reload();await pg.wait_for_timeout(700);print(dev,await ev("()=>[S.pack.nombre,S.miPais,S.se.fecha,Object.keys(ESC).length]"),err);await c.close()
    await b.close()
asyncio.run(main())
