import asyncio,json
from playwright.async_api import async_playwright
RAW='https://raw.githubusercontent.com/zKeleo/master-futbol-paquetes/main/';D='/home/claude/pq/'
SNAP=open('/home/claude/scripts/cr.py').read().split('SNAP=')[1].split('\nFUZZ')[0] if 'SNAP=' in open('/home/claude/scripts/cr.py').read() else None
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for dev,w,h in [('tel',844,390),('tab',1180,820),('min',667,375)]:
      c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5,service_workers='block');pg=await c.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
      async def idx(r): await r.fulfill(body=open('/home/claude/master-futbol/index.html').read().replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
      await pg.route('**/index.html',idx)
      async def ruta(r): await r.fulfill(body=open(D+r.request.url.split('/')[-1].split('?')[0],'rb').read(),headers={'access-control-allow-origin':'*'})
      await pg.route(RAW+'**',ruta);ev=lambda q:pg.evaluate('q=>__t(q)()',q)
      async def foto(n):
        await pg.wait_for_timeout(300);await pg.screenshot(path=f'/home/claude/img/w-{dev}-{n}.png')
        if SNAP: open(f'/home/claude/img/w-{dev}-{n}.html','w').write(await pg.evaluate(eval(SNAP) if SNAP.strip().startswith(('"',"'",'r')) else SNAP))
      await pg.goto('http://localhost:8765/index.html');await pg.wait_for_selector('.bv-pk[data-v=mundo]')
      await pg.click('.bv-pk[data-v=mundo]');await foto(0);await pg.click('.bv-pk[data-v=europa]');await foto(1);await pg.click('.bv-pk[data-v=mundo]')
      await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.elige',timeout=30000);await foto(2)
      await pg.click('.conts button:nth-child(2)');await foto(3);await pg.click('.conts button:nth-child(1)');await pg.click('.pais[data-v=URU]');await pg.click('[data-act=miPais]')
      await ev("()=>{S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();guardarYa();render()}");await foto(4)
      await ev("()=>{ui.tab='copas';ui.copa='libertadores';render()}");await foto(5)
      await ev("()=>{ui.copa='mundial-clubes';render()}");await foto(6)
      await ev("()=>{ui.tab='ligas';ui.miOtros=true;ui.pais='JPN';ui.liga='jpn1';render()}");await foto(7)
      await ev("()=>{ui.tab='equipos';ui.eqPais='MAR';render()}");await foto(8)
      await ev("()=>{ui.tab='temporada';render()}");await foto(9)
      over=await pg.evaluate("[document.documentElement.scrollWidth-innerWidth]")
      await pg.reload();await pg.wait_for_timeout(900);print(dev,await ev("()=>[S.pack.nombre,S.miPais,S.se.fecha,Object.keys(ESC).length,PG.hay]"),over,err);await c.close()
    await b.close()
asyncio.run(main())
