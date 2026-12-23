# Cerrar y reabrir en medio del partido, de una jugada y con la opción ya elegida: nada se repite ni se pierde
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
async def c(pg,ev,foto):
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]')
    await pg.reload();await pg.wait_for_selector('.mjw .of',timeout=20000);print('a medio crear: vuelve a las ofertas');await pg.click('[data-act=mjFirma]')
    await ev("()=>{S.mj.tec=96;for(const k in S.mj.q)S.mj.q[k]+=9;mjPone();S.mj.pl=null;guardarYa();render()}")
    async def vuelve():
        await pg.reload();await pg.wait_for_timeout(1500);await pg.click('[data-act=seguir]');await pg.wait_for_timeout(2500)
    F="()=>{const p=pvA();return JSON.stringify([p.min,p.gm,p.gr,p.mj.n,p.mj.j.length,p.mj.jg&&[p.mj.jg.J.id,p.mj.jg.J.op.map(o=>o.p),p.mj.jg.u,p.mj.jg.ch]])}"
    await pg.click('[data-act=jugar]');await vuelve();print('previa',await ev("()=>pvA().st"));await pg.click('[data-act=pvIr]');await ev("async()=>{await mjCarga()}")
    ok=0
    for vez in range(12):
        await ev("async()=>{await mjCarga()}")
        # corre hasta que aparece una jugada
        await ev("()=>{const p=pvA();if(!p||p.st!=='viv')return;p.pa=0;p.ent=0;let r;pvCon(()=>{while(p.st!=='fin'&&(r=mjMin(p))!=='jug');});if(p.st==='fin'){p.pa=0;ui.pvf=pvCierra();}render();}")
        if await ev("()=>!pvA()"):
            await pg.click('[data-act=pvSeg]')
            if await pg.query_selector('.mj-le'): await pg.click('[data-act=mjCura]')
            await ev("()=>{ui.tab='mcSem';ui.rev=null;render()}");await pg.click('[data-act=jugar]')
            if await ev("()=>!pvA()"): continue
            await pg.click('[data-act=pvIr]');continue
        await pg.wait_for_timeout(300);await ev("()=>guardarYa()");a=await ev(F);await vuelve();b=await ev(F);print('en la jugada: igual al volver',a==b, 'en pantalla',await pg.query_selector('#mjj .jg-op .btn') is not None)
        B=await pg.query_selector_all('#mjj .jg-op .btn');await B[0].click();await pg.wait_for_timeout(500);x=await ev(F);sale=await ev("()=>{const g=pvA().mj.jg;return g&&g.u<g.J.op[0].p}")
        await vuelve();z=await ev(F);print('  eligió y cerró: sale',sale,'| antes',x,'| después',z);ok+=1
        if ok>=3: break
    # en medio del partido, sin jugada
    print('en el partido',await ev("()=>{const p=pvA();return p&&[p.min,p.st]}"))
corre(c)
