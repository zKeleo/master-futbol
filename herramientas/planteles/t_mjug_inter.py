# el caso del usuario: Uruguay, terminada tu zona del Intermedio, sigue el Clausura
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
async def c(pg,ev,foto):
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]')
    await ev("()=>{S.config.ritmo='todos';let g=0;while(mcProx().length&&g++<60)jugarFecha(true);ui.rev=null;ui.tab='mcSem';S.mj.le=null;render()}")
    T="()=>{const b=document.querySelector('.top .btn.prim');return[S.se.fecha,b&&b.textContent,document.querySelector('.mj-px').innerText.replace(/\\n+/g,' | ')]}"
    print(await ev(T));await foto('intermedio')
    await pg.click('.top .btn.prim');await pg.wait_for_timeout(500);print(await ev("()=>[S.se.fin,S.se.fecha,ui.tab]"));await ev("()=>{S.mj.le=null;ui.rev=null;ui.tab='mcSem';render()}");print(await ev(T))
    await ev("()=>{let g=0;while((mcProx().length||mcQueda())&&g++<60)jugarFecha(true);ui.rev=null;ui.tab='mcSem';S.mj.le=null;render()}");print(await ev(T));await pg.click('.top .btn.prim');await pg.wait_for_timeout(500);print(await ev("()=>[S.se.fin,S.se.fecha,ui.tab]"))
corre(c)
