# goles por partido (para comparar versiones) y minutos con dos goles
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    print(await ev(r'''()=>{for(let i=0;i<14&&!pvAbrir();i++)jugarFecha();const b=pvA();S.teams[b.r].lv=S.teams[S.mc.club].lv;const base=JSON.stringify(pvA());let a=0,c=0,d=0,N=9000;for(let i=0;i<N;i++){S.mc.pv=JSON.parse(base);const p=S.mc.pv;pvSolo(p);a+=p.gm;c+=p.gr;const m=p.go.map(g=>g[3]);if(new Set(m).size<m.length)d++;}return[(a/N).toFixed(3),(c/N).toFixed(3),'con dos goles en un minuto: '+d]}'''))
""",'URU','sudamerica'))
