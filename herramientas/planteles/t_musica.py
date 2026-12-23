# la música con una canción de prueba (no va al juego): arranca con un toque, baja en el partido, calla con el gol y se apaga en Configuración
import asyncio,subprocess,sys;sys.path.insert(0,'/home/claude/scripts')
from playwright.async_api import async_playwright
subprocess.run('ffmpeg -y -loglevel error -f lavfi -i sine=frequency=330:duration=20 -b:a 64k /tmp/prueba.mp3',shell=True)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=user-gesture-required']);c=await b.new_context(viewport={'width':844,'height':390},service_workers='block');g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)))
        for hay in('',"'prueba'"):
            h=open('/home/claude/master-futbol/index.html').read().replace('const MUS_HAY=[]','const MUS_HAY=['+hay+']').replace('let grande=false;','window.__t=c=>eval(c);let grande=false;')
            await g.unroute_all()
            async def idx(r):await r.fulfill(body=h,content_type='text/html')
            async def mp(r):await r.fulfill(path='/tmp/prueba.mp3',content_type='audio/mpeg')
            await g.route('**/index.html',idx);await g.route('**/musica/*',mp);await g.goto('http://localhost:8765/index.html');await g.wait_for_selector('.in-bt')
            q=lambda:g.evaluate("()=>__t('mus&&[!mus.a.paused,+mus.g.gain.value.toFixed(2),mus.a.currentTime>0]')")
            print('canciones:',hay or 'ninguna','| antes de tocar',await q());await g.wait_for_timeout(1500);print(await g.evaluate("()=>[document.body.innerText.slice(0,120),!!document.querySelector('.it'),__t('JSON.stringify(PF)')]"));await g.click('[data-act=cfAbre]');await g.wait_for_timeout(1800);print(' sonando',await q(),'filas',await g.evaluate("()=>[...document.querySelectorAll('.cr2 span')].map(e=>e.firstChild.textContent).slice(0,4)"))
            if hay:
                await g.screenshot(path='/home/claude/ref/musica.png');await g.evaluate("()=>__t(\"son('gol')\")");await g.wait_for_timeout(700);print(await g.evaluate("async()=>{const b=await __t('SON.gol');return[b&&b.duration]}"));print(' en el grito',await q());await g.wait_for_timeout(4500);print(' después',await q())
                await g.click('[data-act=cfMus]');await g.wait_for_timeout(600);print(' apagada',await q());await g.click('[data-act=cfSon]');await g.click('[data-act=cfMus]');await g.wait_for_timeout(1700);print(' prendida, con los sonidos apagados',await q())
        print(E);await b.close()
asyncio.run(m())
