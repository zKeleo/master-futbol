# recorrido real: del inicio a jugar, en los tres modos, con el mundo inventado y con uno propio
import sys,asyncio;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'))
async def m():
    html=open('/home/claude/r68/index.html').read().replace('let grande=false;','window.__t=c=>eval(c);let grande=false;')
    async with async_playwright() as p:
        b=await p.chromium.launch();cx=await b.new_context(viewport={'width':W,'height':H},service_workers='block');pg=await cx.new_page();err=[]
        pg.on('pageerror',lambda e:err.append(str(e)));pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        async def idx(r): await r.fulfill(body=html,content_type='text/html')
        await pg.route('https://**',lambda r:asyncio.ensure_future(r.abort()));await pg.route('**/index.html',idx);await pg.goto('http://localhost:8765/index.html')
        try: await pg.wait_for_selector('.in-bt',timeout=60000)
        except Exception: print('no abre',err[:3]);await pg.screenshot(path='/home/claude/r68/f-noabre.png');return
        ev=lambda q:pg.evaluate('q=>__t(q)()',q)
        est="()=>({pk:ui.pk&&ui.pk.v,err:ui.pk&&ui.pk.err,nombre:S.pack.nombre,eq:Object.keys(S.teams).length,sin:S.sinElegir,mc:!!S.mcN,mj:!!S.mjN,pt:PT.l.length,gid:S.gid})"
        async def foto(n): await pg.wait_for_timeout(600);await pg.screenshot(path=f'/home/claude/r68/f-{n}-{W}.png')
        for i,mo in enumerate(('sim','mc','mj')):
            if i: await ev("()=>{PT.l=[];}");await ev("()=>{Object.assign(ui,{tab:'inicio',pk:null,nm:true,cambiaPack:false,panel:null});render()}")
            else: await pg.click('[data-act=paNueva]')
            await pg.click(f'[data-act=nmModo][data-v={mo}]');await pg.wait_for_selector('.pk-mu');await foto('elegir-'+mo)
            if mo=='mc':
                await pg.click('[data-act=pkCrear]');await pg.click('[data-act=pkNuevo][data-v=cero]');await pg.wait_for_selector('[data-act=pkProbar]');await pg.click('[data-act=pkSale]');await pg.wait_for_selector('.pk-li .pk-f');await pg.click('.pk-li .pk-f');await foto('propio')
            await pg.click('[data-act=pkJugar]');await pg.wait_for_timeout(1500);await foto('despues-'+mo);print(mo,await ev(est))
        print('errores',err[:5]);await b.close()
asyncio.run(m())
