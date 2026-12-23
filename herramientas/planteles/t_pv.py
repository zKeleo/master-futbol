import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'));P=f'/home/claude/ref/p{W}-'
exec(arma("""    await pg.set_viewport_size({'width':W,'height':H})
    async def f(n): await pg.wait_for_timeout(350);await pg.screenshot(path=P+n+'.png')
    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');for(let i=0;i<13;i++)jugarFecha();mcMejores();ui.rev=null;ui.tab='mcSem';render()}");await f('sem')
    await pg.click('.mc-top [data-act=jugar], #top [data-act=jugar]');await f('previa')
    await pg.click('[data-act=pvIr]')
    for i in range(80):
        await pg.wait_for_timeout(300)
        if await ev("()=>pvA()&&pvA().min>=32||!pvA()"): break
    if await pg.query_selector('[data-act=pvNo]'): await pg.click('[data-act=pvNo]')
    await pg.click('[data-act=pvPau]');await f('vivo');await pg.click('[data-act=pvCam]');await f('cam0')
    await pg.click('.cam2 .ju[data-v="7"]');await f('cams');await pg.click('.cb >> nth=0');await f('cam1')
    print('borrador',await ev("()=>[pvA().cam,ui.pvc.on.filter(k=>!pvA().on.includes(k)).length]"));await pg.click('[data-act=pvDes]');print('deshecho',await ev("()=>pvTocado(pvA(),ui.pvc)"));await pg.click('.cam2 .ju[data-v="7"]');await pg.click('.cb >> nth=0');await pg.click('.cam2 .ju[data-v="7"]');await pg.click('.cb.sale');print('volvió el que salía',await ev("()=>pvTocado(pvA(),ui.pvc)"));await pg.click('.cam2 .ju[data-v="7"]');await pg.click('.cb >> nth=0');await pg.wait_for_timeout(200);await pg.click('[data-act=pvNo] >> nth=0')
    print('guardado',await ev("()=>{guardarYa();const p=pvA();return[p.min,p.cam,p.on.length]}"));await pg.wait_for_timeout(500)
    await pg.reload();await pg.wait_for_timeout(2500);await f('inicio');await pg.click('.ib[data-act=seguir], [data-act=seguir]');await pg.wait_for_timeout(500);await f('vuelve');print('sigue en',await ev("()=>pvA()&&[pvA().min,pvA().cam]"))
    bb=await pg.query_selector('[data-act=pvPau].prim')
    if bb: await bb.click()
    await pg.click('[data-act=pvAct][data-v="1"]')
    ya=set()
    for i in range(200):
        await pg.wait_for_timeout(300)
        q=await pg.query_selector('.fg')
        if q:
            k='contra' if 'c' in (await q.get_attribute('class')).split() else 'gol'
            if k not in ya: ya.add(k);print('festejo',k);await f(k)
        if await pg.query_selector('[data-act=pvNo]'): await pg.click('[data-act=pvNo] >> nth=0')
        if await ev("()=>pvA()&&pvA().ent&&pvA().pa"): print('entretiempo',await ev("()=>[document.querySelector('.pt-r small').textContent,pvA().ev.slice(-2).map(e=>mTx(e[0])+' '+e[3])]"));await f('ent');await pg.click('[data-act=pvPau]')
        if await ev("()=>!pvA()"): break
    await f('fin');print('fin',await ev("()=>ui.pvf&&[ui.pvf.gm,ui.pvf.gr,S.se.fecha,ui.pvf.go.map(g=>mTx(g[3])),ui.pvf.ev.slice(-3).map(e=>mTx(e[0])+' '+e[3]),Object.keys(SON),sonC&&sonC.state]"));await pg.click('[data-act=pvSeg]');await f('tabla');print('tab',await ev("()=>[ui.tab,!!ui.pvf,S.se.fecha]"))
""",'URU','sudamerica'))
