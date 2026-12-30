# En Mi jugador no se decide nada de técnico: ni en la previa, ni en el entretiempo, ni en ninguna pestaña. bash probar.sh t_mjsolo.py [ANCHOxALTO]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'))
# los botones que son del técnico
TEC="()=>[...document.querySelectorAll('[data-act]')].map(e=>e.dataset.act).filter(a=>/^(pv(Eq|Act|Du|La|Ab|El|Ch|Cam|No|Des|S|E)|mc(Ju|Sup|For|Auto|Cambiar|Otra|Buscar)|est[A-Z]\\w*|cv[A-Z]\\w*|mrc\\w*|ct[A-Z]\\w*|rn[A-Z]\\w*|su[A-Z]\\w*|ec[A-Z]\\w*|can[A-Z]\\w*|rt[A-Z]\\w*|ti[A-Z]\\w*)$/.test(a))"
mal=[]
async def c(pg,ev,foto):
    async def mira(n,m=True):
        await foto('solo-'+n,m);x=await ev(TEC);print(n,'bien' if not x else 'MAL '+str(sorted(set(x))))
        if x: mal.append(n)
    await ev("()=>{prMira=()=>false}")
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]')
    await ev("()=>{S.mj.tec=96;for(const k in S.mj.q)S.mj.q[k]+=9;mjPone();S.mj.pl=null;S.config.ritmo='todos';render()}");await mira('semana')
    for k in ('mjYo','mjEq','ligas','copas','mjCar','mjVit'): await pg.click(f'#tabs [data-v={k}]');await mira(k,k[0]=='m')
    await ev("()=>{ui.panel={t:'equipo',id:S.mc.club};render()}");await mira('ficha',False);await ev("()=>{ui.panel=null;ui.tab='mcSem';render()}")
    await pg.click('[data-act=jugar]');await mira('previa');await pg.click('[data-act=pvIr]');vio=0
    for i in range(1500):
        await pg.wait_for_timeout(100)
        if await pg.query_selector('.mj-fn'): break
        if await ev("()=>!!(pvA()&&pvA().ent&&pvA().pa)"):
            await mira('entretiempo');a=await ev("()=>JSON.stringify([pvA().fo,pvA().on,pvA().es])")
            # aunque llegara el toque, no pasa nada
            for x,v in (('pvAb','fo'),('pvEl','5-3-2'),('pvCh','calma'),('pvLa','1'),('pvAct','1'),('pvCam','')): await ev(f"()=>{{pvAct('{x}','{v}');render()}}")
            assert a==await ev("()=>JSON.stringify([pvA().fo,pvA().on,pvA().es])") and not await ev("()=>!!(ui.pvc||pvA().ch||pvA().la||pvA().act)"),'un botón del técnico hizo algo'
            await pg.click('[data-act=pvPau]');vio=1;continue
        if not vio and i==25: await mira('vivo')
        if await pg.query_selector('#mjj .jv-elige'):
            B=await pg.query_selector_all('#mjj .jg-op .btn')
            if B: await B[i%len(B)].click();await pg.wait_for_timeout(300)
        elif await pg.query_selector('#mjj .jv-fin'): await pg.wait_for_timeout(600);await pg.click('#mjj [data-jug=sigue]')
        elif await pg.query_selector('[data-pnl]'): await pg.click('[data-pnl]')
        elif await pg.query_selector('[data-act=pvPau].prim'): await pg.click('[data-act=pvPau]')
    assert vio,'no llegó al entretiempo'
    await mira('final');print('TODO BIEN' if not mal else 'HAY COSAS DE TÉCNICO EN: '+', '.join(mal))
corre(c,W,H)
