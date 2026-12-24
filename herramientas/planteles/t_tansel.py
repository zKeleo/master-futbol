# La tanda en la selección (copa del continente o Mundial): empate forzado en la llave
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
ARR="()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'%s',pu:9,nu:9,c:%d});mjPrimeras();mjArranca(S.mjN.of[0]);for(const q in S.mj.q)S.mj.q[q]=90;S.mj.te=95;mjPone();render()}"
async def c(pg,ev,foto):
    await ev(ARR%('URU',2))
    for v in range(30):
        await ev("()=>{let n=0;while(!S.mj.sl&&!S.mj.ver&&n++<400){for(const q in S.mj.q)S.mj.q[q]=90;mjPone();S.mc.les={};S.mj.le=null;S.mc.en={};if(S.se.fin){ui.rev=null;S.mj.of=[];nuevaTemporada();}else jugarFecha();ui.rev=null;}ui.tab='mcSem';render()}")
        k=await ev("()=>S.mj.sl&&S.mj.sl.k")
        if not k: await ev("()=>{S.mj.ver=null;jugarFecha();ui.rev=null}");continue
        if k not in('cc','mu'): await ev("()=>{slSimula();render()}");continue
        r=await ev("""()=>{for(let n=0;n<12;n++){slIr();const p=S.mc&&S.mc.pv;if(!p)continue;const x=S.mj.sl.ps[S.mj.sl.i];if(!/grupo/.test(x.d||'')){p.gm=p.gr=1;const v=pvMin;pvSolo(p);p.gm=p.gr;pvTermina();render();const u=ui.pvf||pvA();return[x.d,JSON.stringify(u.tn||u.tj),ui.pvf?pvCopa(u):"se juega",S.mj.sl.ps.map(x=>x.r+(x.pen||'')).join()];}pvSolo(p);if(p.gm<=p.gr)p.gm=p.gr+1;slCierra();slSigue();if(!S.mj.sl)return 'x'}return 'nada'}""")
        print(k,r)
        if isinstance(r,list): break
    await pg.wait_for_timeout(1500);await foto('tan-1');await pg.click('.pt-cab [data-act=pvTn]');await foto('tan-2');await pg.click('[data-act=pvSeg]');await foto('tan-3')
corre(c,844,390,'sudamerica')
