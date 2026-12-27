# la v68 tal cual sale (con la política puesta), con toque: abre, elige mundo, empieza, juega fechas, cierra y vuelve a abrir
import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True,device_scale_factor=2);pg=await c.new_page();err=[]
        pg.on('pageerror',lambda e:err.append(str(e)[:200]));pg.on('console',lambda m:err.append('consola '+m.text[:200]) if m.type=='error' else None)
        async def marco():
            for _ in range(60):
                for f in pg.frames:
                    try:
                        if await f.query_selector('.in-bt'):return f
                    except Exception: pass
                await pg.wait_for_timeout(250)
        await pg.goto('http://localhost:8766/');f=await marco();print('marcos',len(pg.frames),'abre',bool(f),'otra pestaña',bool(await f.query_selector('#otra')))
        await f.tap('[data-act=paNueva]');await f.tap('[data-act=nmModo][data-v=sim]');await f.wait_for_selector('.pk-mu');await pg.wait_for_timeout(600);await pg.screenshot(path='/home/claude/r68/c-elegir.png')
        await f.tap('[data-act=pkJugar]');await pg.wait_for_timeout(2500);await pg.screenshot(path='/home/claude/r68/c-pais.png')
        bt=await f.query_selector_all('button.prim');print([await x.inner_text() for x in bt]);await bt[-1].tap();await pg.wait_for_timeout(2500);await pg.screenshot(path='/home/claude/r68/c-inicio.png')
        print([ (await x.get_attribute('data-act'),(await x.inner_text())[:30]) for x in await f.query_selector_all('button')][:14])
        await pg.reload();f=await marco();await pg.wait_for_timeout(1500);await pg.screenshot(path='/home/claude/r68/c-vuelve.png');print('reabre',bool(f),'otra',bool(f and await f.query_selector('#otra')),'rescate',bool(f and await f.query_selector('#rescate')))
        print('errores',err[:6]);await b.close()
asyncio.run(m())
