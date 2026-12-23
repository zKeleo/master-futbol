import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    for W,H in ((844,390),(771,393),(667,375),(1280,800)):
        await pg.set_viewport_size({'width':W,'height':H})
        print(W,await ev("()=>{S.config.ritmo='todos';while(!S.se.fin)jugarFecha();const C=S.se.copas.libertadores,f=C.ko[3].ties[0],o=[];ui.tab='copas';ui.copa='libertadores';for(const n of ['Independiente del Valle','Independiente Rivadavia','Universidad Central','Universidad Católica','Montevideo City Torque','Wolverhampton','Estudiantes de Río Cuarto','Borussia Mönchengladbach']){S.teams[f.a].n=n;S.teams[f.w].n=n;ui.ll=null;render();const b=document.querySelector('.ll .fi b'),s=document.querySelector('.ll-f strong span');for(const e of [b,s]){const r=document.createRange();r.selectNodeContents(e);const x=r.getBoundingClientRect(),p=e.parentElement.getBoundingClientRect(),q=e===b?e.getBoundingClientRect():p;if(x.width>q.width+1||x.height>p.height+1)o.push(n+(e===b?'':' (arriba)')+' '+Math.round(x.width-q.width)+','+Math.round(x.height-p.height));}}return o.join('; ')}"))
""",'URU','sudamerica'))
