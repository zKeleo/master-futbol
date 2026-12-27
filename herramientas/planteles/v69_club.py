# el creador completo: club, ficha, más, jugador, países y ajustes, tocando. python3 v69.py 844x390
import sys,asyncio;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
W,H=(int(x) for x in sys.argv[1].split('x'))
async def m():
    html=open('/home/claude/r68/index.html').read().replace('let grande=false;','window.__t=c=>eval(c);let grande=false;')
    async with async_playwright() as p:
        b=await p.chromium.launch();cx=await b.new_context(viewport={'width':W,'height':H},service_workers='block');pg=await cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('dialog',lambda d:(err.append('aviso '+d.message),asyncio.ensure_future(d.accept())))
        async def idx(r): await r.fulfill(body=html,content_type='text/html')
        await pg.route('**/index.html',idx);await pg.goto('http://localhost:8765/index.html');await pg.wait_for_selector('.in-bt');await pg.wait_for_timeout(2500)
        ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
        async def foto(n):
            await pg.wait_for_timeout(350);await pg.screenshot(path=f'/home/claude/r68/g-{n}-{W}.png');x=await pg.evaluate(B.MIRA);print(n,x or 'bien',await pg.evaluate("()=>[...document.querySelectorAll('.pk-ed')].map(e=>e.scrollHeight-e.clientHeight)"))
        async def pon(k,v): await pg.fill(f'[data-pk="{k}"]',str(v));await pg.press(f'[data-pk="{k}"]','Tab');await pg.wait_for_timeout(60)
        async def eli(k,v): await pg.select_option(f'[data-pk="{k}"]',v);await pg.wait_for_timeout(60)
        T="()=>{const t=cdpT(ui.pk.club);return t&&{n:t.n,p:t.p,info:t.info,k:t.k,loc:t.loc,fil:t.filial,lv:t.lv,err:ui.pk.err,j:ui.pk.ju!=null&&t.pl[ui.pk.ju],np:t.pl.length}}"
        await ev("async()=>{await cdpNuevo('mundo',{nombre:'Mi mundo'});ui.pk={v:'crear'};render()}");await foto('1-clubes')
        await pg.click('[data-act=pkInv]');await foto('1b-inventar');await pg.click('[data-act=pkInvH][data-v=nombres]');await pg.click('[data-act=pkInvH][data-v=ropa]');await pg.click('[data-act=pkInvH][data-v="3"]');await foto('1c-hecho');await pg.click('.pk-jt [data-act=pkInv]')
        await pg.click('.pk-cl .pk-f >> nth=2');await foto('2-club');await pg.click('[data-act=pkEst][data-v=t]');await foto('2b-tres')
        await pg.click('[data-act=pkCs][data-v=ficha]');await foto('3-ficha')
        for k,v in (('f.completo','Club Atlético de Prueba y Deportes'),('apodo','Los de prueba'),('estadio','Parque del Error'),('cap',23500),('fund',1908),('f.gol','Pepe Goles'),('f.goln',212),('f.tl',7),('f.tc',3)): await pon(k,v)
        await foto('3b-ficha');await pg.click('[data-act=pkCs][data-v=ini]');await pon('lv',81);await eli('f.loc','1.5');print(await ev(T))
        await pg.click('[data-act=pkCs][data-v=mas]');await foto('4-mas');await eli('m.p','ARG');await foto('4b-pais');await pg.select_option('[data-pk="m.liga"]',index=1);await pg.wait_for_timeout(100);print('se mudó',await ev(T));await pg.click('[data-act=pkDeshacer]');await pg.wait_for_timeout(300);print('deshecho',(await ev(T))['p'])
        await pg.click('[data-act=pkClubCopia]');await foto('4c-copia');print('copia',(await ev(T))['n']);await pg.click('[data-act=pkCs][data-v=mas]');await pg.click('[data-act=pkClubSaca]');await foto('4d-seguro');await pg.click('[data-act=pkClubSaca]');await pg.wait_for_timeout(200)
        await pg.click('.pk-cl .pk-f >> nth=0');await pg.click('[data-act=pkJugMas]');await foto('5-jugador')
        for k,v in (('j.n','Óscar de la Prueba Larguísima'),('j.num',99),('j.lv',88),('j.te',93),('j.edad',19),('j.alt',191),('j.pj',120),('j.go',77)): await pon(k,v)
        await eli('j.pu','9');await eli('j.pu2','7');await eli('j.nac','JPN');await foto('5b-jugador');print(await ev(T));await pg.click('[data-act=pkJug][data-v="3"]');await foto('5c-otro');await pg.click('[data-act=pkJugSaca]');await pg.click('.pk-ju .pk-f >> nth=0')
        await pg.click('.pkl .casa');await pg.click('.tabs [data-v=paises]');await foto('6-paises');await pg.click('[data-act=pkPaisN]');await pon('pnom','Reino de los Médanos');await foto('6b-nuevo');await pg.click('[data-act=pkPaisMas]');await eli('p.cont','+');await foto('6c-continente');await pon('p.contn','Atlántida');await foto('6d-listo');print('continentes',await ev("()=>[CDP.p.H.continentes.map(c=>[c[0],c[1].length]),ui.pk.pp,cdpLigas().filter(l=>l.p===ui.pk.pp).map(l=>[l.name,l.teams.length,cdpT(l.teams[0]).n])]"))
        await pg.click('.tabs [data-v=ajustes]');await pg.click('[data-act=pkAjS][data-v=muchas]');await pg.click('[data-act=pkAjE][data-v=movido]');await pg.click('[data-act=pkAjL][data-v=no]');await pon('a.anio',1986);await foto('7-ajustes');print('config',await ev("()=>[CDP.p.H.config,CDP.p.H.anio]"))
        await pg.click('.tabs [data-v=clasicos]');await foto('8-clasicos');await eli('cp','ARG');await pon('cn','Clásico del Río');await foto('8b');await pg.click('[data-act=pkClaMas]');await foto('8c');print('clásico',await ev("()=>CDP.p.H.clasicos.slice(-1).map(c=>[cdpT(c[0]).p,cdpT(c[1]).p,c[2],ui.pk.err])"))
        r=await ev("async()=>{const pk=cdpPack(),e=validarPack(pk);const L=paqLimpia?0:0;return[e.slice(0,3),pk.equipos.length,pk.config,pk.anio]}");print('válido',r)
        print('errores',err[:5]);await b.close()
asyncio.run(m())
