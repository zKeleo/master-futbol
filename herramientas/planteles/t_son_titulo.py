# el festejo del título suena una vez, y la vuelta de la tribuna no tiene salto. python3 t_son_titulo.py
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
async def c(pg,ev,foto):
    await ev("()=>{window.__l=[];const v=son;son=(n,q)=>{if(n)__l.push(n);return v(n,q)};}")
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]');await pg.wait_for_timeout(500)
    print('vuelta: diferencia en la unión y lo normal entre dos muestras',await ev("async()=>{const b=await sonTrae('tribuna'),x=b.getChannelData(0),r=b.sampleRate,a=Math.round(.5*r),z=Math.round((.5+SON_VUELTA)*r);let d=0,n=0,s=0;for(let i=-2000;i<2000;i++){d+=(x[a+i]-x[z+i])**2;n+=x[a+i]**2;s+=(x[a+i]-x[a+i+1])**2}return[Math.sqrt(d/4000),Math.sqrt(s/4000),Math.sqrt(n/4000)].map(q=>+q.toFixed(4))}"))
    await ev("()=>{while(!S.se.fin){const p=pvA();if(p){pvSolo(p);pvCierra();ui.pvf=null}else jugarFecha()}__l.length=0;const h=S.hist[S.hist.length-1];ui.rev=null;ui.tab='temporada';render()}")
    print('año',await ev("()=>[S.year,S.se.fin,!!S.mj.fs,ui.tab,document.body.innerText.slice(0,120)]"))
    await ev("()=>{const F=S.mj.fs;if(F){F.camp=true;F.l=F.l||'Primera División';ui.tab='temporada';render();render();render()}}");await pg.wait_for_timeout(300);print('campeón:',await ev("()=>__l.splice(0)"),await ev("()=>(document.querySelector('.mj-ty p')||{}).textContent"))
corre(c)
