# lo mismo que en un celular: con toque, y el juego adentro de su marco
import asyncio,subprocess,sys,time
from playwright.async_api import async_playwright
A='/home/claude/torneos/'
async def m():
    s=subprocess.Popen([sys.executable,'-m','http.server','8782','--bind','127.0.0.1','-d',A+'aud/juego'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(.8)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch();c=await b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True,device_scale_factor=2,service_workers='block');pg=await c.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)[:200]))
            await pg.route(lambda u:'127.0.0.1' not in u,lambda r:r.abort());await pg.goto('http://127.0.0.1:8782/index.html');f=None
            for _ in range(60):
                for q in pg.frames:
                    if await q.query_selector('.in-bt'): f=q
                if f:break
                await pg.wait_for_timeout(250)
            T=lambda s,n=0:f.locator(s).nth(n).tap(timeout=6000);W=lambda t=250:pg.wait_for_timeout(t)
            await T('[data-act=paNueva]');await T('[data-act=nmModo][data-v=sim]');await W(700);await T('[data-act=pkCrear]');await T('[data-act=pkNuevo][data-v=cero]');await W(900);await T('.tabs [data-v=torneos]')
            await T('[data-act=pkTMas]');await T('[data-v="nuevo|copa"]');await T('[data-act=pkTSec][data-v=entran]');await T('.pk-cl .pk-f');await T('[data-v="cupo|0|hasta|6"]') if await f.locator('[data-v="cupo|0|hasta|6"]').count() else await T('.pkt-n2 .pkt-n:nth-child(2) button')
            i=f.locator('input[data-pkt="cupo|0|hasta"]');await i.tap();await i.fill('4');await T('.pkt .tabs [data-v=juega]');await W(300);print('escribió 4 y tocó otra solapa:',await f.locator('.pkt .tabs [aria-current=true]').inner_text(),'|',(await f.locator('.pk-2').inner_text()).split('\n')[-1]);await pg.screenshot(path=A+'img/dedo-1.png')
            await T('.acciones [data-act=pkTDes]');await W(300);await T('.acciones [data-act=pkTVol]');await T('.top [data-act=pkComparte]');await W(700);await pg.screenshot(path=A+'img/dedo-2.png');print('errores',err);await b.close()
    finally: s.terminate();s.wait()
asyncio.run(m())
