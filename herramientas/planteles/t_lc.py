# primero la liga y después la copa, con toques
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    n=0
    async def f(t): 
        await pg.wait_for_timeout(350);await pg.screenshot(path='/home/claude/ref/l-'+t+'.png')
    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');S.mc.fuera=false;while(!S.se.fin)jugarFecha();S.mc.club=Object.values(S.teams).filter(t=>t.p==='URU').sort((a,b)=>b.lv-a.lv)[0].id;S.mc.hasta=S.year+3;S.mc.fuera=false;S.mc.ofs=[];mcMejores();nuevaTemporada();let n=0;while(n++<50){pvLlaves();if(copasAparte(S.se.fecha+1).length)break;jugarFecha();}ui.rev=null;ui.tab='mcSem';render()}");await f('1sem')
    await pg.click('[data-act=jugar]');print('1',await ev("()=>[nomComp(pvA().c),S.se.fecha]"));await pg.click('[data-act=pvIr]');await pg.click('[data-act=pvFin]');await f('2fin');await pg.click('[data-act=pvSeg]');await pg.wait_for_timeout(1500);await f('3liga')
    print('en la liga',await ev("()=>[ui.tab,S.se.fecha,S.se.cop,Object.keys(ui.rev.shown).length]"));await pg.click('[data-act=tab][data-v=mcSem]');await f('4sem2');await pg.click('[data-act=tab][data-v=copas]');await f('4copas')
    await ev("()=>guardarYa()");await pg.wait_for_timeout(500);await pg.reload();await pg.wait_for_timeout(2500);await pg.click('[data-act=seguir]');await pg.wait_for_timeout(300)
    await pg.click('[data-act=jugar]');print('2',await ev("()=>[nomComp(pvA().c),S.se.fecha]"));await f('5previa');await pg.click('[data-act=pvIr]');await pg.click('[data-act=pvFin]');await f('6fin');await pg.click('[data-act=pvSeg]');await f('7copa');print('en la copa',await ev("()=>[ui.tab,nomComp(ui.copa),S.se.fecha,S.se.cop]"));print(await ev("()=>document.querySelector('[data-act=jugar]').textContent"))
""",'URU','sudamerica'))
