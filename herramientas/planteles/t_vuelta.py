# Mirar otra liga u otra copa, jugar, y ver que vuelve a lo tuyo: python3 t_vuelta.py
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
VE="()=>({tab:ui.tab,liga:ui.liga,pais:ui.pais,copa:ui.copa,mia:(mcLiga()||{}).id,mp:(mcLiga()||{}).p,hoy:CU_HOY,marcado:[...document.querySelectorAll('#vista .chip[aria-pressed=true]')].map(e=>e.textContent)})"
async def c(pg,ev,foto):
    await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:7,nu:9});mjPrimeras();mjArranca(S.mjN.of[0]);const m=S.mj;%s;render()}"%("delete S.mj;PLANT.clear()" if MODO=='club' else ''))
    mal=0;cop=0
    for i in range(26):
        o=await ev("()=>{const l=ligas().filter(x=>x.p!==(mcLiga()||{}).p);const x=l[%d%%l.length];ui.liga=x.id;ui.pais=x.p;ui.miOtros=true;const k=copas().filter(c=>!copaMia(c));if(k.length)ui.copa=k[0].id;ui.tab=%d%%2?'ligas':'mcSem';ui.rev=null;if(S.mj){S.mj.sl&&slSimula();S.mj.le=null;S.mc.les={};S.mc.sus={};}render();return x.id}"%(i,i))
        await pg.click('#top .acciones .prim')
        pv=await ev("()=>S.mc.pv&&S.mc.pv.c")
        if pv: await pg.click('[data-act=pvYa]' if i%3 else '[data-act=pvIr]')
        if pv and not i%3: await pg.click('[data-act=pvFin]')
        if pv: await pg.click('[data-act=pvSeg]')
        await pg.wait_for_timeout(120);r=await ev(VE)
        ok=r['liga']==r['mia'] and r['pais']==r['mp'] and (not r['hoy'] or pv not in r['hoy'] or r['copa']==pv)
        cop+=bool(r['hoy'] and pv in r['hoy']);mal+=not ok
        if not ok or i in(0,1): print(i,'miraba',o,'jugué',pv,r)
        if i==0: await foto('tabla-'+MODO,False)
    print(MODO,'mal',mal,'de 26, copas propias',cop)
for MODO in('club','jugador'): corre(c,844,390,'mundo')
