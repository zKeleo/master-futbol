# Una partida guardada con la versión publicada abre en la nueva y se juega un año más. python3 t_guardadas.py [ref de git]
import sys,subprocess,asyncio,json;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
REF=sys.argv[1] if len(sys.argv)>1 else 'origin/main'
async def m():
    vieja=subprocess.run(['git','-C','/home/claude/master-futbol','show',REF+':index.html'],capture_output=True,text=True).stdout;T={}
    async with async_playwright() as p:
        for modo in('mc','mj'):
            for cual in('vieja','nueva'):
                b,pg,err=await B.abre(p,844,390);ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
                if cual=='vieja':
                    async def idx(r): await r.fulfill(body=vieja.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
                    await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.reload();await pg.wait_for_selector('.in-bt')
                    await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await pg.click('[data-act=nmModo][data-v=mj]');await pg.wait_for_selector('.bv-pk[data-v=sudamerica]');await pg.click('.bv-pk[data-v=sudamerica]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.mj-cr',timeout=60000)
                    await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:9,nu:9});mjPrimeras();mjArranca(S.mjN.of[0]);"+("" if modo=='mj' else "S.jug[S.mc.club]=S.jug[S.mc.club].filter(j=>!j[13]);delete S.mj;PLANT.clear();S.mc.can=null;S.mc.hasta=2099;canIni();canSubir(S.mc.can[0]);mcMejores();")+"if(S.mj){for(const q in S.mj.q)S.mj.q[q]=90;mjPone();}let n=0;while(n++<(S.mj?200:20)&&!(S.mj&&S.mj.sl)){if(S.mj){S.mj.le=null;S.mc.les={};}jugarFecha();}ui.rev=null}")
                    T[modo]=await ev("()=>partidaTxt()");print(modo,'guardada con',REF,len(T[modo]),'convocado' if modo=='mj' and await ev("()=>!!S.mj.sl") else '')
                else:
                    await ev("t=>{S=normalizar(JSON.parse(t));PLANT.clear();if(S.jug)S.jugN=1;ui.tab='mcSem';render()}",T[modo]);await pg.wait_for_timeout(500);await pg.screenshot(path=f'/home/claude/ref/mjug-vieja-{modo}.png')
                    for t in(('mcSem','mcEq','mcMerc','mcCan','mcClub','copas','ligas') if modo=='mc' else ('mcSem','mjYo','mjEq','mjCar','copas','ligas')): await ev("t=>{ui.tab=t;render()}",t);await pg.wait_for_timeout(60)
                    if modo=='mj': await ev("()=>{ui.tab='mcSem';render()}");await pg.click('#top .prim');await pg.wait_for_selector('.sl');await pg.click('[data-act=mjIrS]');await pg.wait_for_selector('[data-act=pvIr],[data-act=mjIrS]')
                    if modo=='mj' and not await pg.query_selector('[data-act=pvIr]'): await pg.click('[data-act=mjIrS]')
                    if modo=='mj': await pg.click('[data-act=pvIr]');await pg.click('[data-act=pvFin]');await pg.click('[data-act=pvSeg]');await pg.wait_for_timeout(200)
                    print(modo,'abre en la nueva;',await ev("()=>{let n=0;const y=S.year;if(pvA()){pvSolo(pvA());pvCierra();pvSigue();}while(S.year<y+2&&n++<200){if(S.mj&&S.mj.sl)slSimula();if(S.mc.dec)decElige('mala');if(S.se.fin){if(S.mj)S.mj.of=[];nuevaTemporada();}else jugarFecha();ui.rev=null;}ui.tab='mcSem';render();return [S.year,S.se.fecha,S.mc.can&&S.mc.can.length,S.mj&&S.mj.ci&&S.mj.ci.w,!!S.mc.prb]}"),'errores',err[:4])
                await b.close()
asyncio.run(m())
