# los dos extra: escondidos, con candado, abiertos, jugados con toques y recargados a mitad
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_retos_base import corre,F
W=int(sys.argv[1]) if len(sys.argv)>1 else 844;H=390 if W==844 else 720;PQ=sys.argv[2] if len(sys.argv)>2 else 'sudamerica';T=f'x{W}{PQ[:3]}-'
ALTO="(()=>{const e=document.querySelector('.mcw')||document.documentElement;return[e.scrollHeight-e.clientHeight,document.documentElement.scrollWidth-innerWidth]})()"
CORTA="[...document.querySelectorAll('.rt-g b,.rt-g small,.rt-d dd,.rt-d p,.rt-f span,.mc-f span,.mc-c em,.rt-c *,.mc-top *')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').map(e=>e.className+':'+e.textContent.slice(0,30))"
async def cuerpo(pg,ev,foto):
    f=lambda n:foto(T+n);mira=lambda:pg.evaluate(f'[{ALTO},{CORTA}]')
    await pg.click('[data-act=rtLista]');print('sin tienda',await pg.locator('.rt-l button').count(),(await pg.inner_text('.rt-cu')).replace('\n',' '),await mira());await f('sin')
    await pg.evaluate("localStorage.setItem('master-futbol.prueba','1');localStorage.setItem('master-futbol.compras-prueba','{}')");await ev('()=>render()');print('con candado',await pg.locator('.rt-l button').count(),(await pg.inner_text('.rt-cu')).replace('\n',' '),await mira());await f('candado')
    for k in ['mal','diez']:
        await pg.click(f'[data-act=rtVer][data-v={k}]');print(k,await mira(),await pg.locator('.rt-d [data-act=tiAbrir]').count(),await pg.locator('.rt-d [data-act=rtElegir]').count());await f('cand-'+k)
    await pg.evaluate("localStorage.setItem('master-futbol.prueba','1');localStorage.setItem('master-futbol.compras-prueba','{\"n\":1}')");await ev('()=>render()')
    for k in ['mal','diez']:
        await pg.click(f'[data-act=rtVer][data-v={k}]');print(k,'abierto',await mira());await f('abierto-'+k)
        await pg.click('[data-act=rtElegir]');await pg.locator('[data-act=mcClub]').nth(1).click();print('club',await mira());await f('club-'+k)
        await pg.click('[data-act=rtYa]');await pg.wait_for_selector('.mc-sem',timeout=60000);print((await pg.inner_text('.rt-f')).replace('\n',' / '),await mira());await f('sem-'+k)
        await ev("()=>{S.config.ritmo='todos'}")
        for _ in range(4):
            await pg.click('[data-act=jugar]');await pg.click('[data-act=tab][data-v=mcSem]')
        if k=='diez':
            print('sin',await ev("()=>{const k=S.mc.rt.sin;return [k,S.mc.on.includes(k),S.mc.les[k],mcLes(k),mrcOferta(k,true),S.mc.of.length]}"))
            await pg.click('[data-act=tab][data-v=mcEq]');await f('equipo');await ev("()=>{ui.tab='mcMerc';ui.mrcV=true;render()}");await f('vender');print(await ev("()=>[...document.querySelectorAll('.mrc-l .mf')].filter(x=>x.textContent.includes('No juega')).map(x=>[x.textContent,x.disabled])"));await ev("()=>{ui.mrcV=false;ui.tab='mcSem';render()}")
        a=await pg.inner_text('.rt-f');await pg.wait_for_timeout(500);await pg.reload();await pg.wait_for_selector('[data-act=seguir]');await pg.click('[data-act=seguir]');b=await pg.inner_text('.rt-f');print('recarga igual',a==b,b.replace('\n',' / '));await pg.evaluate("localStorage.setItem('master-futbol.prueba','1');localStorage.setItem('master-futbol.compras-prueba','{\"n\":1}')")
        await ev("()=>{for(let y=0;y<6&&!S.mc.rt.fin;y++){for(const j of S.jug[S.mc.club]){j[5]=5;j[6]=9}PLANT.clear();S.teams[S.mc.club].lv=5;mcMejores();while(!S.se.fin&&!S.mc.rt.fin)jugarFecha();if(!S.mc.rt.fin)nuevaTemporada()}ui.tab='mcSem';render()}")
        print(await ev("()=>[S.mc.rt.fin,S.mc.rt.por]"),await mira());await f('perdido-'+k)
        await pg.click('[data-act=rtOtro]');await pg.click('[data-act=rtYa]');await pg.wait_for_timeout(4000)
        if not await pg.query_selector('.rt-f'): print('aviso',await pg.inner_text('.mc-tit p'));await pg.locator('[data-act=mcClub]').nth(0).click();await pg.click('[data-act=rtYa]')
        await pg.wait_for_selector('.rt-f',timeout=60000);print('otra vez',await ev("()=>[S.year,S.mc.rt.k,nombre(S.mc.club),S.mc.rt.sin||S.mc.rt.cu]"))
        await ev("()=>{for(let y=0;y<6&&!S.mc.rt.fin;y++){for(const j of S.jug[S.mc.club]){j[5]=98;j[6]=99}PLANT.clear();S.teams[S.mc.club].lv=98;mcMejores();while(!S.se.fin&&!S.mc.rt.fin)jugarFecha();if(!S.mc.rt.fin)nuevaTemporada()}ui.tab='mcSem';render()}")
        print(await ev("()=>[S.mc.rt.fin,S.mc.rt.por]"),await mira());await f('fin-'+k);await ev("()=>{S.mc.rt.fin='si';S.mc.rt.visto=0;render()}")
        await pg.click('[data-act=rtOtro]');await f('lista-'+k)
corre(cuerpo,PQ,W,H)
