import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for w,h in [(844,390),(667,375),(740,340),(1180,820)]:
      c=await b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,service_workers='block'); pg=await c.new_page(); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
      async def idx(r):
        t=open('/home/claude/master-futbol/index.html').read(); t=t.replace('env(safe-area-inset-bottom)','21px').replace('env(safe-area-inset-left)','47px').replace('env(safe-area-inset-right)','47px').replace('env(safe-area-inset-top)','0px'); await r.fulfill(body=t.replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
      await pg.route('**/index.html',idx); await pg.route('**/paquetes.json',lambda r:r.abort())
      ev=lambda q:pg.evaluate('q=>__t(q)()',q); cd=await c.new_cdp_session(pg)
      async def arrastra(n):
        await cd.send('Input.synthesizeScrollGesture',{'x':w//2,'y':h//2,'yDistance':-200,'gestureSourceType':'touch'}); y=await pg.evaluate("()=>[scrollY,document.documentElement.scrollHeight-innerHeight,...[...document.querySelectorAll('.ini-capa,.bv,.cr')].map(e=>e.scrollHeight-e.clientHeight)]"); await pg.screenshot(path=f'/home/claude/img/f-{w}-{n}.png'); return y
      await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(400); o={'bienvenida':await arrastra('bv')}
      await ev("()=>{delete S.sinElegir;S.miPais=null;render()}"); o['pais']=await arrastra('pais')
      await ev("()=>{S.miPais='URU';for(let i=0;i<9;i++)jugarFecha();render()}"); o['inicio']=await arrastra('ini')
      await ev("()=>{ui.tab='ligas';render()}"); o['ligas']=await arrastra('lig'); await ev("()=>{ui.tab='inicio';render()}"); o['vuelta']=await arrastra('ini2')
      await ev("()=>{ui.cr=crNuevo();render()}"); o['crear']=await arrastra('cr'); await ev("()=>{crTorneo();render()}"); o['editar']=await arrastra('ed')
      print(w,h,o,err); await c.close()
    await b.close()
asyncio.run(main())
