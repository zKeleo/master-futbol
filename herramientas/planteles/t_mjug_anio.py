# el año entero, club por club: nunca se da por terminado el año de un club que después vuelve a jugar. python3 t_mjug_anio.py [paquete] [años]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
PQ=sys.argv[1] if len(sys.argv)>1 else 'sudamerica';N=int(sys.argv[2]) if len(sys.argv)>2 else 2
async def c(pg,ev,foto):
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]')
    for a in range(N):
        r=await ev("()=>{const yo=S.mc.club,mal={},fin={},libre={};S.config.ritmo='todos';let g=0;const T=ligas().flatMap(l=>l.teams.map(t=>[t,l.p+' '+l.name]));const mira=()=>{for(const[t,l]of T){S.mc.club=t;const n=mcProx().length;if(n){if(fin[t]!=null){(mal[l]??=[]).push([nombre(t),fin[t],S.se.fecha]);delete fin[t];}}else if(!mcQueda()){fin[t]??=S.se.fecha;}else libre[t]=(libre[t]||0)+1;}S.mc.club=yo;};while(!S.se.fin&&g++<120){mira();jugarFecha(true);}const L=Object.values(libre);return JSON.stringify({total:S.se.total,clubes:T.length,mal,semanasLibresSinFijar:Math.max(0,...L),ej:Object.entries(libre).sort((a,b)=>b[1]-a[1]).slice(0,4).map(([t,n])=>nombre(t)+' '+n)})}")
        print(r[:1500]);await ev("()=>{S.mj.of=null;nuevaTemporada()}") if a<N-1 else None
corre(c,844,390,PQ)
