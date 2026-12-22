# un celular de verdad (táctil), parado y acostado: el juego se ve siempre acostado
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        import glob
        b=await p.chromium.launch();cx=await b.new_context(viewport={'width':390,'height':844},screen={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True);pg=await cx.new_page();err=[]
        pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:m.type=='error' and err.append(m.text))
        await pg.goto('http://localhost:8765/index.html');await pg.wait_for_timeout(2500);await pg.screenshot(path='/home/claude/ref/g-1.png')
        print('marcos',len(pg.frames),await pg.evaluate("()=>[document.querySelectorAll('script').length,document.body.children.length,!!document.querySelector('link[rel=manifest]')]"))
        j=pg.frame(name='juego');print('por dentro',await j.evaluate("()=>[innerWidth,innerHeight,matchMedia('(orientation:landscape)').matches,typeof window.name]"))
        await pg.screenshot(path='/home/claude/ref/g-2.png')
        async def toca(q,n=0):
            e=j.locator(q).nth(n);await e.wait_for(timeout=30000);r=await e.bounding_box();await pg.touchscreen.tap(r['x']+r['width']/2,r['y']+r['height']/2);await pg.wait_for_timeout(500)
        import json
        await pg.route('**/*.json*',lambda r:r.fulfill(path='/home/claude/pq/'+r.request.url.split('/')[-1].split('?')[0]) if 'paquetes' in r.request.url else r.continue_())
        await toca('[data-act=nmAbre], .ib');await pg.screenshot(path='/home/claude/ref/g-4.png');print(await j.evaluate("()=>[...document.querySelectorAll('[data-act]')].slice(0,14).map(b=>b.dataset.act+':'+(b.dataset.v||''))"))
        await j.evaluate("()=>{const e=document.createElement('div');e.id='zz';e.style.cssText='position:fixed;inset:0;overflow:auto;background:#123;z-index:99';e.innerHTML='<div style=\"height:3000px\">x</div>';document.body.append(e)}")
        cdp=await cx.new_cdp_session(pg)
        # el dedo se mueve en la pantalla parada: hacia la derecha es "para abajo" en el juego girado, así que correr a la izquierda... se prueba en los dos sentidos
        for dx,dy in ((200,0),(-100,0),(0,150)):
            await cdp.send('Input.synthesizeScrollGesture',{'x':195,'y':400,'xDistance':dx,'yDistance':dy,'gestureSourceType':'touch','speed':900});await pg.wait_for_timeout(200);print('dedo',dx,dy,'corrido',await j.evaluate("()=>document.getElementById('zz').scrollTop"))
        await j.evaluate("()=>document.getElementById('zz').remove()")
        await pg.set_viewport_size({'width':844,'height':390});await pg.wait_for_timeout(500);print('acostado',await j.evaluate("()=>[innerWidth,innerHeight]"));await pg.screenshot(path='/home/claude/ref/g-3.png')
        print('errores',err);await b.close()
asyncio.run(main())
