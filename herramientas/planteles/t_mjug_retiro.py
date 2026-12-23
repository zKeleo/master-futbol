# El retiro (a los 34 si querés, a los 39 como mucho), una partida sin paquete y las partidas de los otros modos
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
async def c(pg,ev,foto):
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]')
    G="while(!(S.se.fin&&mjEdad()>=%d)){while(!S.se.fin)jugarFecha();if(mjEdad()>=%d)break;const O=S.mj.of||[];O.length?mjFirma(O[0]):nuevaTemporada();}ui.rev=null;ui.tab='temporada';render();"
    await ev("()=>{"+G%(33,33)+"}");print('33: botón de retirarse',bool(await pg.query_selector('[data-act=mjRet]')));await foto('r33')
    await ev("()=>{const O=S.mj.of||[];O.length?mjFirma(O[0]):nuevaTemporada();"+G%(34,34)+"}");await foto('r34');await pg.click('[data-act=mjRet]');await foto('r34b')
    g=await ev("()=>JSON.stringify(S)")
    await pg.click('[data-act=mjRet]');await foto('retiro');print('se retiró',await ev("()=>JSON.stringify([S.mj.ret,S.mj.his.length,ui.tab])"))
    for k in ['mcSem','mjYo','mjEq','ligas','copas','mjCar']: await pg.click(f'#tabs [data-v={k}]');await pg.wait_for_timeout(80)
    await pg.reload();await pg.wait_for_timeout(1500);await pg.click('[data-act=seguir]');await pg.wait_for_timeout(400);print('al volver',await ev("()=>[ui.tab,S.mj.ret.e]"));await pg.click('[data-act=mjOtra]');await foto('retiro2')
    # hasta los 39: obligatorio
    await ev("()=>{S=normalizar(JSON.parse("+__import__('json').dumps(g)+"));PLANT.clear();CLAS_DE=null;ui.partidas=false;const O=S.mj.of||[];O.length?mjFirma(O[0]):nuevaTemporada();"+G%(39,39)+"}");await foto('r39');await pg.click('[data-act=mjSigue]');print('39:',await ev("()=>JSON.stringify([S.mj.ret,mjJ()[5]])"))
    # sin paquete: clubes inventados
    await ev("()=>{PT.l=PT.l.slice(0,1);ui.tab='inicio';ui.partidas=false;S=inicial();S.gid='p9';armarTemporada();ui.nm=true;render()}");await pg.click('[data-act=nmModo][data-v=mj]');await pg.wait_for_timeout(300)
    await pg.click('[data-act=bvSin]');await pg.wait_for_timeout(200);b=await pg.query_selector('[data-act=crAzar]');print('al azar',bool(b))
    if b:
        await b.click();await pg.wait_for_selector('.mj-cr');await pg.fill('.mj-da input','Nico Paz');await pg.click('[data-act=mjPu][data-v="0"]');await pg.click('[data-act=mjSeg1]');await foto('inv1');await pg.click('[data-act=mjFirma]');await foto('inv2')
        await pg.click('#tabs [data-v=mjYo]');await foto('inv3');print(await ev("()=>{let n=0;for(let y=0;y<2;y++){while(!S.se.fin){jugarFecha();n++;}const O=S.mj.of||[];O.length?mjFirma(O[0]):nuevaTemporada();}return JSON.stringify([n,S.mj.his])}"))
corre(c)
