# con el primer toque: pantalla completa y trabado en horizontal; al girar no se recarga
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();cx=await b.new_context(viewport={'width':390,'height':844},screen={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True);pg=await cx.new_page();err=[]
        pg.on('pageerror',lambda e:err.append(str(e)));nav=[];pg.on('framenavigated',lambda f:nav.append(f.name or 'marco'))
        await pg.add_init_script("if(self===top){window.LK=[];const o=screen.orientation;o.lock=t=>{LK.push(t);return Promise.resolve();};}")
        await pg.goto('http://localhost:8765/index.html');await pg.wait_for_timeout(2500);j=pg.frame(name='juego')
        print('antes',await pg.evaluate("()=>[!!document.fullscreenElement,LK]"))
        r=await j.locator('.ib').first.bounding_box();await pg.touchscreen.tap(r['x']+20,r['y']+60);await pg.wait_for_timeout(700)
        print('después del toque',await pg.evaluate("()=>[!!document.fullscreenElement,LK]"),'y el botón anduvo:',await j.evaluate("()=>!!document.querySelector('[data-act=nmModo]')"))
        await j.evaluate("()=>window.MARCA=1")
        print('no se recargó:',await j.evaluate("()=>window.MARCA===1"),'cargas',nav);await pg.evaluate("()=>document.exitFullscreen()");await pg.wait_for_timeout(300)
        for w,h in ((844,390),(390,844),(844,390)): await pg.set_viewport_size({'width':w,'height':h});await pg.wait_for_timeout(500)
        print('girado: no se recargó',await j.evaluate("()=>window.MARCA===1"),nav)
        await pg.touchscreen.tap(700,30);await pg.wait_for_timeout(500);print('salió y tocó de nuevo',await pg.evaluate("()=>[!!document.fullscreenElement,LK.length]"));print('errores',err);await b.close()
asyncio.run(main())
