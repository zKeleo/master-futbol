# el juego entero en un celular táctil parado: se llega a Mi club con toques y se mueve cada pantalla con el dedo
import asyncio,re
from playwright.async_api import async_playwright
import sys;sys.path.insert(0,'/home/claude/scripts')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();cx=await b.new_context(viewport={'width':390,'height':844},screen={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True);pg=await cx.new_page();err=[]
        pg.on('pageerror',lambda e:err.append(str(e)))
        async def pq(r):
            n=r.request.url.split('/')[-1].split('?')[0]
            import os
            f='/home/claude/pq/'+n
            await (r.fulfill(path=f) if os.path.exists(f) and 'localhost' not in r.request.url else r.continue_())
        await cx.route('**/*.json*',pq)
        await pg.goto('http://localhost:8765/index.html');await pg.wait_for_timeout(2500);j=pg.frame(name='juego');cdp=await cx.new_cdp_session(pg)
        async def toca(q,n=0,ms=450):
            e=j.locator(q).nth(n);await e.wait_for(state='visible',timeout=30000);await e.scroll_into_view_if_needed();r=await e.bounding_box();await pg.touchscreen.tap(r['x']+r['width']/2,r['y']+r['height']/2);await pg.wait_for_timeout(ms)
        async def dedo(x,y,dx,dy):
            await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
            for i in range(1,16):
                await cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*i/15,'y':y+dy*i/15}]});await pg.wait_for_timeout(16)
            await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});await pg.wait_for_timeout(500)
        N=[0]
        async def f(n): await pg.wait_for_timeout(250);await pg.screenshot(path=f'/home/claude/ref/m-{n}.png')
        await pg.evaluate('()=>{window.trabar=()=>{}}');await toca('.ib');await toca('[data-act=nmModo][data-v=mc]')
        await toca('.bv-pk[data-v=sudamerica]');await toca('[data-act=bvBajar]');await j.wait_for_selector('.mc-dt',timeout=30000)
        await j.fill('.mc-form input','Bruno');await toca('[data-act=mcAClub]');await toca('[data-act=mcVerClubes]');await toca('[data-act=mcFirma]');await toca('[data-act=mcFirma]');await f('sem')
        mide='''()=>{const o=[];for(const e of document.querySelectorAll('#rueda,#vista *')){const c=getComputedStyle(e);if(!/auto|scroll/.test(c.overflowY)||e.clientHeight<60)continue;if(e.scrollHeight>e.clientHeight+4){const r=e.getBoundingClientRect();o.push([e.id||e.className,Math.round(r.x+r.width*.5),Math.round(Math.max(r.y,0)+Math.min(r.height,innerHeight-Math.max(r.y,0))*.6),e.scrollWidth-e.clientWidth,e.scrollTop]);}}return o}'''
        for t in ['mcEq','mcMerc','ligas','copas','mcCan','mcClub']:
            await toca(f'[data-act=tab][data-v={t}]');await f(t)
            for q in await j.evaluate(mide):
                # dónde cae en la pantalla parada: x = ancho - y del juego, y = x del juego
                await dedo(390-q[2],q[1],120,0);r=[x for x in await j.evaluate(mide) if x[0]==q[0]];print(t,q[0][:24],'se mueve' if r and r[0][4]>q[4]+40 else 'NO se mueve',q[4],r[0][4] if r else '-', 'sobra al costado %d'%q[3] if q[3]>0 else '')
            await j.evaluate("()=>scrollTo(0,0)")
        await toca('[data-act=jugar]');await f('previa');await toca('[data-act=pvIr]');await toca('[data-act=pvCam]');await f('cam')
        for q in await j.evaluate(mide): await dedo(390-q[2],q[1],120,0);r=[x for x in await j.evaluate(mide) if x[0]==q[0]];print('cambios',q[0],q[4],r[0][4] if r else '-',q[3])
        await pg.evaluate("()=>document.fullscreenElement&&document.exitFullscreen()");await pg.wait_for_timeout(300)
        await pg.set_viewport_size({'width':844,'height':390});await pg.wait_for_timeout(400);await f('gira');print('errores',err);await b.close()
asyncio.run(main())
