# La reserva: se ve antes de empezar, con el año en marcha y con un jugador abierto; juega sola y nada queda cortado. python3 t_rsv.py ANCHOxALTO
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'))
async def c(pg,ev,foto):
    await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:7,nu:9});mjPrimeras();mjArranca(S.mjN.of.find(t=>/Peñarol/.test(nombre(t)))||S.mjN.of[0]);S.jug[S.mc.club]=S.jug[S.mc.club].filter(j=>!j[13]);delete S.mj;PLANT.clear();S.mc.can=null;S.mc.rsv=null;S.mc.hasta=2029;S.mc.plata=6e6;canIni();while(S.mc.can.length<11)S.mc.can.push(canNace());mcMejores();ui.canT=null;ui.tab='mcCan';render()}")
    await foto('rs-0')
    for i in range(12): await ev("()=>{jugarFecha();ui.rev=null}")
    await ev("()=>{const c=S.mc.can[2];c.plan='prestado';c.pr=canPrestaA(c);ui.tab='mcCan';render()}");await foto('rs-1')
    print(await ev("()=>[JSON.stringify(S.mc.rsv),S.mc.nov.filter(n=>n.k==='can').map(n=>n.t),S.mc.can.map(c=>[c.j[0],c.j[5],c.pj,c.g,(c.nt||[]).join(' '),canTxt(c)].join('|'))]"))
    await pg.click('.rs-r:not(.enc)');await foto('rs-2');await pg.click('[data-act=canVer]');await pg.wait_for_selector('.rs')
    await ev("()=>{ui.tab='mcSem';render()}");await foto('rs-sem')
    # un año entero: goles, notas y resultados
    print(await ev("()=>{const A={g:0,b:0,G:0,E:0,P:0,n:0,s:0,k:0};for(let i=0;i<600;i++){canFecha();S.mc.nov=[];const u=S.mc.rsv.u;A.g+=u.a;A.b+=u.b;A[S.mc.rsv.r.at(-1)]++;A.n++;for(const c of S.mc.can){const x=canNota(c);if(x){A.s+=x;A.k++}}}return JSON.stringify({gf:A.g/A.n,gc:A.b/A.n,G:A.G,E:A.E,P:A.P,nota:A.s/A.k})}"))
corre(c,W,H)
