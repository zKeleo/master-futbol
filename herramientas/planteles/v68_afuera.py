# los botones de importar, guardar, comunidad y borrar, tocando
import sys,asyncio,json,hashlib,os
from playwright.async_api import async_playwright
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'))
P='/home/claude/creador/web/plantillas/pais-dos-divisiones.json';M='/home/claude/mundo-completo/mundo-completo.json'
async def m():
    html=open('/home/claude/r68/index.html').read().replace('let grande=false;','window.__t=c=>eval(c);let grande=false;')
    chico=open(P,'rb').read();hu=hashlib.sha256(chico).hexdigest()
    lista={'paquetes':[{'id':'pais','nombre':'País de prueba','autor':'Caro','link':'https://raw.githubusercontent.com/a/b/main/p.json','peso':len(chico),'huella':hu,'clubes':16,'paises':1},{'id':'otro','nombre':'Cambiado sin avisar','autor':'Leo','link':'https://raw.githubusercontent.com/a/b/main/p.json','peso':len(chico),'huella':'0'*64,'clubes':16,'paises':1}],'bloqueadas':[]}
    async with async_playwright() as p:
        b=await p.chromium.launch();cx=await b.new_context(viewport={'width':W,'height':H},service_workers='block');pg=await cx.new_page();err=[]
        pg.on('pageerror',lambda e:err.append(str(e)))
        async def red(r):
            u=r.request.url;h={'access-control-allow-origin':'*'}
            if u.endswith('comunidad.json'): await r.fulfill(body=json.dumps(lista),content_type='application/json',headers=h)
            elif u.endswith('/p.json'): await r.fulfill(body=chico,content_type='application/json',headers=h)
            else: await r.abort()
        async def idx(r): await r.fulfill(body=html,content_type='text/html')
        await pg.route(lambda u:u.startswith('https://'),red);await pg.route('**/index.html',idx);await pg.goto('http://localhost:8765/index.html');await pg.wait_for_selector('.in-bt')
        ev=lambda q:pg.evaluate('q=>__t(q)()',q)
        est="()=>({pk:ui.pk&&ui.pk.v,err:ui.pk&&ui.pk.err,lista:ui.pk&&(ui.pk.lista||[]).map(x=>x.nombre),nombre:S.pack.nombre,eq:Object.keys(S.teams).length,pt:PT.l.length})"
        async def foto(n): await pg.wait_for_timeout(500);await pg.screenshot(path=f'/home/claude/r68/a-{n}-{W}.png')
        async def archivo(f):
            async with pg.expect_file_chooser() as fc: await pg.click('[data-act=pkArchivo]')
            await (await fc.value).set_files(f)
        await pg.click('[data-act=paNueva]');await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_selector('.pk-mu')
        await pg.click('[data-act=pkImp]');await foto('importar')
        open('/tmp/roto.json','w').write('{"hola":1}');await archivo('/tmp/roto.json');await pg.wait_for_timeout(1500);print('roto',await ev(est));await foto('roto')
        await pg.fill('[data-pk=link]','http://192.168.0.1/x.json');await pg.click('[data-act=pkLink]');await pg.wait_for_timeout(1200);print('link local',await ev(est))
        await archivo(M);await foto('bajando');await pg.wait_for_selector('[data-act=pkGuarda]',timeout=90000);await foto('mundo');print('mundo',await ev(est))
        await pg.click('[data-act=pkGuarda]');await pg.wait_for_selector('.pk-li .pk-f',timeout=60000);await foto('guardado');print('guardado',await ev(est))
        await pg.click('[data-act=pkCom]');await pg.wait_for_timeout(800);await foto('comunidad');await pg.click('[data-act=pkBaja] >> nth=1');await pg.wait_for_timeout(2500);print('huella mala',await ev(est));await foto('huella')
        await pg.click('[data-act=pkBaja] >> nth=0');await pg.wait_for_selector('[data-act=pkEmpieza]',timeout=30000);await foto('decomu');await pg.click('[data-act=pkEmpieza]');await pg.wait_for_timeout(4000);print('empezó',await ev(est));await foto('empezo')
        await ev("()=>{PT.l=PT.l.slice(0,1);Object.assign(ui,{tab:'inicio',pk:null,nm:true,panel:null});render()}");await pg.click('[data-act=nmModo][data-v=mc]');await pg.wait_for_selector('.pk-li .pk-f');await pg.click('.pk-li .pk-f');await pg.click('[data-act=pkJugar]');await pg.wait_for_timeout(9000);print('mundo en Mi club',await ev(est));await foto('mc')
        await ev("()=>{PT.l=PT.l.slice(0,1);Object.assign(ui,{tab:'inicio',pk:null,nm:true,panel:null});render()}");await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_selector('.pk-li .pk-f');await pg.click('.pk-li .pk-f');await pg.click('[data-act=pkBorra]');await foto('seguro');await pg.click('[data-act=pkBorra]');await pg.wait_for_timeout(1200);print('borrado',await ev(est))
        print('errores',err[:5]);await b.close()
asyncio.run(m())
