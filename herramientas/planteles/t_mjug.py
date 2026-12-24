# Mi jugador, con toques: desde el inicio hasta terminar un año y firmar con otro club. python3 t_mjug.py [ANCHOxALTO] [paquete]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'));PQ=sys.argv[2] if len(sys.argv)>2 else 'sudamerica'
async def partido(pg,ev,foto,sacar=False):
    # mira un partido entero y elige una opción cada vez que se frena
    n=0;vio=set()
    for i in range(1500):
        await pg.wait_for_timeout(120)
        if await pg.query_selector('.mj-fn'): break
        if await pg.query_selector('[data-act=pvPau].prim'):
            if sacar and 'ent' not in vio: vio.add('ent');await foto('6entretiempo')
            await pg.click('[data-act=pvPau]');continue
        if await pg.query_selector('#mjj .jv-elige'):
            if sacar and 'jug' not in vio: vio.add('jug');await foto('6jugada',False)
            B=await pg.query_selector_all('#mjj .jg-op .btn');n+=1
            if B: await B[(n*7)%len(B)].click();await pg.wait_for_timeout(300)
        elif await pg.query_selector('#mjj .jv-fin'): await pg.wait_for_timeout(600);await pg.click('#mjj [data-jug=sigue]')
        elif sacar and 'viv' not in vio and await ev("()=>pvA()&&pvA().min>18"): vio.add('viv');await foto('6vivo')
    return n
async def c(pg,ev,foto):
    await ev("()=>{prMira=()=>false}") # la prensa tiene su prueba en t_mun.py
    await foto('1crear');await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjPu][data-v="7"]');await pg.click('[data-act=mjEs][data-v="1"]');await pg.click('[data-act=mjNu][data-v="1"]')
    await pg.click('[data-act=mjSeg1]');await foto('2primeras');await pg.click('[data-act=mjVer][data-v="2"]');await pg.click('[data-act=mjPlata]');await foto('2primeras2');await pg.click('[data-act=mjFirma]');await foto('3semana')
    await pg.click('[data-act=mjSel] >> nth=2')
    # para la prueba: que te toque jugar de entrada
    await ev("()=>{S.mj.tec=96;for(const k in S.mj.q)S.mj.q[k]+=9;mjPone();S.mj.pl=null;S.config.ritmo='todos';render()}");await foto('3semana2')
    await pg.click('[data-act=jugar]');await foto('5previa');await pg.click('[data-act=pvIr]')
    n=await partido(pg,ev,foto,True);await foto('7final');print('jugadas elegidas',n,await ev("()=>{const p=ui.pvf;return[p.gm+'-'+p.gr,p.no&&p.no[p.mj.k],p.mj.j,p.mj.fin]}"))
    await pg.click('[data-act=pvSeg]');await foto('8resultados',False)
    if await pg.query_selector('.mj-le'): await foto('9lesion');await pg.click('[data-act=mjCura]')
    # unas fechas con toques, sin mirar
    for i in range(9):
        if await pg.query_selector('.mj-le'): await foto('9lesion');await pg.click('[data-act=mjLe][data-v=esp]');await pg.click('[data-act=mjCura]')
        await pg.click('#tabs [data-v=mcSem]')
        if i==4 and await pg.query_selector('[data-act=mjSel][data-v=des]:not([disabled])'): await pg.click('[data-act=mjSel][data-v=des]')
        await pg.click('[data-act=jugar]')
        if await pg.query_selector('[data-act=pvYa]'): await pg.click('[data-act=pvYa]');await pg.click('[data-act=pvSeg]')
        await pg.wait_for_timeout(120)
    if await pg.query_selector('.mj-le'): await pg.click('[data-act=mjCura]')
    for k,m in [('mcSem',1),('mjYo',1),('mjEq',1),('ligas',0),('copas',0),('mjCar',1)]: await pg.click(f'#tabs [data-v={k}]');await foto('10'+k,bool(m))
    print('va',await ev("()=>JSON.stringify([S.mj.an,S.mj.tec|0,S.mj.hin|0,mjEn(),mjJ()[5]])"))
    # la lesión, a mano
    await ev("()=>{S.mc.les[mjK()]=S.se.fecha+5;S.mj.le={d:5};S.mj.leV=S.se.fecha+5;ui.tab='mjLes';render()}");await foto('9lesion');await pg.click('[data-act=mjLe][data-v=esp]');await pg.click('[data-act=mjCura]');await pg.click('#tabs [data-v=mcSem]');await foto('9lesionado')
    await pg.click('[data-act=jugar]');await pg.wait_for_timeout(200)
    # el resto del año
    await ev("()=>{S.mj.ct.h=S.year;while(S.se.total-S.se.fecha>1&&(mcProx().length||mcQueda()))jugarFecha();ui.rev=null;ui.tab='mcSem';render()}");await foto('11ultima')
    for i in range(6):
        if await ev("()=>S.se.fin"): break
        if await pg.query_selector('.mj-le'): await pg.click('[data-act=mjCura]')
        await pg.click('.top [data-act=jugar], .top [data-act=mjHasta]')
        if await pg.query_selector('[data-act=pvYa]'): await pg.click('[data-act=pvYa]');await pg.click('[data-act=pvSeg]')
        await pg.wait_for_timeout(150)
    if await pg.query_selector('[data-act=mjTemp]'): await pg.click('[data-act=mjTemp]')
    await foto('12temporada');print('año',await ev("()=>JSON.stringify([S.mj.his,S.mj.of.map(o=>[nombre(o.t),o.rol,o.s,o.an,o.co])])"))
    await pg.click('[data-act=mjSigue]');await foto('13ofertas');antes=await ev("()=>S.mc.club")
    # la primera que no sea la de tu club
    i=await ev("()=>S.mj.of.findIndex(o=>!o.mio)")
    if i<0: i=0
    if await pg.query_selector(f'[data-act=mjVer][data-v="{i}"]'): await pg.click(f'[data-act=mjVer][data-v="{i}"]')
    await pg.click('[data-act=mjFirma]');await foto('14otroanio');print('firmó',antes,'->',await ev("()=>JSON.stringify([S.mc.club,nombre(S.mc.club),S.year,mjEdad(),S.mj.ct,S.jug[S.mc.club].filter(j=>j[13]).length,Object.values(S.jug).flat().filter(j=>j[13]).length])"))
    await pg.click('#tabs [data-v=mjCar]');await foto('15carrera2')
    print('perfil',await ev("()=>[PF.mj,PF.ti]"));await pg.click('[data-act=tab][data-v=inicio]');await foto('16inicio');await pg.click('[data-act=partidas]');await foto('17partidas');await pg.click('[data-act=paAbrir]');await pg.wait_for_timeout(500);print('vuelve a',await ev("()=>ui.tab"))
if __name__=='__main__': corre(c,W,H,PQ)
