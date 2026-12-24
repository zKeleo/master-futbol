import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    async def f(n): await pg.wait_for_timeout(300);await pg.screenshot(path='/home/claude/ref/r-'+n+'.png')
    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');for(let i=0;i<9;i++)jugarFecha();S.mc.dt.es='cerrojo';ui.rev=null;ui.tab='mcSem';render()}");print(await ev("()=>[tiHay(),tiAds(),tiQueda()]"))
    for i in range(14):
        await pg.click('[data-act=jugar]')
        if not await pg.query_selector('[data-act=pvIr]'): await ev("()=>{ui.rev=null;ui.tab='mcSem';render()}");continue
        await pg.click('[data-act=pvIr]');await pg.click('[data-act=pvFin]');await pg.wait_for_timeout(100)
        if await pg.query_selector('[data-act=tiRep]'): break
        await pg.click('[data-act=pvSeg]');
        if not await ev("()=>!!pvA()"): await ev("()=>{ui.rev=null;ui.tab='mcSem';render()}")
        else: await pg.click('[data-act=pvYa]');await pg.click('[data-act=pvSeg]');await ev("()=>{ui.rev=null;ui.tab='mcSem';render()}")
    await f('fin');O="()=>{const l=mcLiga(),F=S.se.fecha;return JSON.stringify(S.se.ligas[l.id].rounds[F-1].filter(m=>!mcMio(m[0])&&!mcMio(m[1])).map(m=>m.slice(0,4)).sort())}"
    a=await ev(O);f0=await ev("()=>S.se.fecha");await pg.click('[data-act=tiRep]');await pg.wait_for_timeout(3600);await f('previa');print('repite: fecha',f0,'->',await ev("()=>[S.se.fecha,!!pvA(),tiQueda()]"))
    await pg.click('[data-act=pvEq]');await pg.click('[data-act=mcFor][data-v="4-4-2"]');await pg.click('[data-act=jugar]');await pg.click('[data-act=pvIr]');await pg.click('[data-act=pvFin]');await pg.wait_for_timeout(200)
    print('los otros iguales',a==await ev(O),await ev("()=>[S.se.fecha,S.mc.f,tiQueda(),tiPuede()]"));await f('fin2');await pg.click('[data-act=pvSeg]');await f('tabla');print(await ev("()=>[ui.tab,S.mc.bal]"))
""",'URU','sudamerica'))
