import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    print(await ev('''()=>{
      // mismos clubes, pero sin los jugadores del paquete: como un torneo propio o un paquete sin planteles
      const viejo=S.jug,ej=['Peñarol','Montevideo City Torque','Flamengo'].map(n=>Object.values(S.teams).filter(t=>t.n===n).sort((a,b)=>b.lv-a.lv)[0].id),suma=t=>Math.round(S.jug[t].reduce((s,j)=>s+valorJ(j,t),0)/1e5)/10;
      const con=ej.map(t=>[S.teams[t].n,S.teams[t].lv,suma(t)]);delete S.jug;armarPlanteles(S);
      const sin=ej.map(t=>[S.teams[t].n,S.teams[t].lv,S.jug[t].length,suma(t),S.jug[t].slice().sort((a,b)=>b[5]-a[5])[0]]);
      const inv={p:'OTR',lv:70,n:'Los Pibes'},v=[60,70,80,90].map(l=>[l,Math.round(valorDe(l,l,25,inv)/1e4)/100]);
      return JSON.stringify({con,sin,v})}'''))
""",'URU','sudamerica'))
