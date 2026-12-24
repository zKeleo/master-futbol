# La selección con toques: convocatoria, los dos partidos, volver al club, la carrera y qué pasa si se cierra el juego en el medio. python3 t_sel.py [ANCHOxALTO] [PAIS] [paquete] [puesto] [am: solo amistosos]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
from t_mjug import partido
A=sys.argv;W,H=(int(x) for x in (A[1] if len(A)>1 else '844x390').split('x'));PA=A[2] if len(A)>2 else 'URU';PQ=A[3] if len(A)>3 else 'sudamerica';PU=int(A[4]) if len(A)>4 else 7
EST="()=>JSON.stringify({club:S.mc.club,tec:S.mj.tec.toFixed(2),an:S.mj.an,fecha:S.se.fecha,sel:Object.keys(S.teams).filter(t=>t.startsWith('sel:')),jug:Object.keys(S.jug).filter(t=>t.startsWith('sel:')),yo:Object.values(S.jug).flat().filter(j=>j[13]).length,sl:!!S.mj.sl,se:S.mj.se})"
AM=len(A)>5
async def c(pg,ev,foto):
    if AM: await ev("()=>{ciVentana=()=>'am'}")
    async def ir():
        await pg.click('[data-act=mjIrS]');await pg.wait_for_timeout(120)
        if not await pg.query_selector('[data-act=pvIr]'): await foto('s2tabla');await pg.click('[data-act=mjIrS]')
    await ev("()=>{const h={n:'Mateo Silvera',p:'%s',pu:%d,nu:9,es:0};Object.assign(S.mjN,h);mjPrimeras();mjArranca(S.mjN.of[2]||S.mjN.of[0]);S.mj.te=95;for(const k in S.mj.q)S.mj.q[k]=Math.min(96,S.mj.q[k]+34);S.mj.tec=95;mjPone();S.mj.pl=null;while(S.se.fecha<slFechas()[0]-1){S.mj.le=null;S.mc.les={};jugarFecha();}S.mj.le=null;S.mc.les={};ui.rev=null;S.config.ritmo='todos';render()}"%(PA,PU))
    print('nivel',await ev("()=>[mjJ()[5],slMeVen()]"),'antes',await ev(EST))
    for i in range(5):
        if await ev("()=>!!S.mj.sl"): break
        if await pg.query_selector('.top [data-act=jugar]'): await pg.click('.top [data-act=jugar]')
        if await pg.query_selector('[data-act=pvYa]'): await pg.click('[data-act=pvYa]');await pg.click('[data-act=pvSeg]')
        if await pg.query_selector('.mj-le'): await pg.click('[data-act=mjCura]')
        await pg.wait_for_timeout(300);print('  sin convocar:',await ev("()=>S.mj.sl?'no':[S.se.fecha,slFechas(),tiFalta(mjK()),slMeVen()]"))
    await foto('s1aviso',False);antes=await ev(EST);print('llamado',antes);await pg.click('.top [data-act=jugar]');await foto('s2conv')
    print('rivales',await ev("()=>S.mj.sl.ps.map(x=>[x.r,x.loc,Math.round(fuerzaJ(x.L))]).concat([[S.mj.sl.p,Math.round(fuerzaJ(S.mj.sl.L)),S.mj.sl.L.length]])"))
    await ir();await foto('s3previa');await pg.click('[data-act=pvIr]')
    n=await partido(pg,ev,foto);await foto('s4final');print('jugadas',n,await ev("()=>{const p=ui.pvf;return[p.gm,p.gr,p.mj.fin]}"))
    # cerrar el juego en la pantalla final y volver a abrir
    await ev("()=>{guardarYa();S=normalizar(JSON.parse(partidaTxt()));ui.pvf=null;PLANT.clear();ui.tab='mcSem';render()}");await foto('s5entre')
    await ir();await foto('s6previa2')
    await pg.click('[data-act=pvSale]');await pg.wait_for_timeout(200);assert await pg.query_selector('.sl,.s-p');await ir()
    await pg.click('[data-act=pvIr]');await pg.wait_for_timeout(1500);await pg.click('[data-act=pvInicio]');await foto('s7inicio');await pg.click('[data-act=seguir]');await pg.wait_for_timeout(300)
    await pg.click('[data-act=pvFin]');await foto('s8final2');await pg.click('[data-act=pvSeg]');await pg.wait_for_timeout(300)
    if await pg.query_selector('[data-act=mjTorS]'): await foto('s8tabla2');await pg.click('[data-act=mjTorS]');await pg.wait_for_timeout(200)
    print('despues',await ev(EST));await foto('s9semana')
    if await pg.query_selector('.mj-le'): await pg.click('[data-act=mjCura]')
    await pg.click('#tabs [data-v=mjCar]');await foto('s10carrera')
    # sin tocar nada: se resuelve sola al pasar las fechas, y termina el año
    await ev("()=>{while(!S.se.fin)jugarFecha();ui.rev=null;ui.tab='temporada';render()}");print('fin de año',await ev(EST))
    await ev("()=>{S.mj.of=[];nuevaTemporada();ui.tab='mcSem';render()}");print('otro año',await ev(EST))
if __name__=='__main__': corre(c,W,H,PQ)
