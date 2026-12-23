# repechajes de descenso y ascenso: al terminar tu liga, si te toca, el juego te lleva a jugarlo. python3 t_mjug_desc.py [paquete]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
PQ=sys.argv[1] if len(sys.argv)>1 else 'sudamerica'
async def c(pg,ev,foto):
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]')
    print(await ev("""()=>{S.config.ritmo='todos';const yo=S.mc.club,P=copas().filter(c=>c.efecto),v={};let g=0;const T=ligas().flatMap(l=>l.teams.map(t=>[t,l]));
      while(!S.se.fin&&g++<120){for(const[t,l]of T){S.mc.club=t;const x=mcProx()[0];if(!x){v[t]??=[S.se.fecha,mcQueda()];}}S.mc.club=yo;jugarFecha(true);}
      const o={};for(const c of P){const k=S.se.copas[c.id];if(!k||!k.teams)continue;const de=k.teams.map(t=>[t,T.find(q=>q[0]===t)]).filter(q=>q[1]);o[c.name||c.n||c.id]=de.map(([t,[,l]])=>nombre(t)+' ('+(l.id===c.efecto.arriba?'evita bajar':'busca subir')+'): '+(v[t]?(v[t][1]?'avisa '+v[t][1]:'NO AVISA'):'siempre tuvo partido'));}
      const t=Object.values(o).flat();return JSON.stringify({repechajes:Object.keys(o).length,clubes:t.length,evitanBajar:t.filter(x=>x.includes('evita bajar')).length,noAvisa:t.filter(x=>x.includes('NO AVISA')),ej:Object.entries(o).filter(([k,l])=>l.some(x=>x.includes('evita bajar'))).slice(0,5)})}"""))
corre(c,844,390,PQ)
