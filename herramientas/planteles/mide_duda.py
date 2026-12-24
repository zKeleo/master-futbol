# Cuánto pesa la respuesta y cada cuánto aparece. bash probar.sh mide_duda.py [partidos]
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
N=sys.argv[1] if len(sys.argv)>1 else '6000'
JS="""()=>{S.config.ritmo='todos';for(let i=0;i<5;i++)jugarFecha();mcMejores();const t=S.mc.club,mi=S.teams[t].lv,all=Object.values(S.teams).filter(x=>S.jug[x.id]&&x.id!==t),o=[];for(const k in S.mc.en)S.mc.en[k]=100;
 let v=0,T=1500;for(let q=0;q<T;q++){const r=all[q%all.length].id;const p=pvNuevo('',q%2?t:r,q%2?r:t,0);while(p.st!=='fin'){pvMin(p);if(!p.du&&pvHayDuda(p)){p.du='i';v++;}}}o.push('aparece en '+(v/T*100).toFixed(0)+'% de los partidos');
 for(const d of[-12,0,12]){const r=all.slice().sort((a,b)=>Math.abs(a.lv-mi-d)-Math.abs(b.lv-mi-d))[0].id;for(const k of['i','g','c']){let g=0,e=0;for(let q=0;q<NN;q++){const p=q%2?pvNuevo('',t,r,0):pvNuevo('',r,t,0);while(p.min<80)pvMin(p);p.gm=p.gr=1;p.du=1;pvResponde(p,k);while(p.st!=='fin')pvMin(p);g+=p.gm>p.gr;e+=p.gm===p.gr;}o.push(`rival ${d}: ${DUDA[k][0]} | gana ${(g/NN*100).toFixed(1)} empata ${(e/NN*100).toFixed(1)} pierde ${(100-(g+e)/NN*100).toFixed(1)} | puntos ${((3*g+e)/NN).toFixed(2)}`);}}return o;}""".replace('NN',N)
exec(arma("    for x in await ev(JS): print(x)\\n".replace('\\\\n','\\n'),'URU','sudamerica'))
