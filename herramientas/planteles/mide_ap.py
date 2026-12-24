# Cuánto tarda en aprenderse y cuánto pesa la idea. bash probar.sh mide_ap.py [partidos]
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
N=sys.argv[1] if len(sys.argv)>1 else '6000'
JS="""()=>{S.config.ritmo='todos';for(let i=0;i<5;i++)jugarFecha();mcMejores();const t=S.mc.club,mi=S.teams[t].lv,all=Object.values(S.teams).filter(x=>S.jug[x.id]&&x.id!==t),o=[];for(const k in S.mc.en)S.mc.en[k]=100;const e=mcEs();S.mc.ap={[e]:60};let L=[];for(let i=1;i<=60;i++){apJuega({});if([5,10,20,30,40,60].includes(i))L.push(i+': '+S.mc.ap[e]);}o.push('aprende '+L.join(', '));
 const r=all.slice().sort((a,b)=>Math.abs(a.lv-mi)-Math.abs(b.lv-mi))[0].id;for(const a of[35,60,70,85,95]){let g=0,q0=0,gf=0,gc=0;for(let q=0;q<NN;q++){S.mc.ap={[e]:a};const p=q%2?pvNuevo('',t,r,0):pvNuevo('',r,t,0);while(p.st!=='fin')pvMin(p);g+=p.gm>p.gr;q0+=p.gm===p.gr;gf+=p.gm;gc+=p.gr;}o.push(`la conocen ${a}: puntos ${((3*g+q0)/NN).toFixed(2)}, goles ${(gf/NN).toFixed(2)} a ${(gc/NN).toFixed(2)}`);}return o;}""".replace('NN',N)
exec(arma("    for x in await ev(JS): print(x)\n",'URU','sudamerica'))
