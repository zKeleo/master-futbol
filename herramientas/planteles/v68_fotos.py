import sys,asyncio;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
W,H=(int(x) for x in sys.argv[1].split('x'))
async def m():
    html=open('/home/claude/r68/index.html').read()
    async with async_playwright() as p:
        b,pg,err=await B.abre(p,W,H)
        async def idx(r): await r.fulfill(body=html.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
        await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.reload();await pg.wait_for_selector('.in-bt')
        ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
        async def foto(n):
            await pg.wait_for_timeout(500);await pg.screenshot(path=f'/home/claude/r68/{n}-{W}.png');x=await pg.evaluate(B.MIRA);print(n,x or 'bien',await pg.evaluate("()=>document.documentElement.scrollHeight-innerHeight"))
        await ev("()=>{ui.tab='inicio';ui.pk={v:'elegir',lista:[{id:'a',nombre:'Liga de los Barrios',autor:'Tano_93',peso:3.3e6,paises:4,torneos:9,clubes:96,jugadores:2304,descripcion:'Torneos de barrio con ascensos y una copa que juegan todos. Clubes, planteles y escudos dibujados por mí.',escudos:MURO.slice(5,17)},{id:'b',nombre:'Copa Galáctica',autor:'Sofi',peso:1.2e6,escudos:[MURO[8]]},{id:'c',nombre:'Mi mundo',mio:1,peso:6.4e5,escudos:[MURO[13]]}]};render()}");await foto('1-elegir')
        await pg.click('[data-act=pkImp]');await foto('1b-importar');await pg.click('[data-act=pkImp]');await pg.click('.pk-f[data-v=a]');await foto('1c-otro');await pg.click('[data-act=pkVer]');await foto('2-ver')
        print(await ev("async()=>{const r=await cdpNuevo('mundo',{nombre:'Mi mundo'});ui.pk={v:'crear'};render();return r}"));await foto('3-crear')
        await pg.click('[data-act=pkPega]');await pg.fill('[data-pk=lista]','Los Teros\nUnión del Puerto\nSan Roque');await foto('3b-pegar');await pg.click('[data-act=pkPone]');await foto('3c-puestos')
        await pg.click('.pk-cl .pk-f >> nth=0');await foto('4-club');await pg.click('[data-act=pkEst][data-v=x]');await foto('4b-banda')
        await pg.click('.pkl .btn[data-act=pkAtras]');await pg.click('.tabs [data-v=torneos]');await foto('5-torneos');await pg.select_option('[data-pk="t.modelo"]',index=3);await foto('5b-modelo');await pg.click('[data-act=pkTorMas]');await foto('5c-nuevo');await pg.click('[data-act=pkTorN][data-v=copa]');await foto('5d-copa')
        await pg.click('.tabs [data-v=clasicos]');await pg.click('[data-act=pkClaMas]');await foto('6-clasicos');await pg.click('.tabs [data-v=datos]');await pg.wait_for_timeout(900);await foto('7-datos');await pg.click('.top [data-act=pkComparte]');await foto('8-compartir');await pg.click('[data-act=pkArma]');await pg.wait_for_timeout(3500);await foto('8b-listo')
        await ev("()=>{ui.pk={v:'elegir',com:1,lista:[],comu:[{id:'x',nombre:'Liga de los Barrios',autor:'Tano_93',peso:3.3e6,hu:'1',escudos:[MURO[9]]},{id:'y',nombre:'Fútbol 1930',autor:'Martín L.',peso:9e5,hu:'2',escudos:[MURO[12]]}]};render()}");await foto('1e-comunidad')
        await ev("()=>{ui.pk={v:'crear'};render()}");await pg.click('.tabs [data-v=clubes]');await pg.click('[data-act=pkCsv]');await foto('9-planilla');await pg.click('.pk-bs [data-act=pkCsv]');await pg.click('[data-act=pkComp]');await pg.wait_for_timeout(500);await foto('9b-completar');await pg.click('[data-act=pkProbar]');await foto('9c-probar')
        await pg.click('.top [data-act=pkProbar]');await pg.click('.pk-cl .pk-f >> nth=1');await pg.click('[data-act=pkPegaJ]');await pg.fill('[data-pk=lista]','Bruno Sosa, delantero, 24, 78\nTomás Vera; arquero; 30; 71\nIván Cruz');await foto('10-pegaj');await pg.click('[data-act=pkPoneJ]');await foto('10b-puestos');await pg.click('[data-act=pkJug] >> nth=0');await foto('10c-jugador')
        await pg.fill('[data-pk="j.n"]','<img src=x onerror=alert(1)>');await pg.press('[data-pk="j.n"]','Tab');await pg.wait_for_timeout(200);print('nombre con código',await pg.input_value('[data-pk="j.n"]'))
        await pg.click('.pkl .casa');await pg.click('.pkc .casa');await pg.wait_for_timeout(600);await foto('11-vuelve');await pg.click('[data-act=pkCrear]');await foto('12-arrancar');await pg.click('[data-act=pkNuevo][data-v=cero]');await pg.wait_for_timeout(900);await foto('12b-cero')
        await pg.click('[data-act=pkProbar]');await pg.click('[data-act=pkJuega]');await pg.wait_for_timeout(900);print('jugando',await ev("()=>[ui.pk,S.pack.nombre,Object.keys(S.teams).length,ligas()[0].name]"))
        await ev("()=>{ui.pk={v:'elegir',lista:[]};render()}");await foto('1d-vacio')
        print('errores',err[:4]);await b.close()
asyncio.run(m())
