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
        import base64,io;from PIL import Image as I;im=I.new('RGB',(300,300),(20,120,60));im.paste((250,220,40),(0,100,300,200));im.save('/tmp/tela.png')
        async def archivo(sel):
            async with pg.expect_file_chooser() as fc: await pg.click(sel)
            await (await fc.value).set_files('/tmp/tela.png');await pg.wait_for_timeout(900)
        await ev("async()=>{await cdpNuevo('mundo',{nombre:'Mi mundo'});ui.pk={v:'crear'};render()}");await pg.wait_for_timeout(300)
        await pg.click('.pk-cl .pk-f >> nth=1');await pg.click('[data-act=pkCs][data-v=ropa]');await foto('r1-titular');await pg.click('[data-act=pkEst][data-v=i]');await foto('r1b-seis')
        await pg.evaluate("()=>{const e=document.querySelector('[data-pk=\"ro.sh\"]');e.value='#c8102e';e.dispatchEvent(new Event('change',{bubbles:true}))}");await pg.click('[data-act=pkSu][data-v="1"]');await foto('r2-sin');await pg.click('[data-act=pkSuN]');await foto('r2b-suplente');await pg.click('[data-act=pkEst2][data-v=x]');await foto('r2c-banda');await archivo('[data-act=pkTela]');await foto('r3-tela')
        print('ropa',await ev("()=>{const t=cdpT(ui.pk.club);return[t.ropa,t.k2,(t.tela2||'').length,ui.pk.err]}"))
        await pg.click('[data-act=pkCs][data-v=ficha]');await pon('dt','Tito Pizarrón');await foto('r4-ficha');await pg.click('[data-act=pkCs][data-v=ini]');await foto('r5-arranque')
        await pon('plata','1,5 M');await pon('socios','20.000');await pon('hin','9000');await eli('i.can','5');await foto('r5b');print(await ev("()=>[cdpT(ui.pk.club).info,ui.pk.err]"))
        await pg.click('[data-act=pkCs][data-v=base]');await pg.click('.pk-ju .pk-f >> nth=4');await pg.click('[data-act=pkJm][data-v="1"]');await foto('r6-contrato');await eli('j.pie','I');await pon('j.con',2029);await pon('j.su','800 mil');await pon('j.val','12.500.000');await pon('j.cl','30 M');await pg.click('[data-act=pkCara][data-v="4"]');await foto('r6b');print(await ev("()=>[cdpT(ui.pk.club).pl[ui.pk.ju],ui.pk.err]"))
        await pg.click('.pkl .casa');await pg.click('.tabs [data-v=paises]');await pg.click('[data-act=pkPaisN]');await pon('pnom','Reino de los Médanos');await pg.click('[data-act=pkPaisMas]');await foto('p1-pais');await eli('p.cont','+');await foto('p1b-cont');await eli('p.cont','Europa');await pg.click('[data-act=pkPs][data-v=ban]');await foto('p2-bandera');await pg.click('[data-act=pkBanD][data-v=v]');await foto('p2b');await archivo('[data-act=pkBan]');await foto('p2c-imagen')
        await pg.click('[data-act=pkPs][data-v=sel]');await foto('p3-seleccion');await eli('s.conf','S');await pon('s.nv',88);await pg.click('[data-act=pkEst3][data-v=r]');await foto('p3b');print(await ev("()=>[CDP.p.H.fichas,ui.pk.err]") if 0 else await ev("()=>{const M=cdpMasPais(ui.pk.pp);return[M.conf,M.nv,M.sel,M.estilo,!!M.img,ui.pk.err]}"))
        await pg.click('.tabs [data-v=ajustes]');await pon('a.cambios',3);await eli('a.mercado','siempre');await foto('q-ajustes');print(await ev("()=>[CDP.p.H.config,ui.pk.err]"))
        print('válido',await ev("()=>validarPack(cdpPack()).slice(0,3)"))
        print('errores',err[:5]);await b.close()
asyncio.run(m())
