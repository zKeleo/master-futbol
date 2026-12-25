# Que la plata cueste también en los clubes gigantes: tope de hinchada según el tamaño, sueldos que siguen a lo que entra y la directiva se queda con lo que sobra
import sys
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("function ecAnual(){","""// lo que mueve el club más grande del mundo, para saber cuánto le queda por crecer al tuyo
const ecGig=()=>{const e=ec();if(!e.gi||e.gi[0]!==S.year)e.gi=[S.year,Math.max(e.i0,...Object.keys(S.jug).filter(t=>S.teams[t]&&t!==S.mc.club).map(t=>.5*valorJug(t)))];return e.gi[1]/e.i0;};
const ecHinT=()=>ecEntre(1.35*Math.pow(ecGig(),.6),1.35,25),ecGuarda=()=>ecEntre(.3*Math.pow(ecGig(),.25),.3,1.5);
function ecAnual(){""")
rep("  return{socios:I*ps*hi,tele:pt*B*ecLb(e),spon:I*Math.max(.12,.94-pe-ps-pt*B/I)*e.rend*Math.sqrt(e.hin)*Math.pow(x,.4)*Math.sqrt(q),\n    sueldos:-I*e.su*Math.pow(q,.75)*Math.pow(x,.3),","  const socios=I*ps*hi,tele=pt*B*ecLb(e),spon=I*Math.max(.12,.94-pe-ps-pt*B/I)*e.rend*Math.sqrt(e.hin)*Math.pow(x,.4)*Math.sqrt(q);\n  return{socios,tele,spon,\n    sueldos:-Math.max(I*e.su*Math.pow(q,.75)*Math.pow(x,.3),.55*(socios+tele+spon+e.nh*ecVan(e)*ecEntrada(e))),")
rep("e.hin=ecEntre(e.hin*(1+(d>0?d*1.15:d))-(e.hin>1&&d<=0?(e.hin-1)*.03:0),.6,25);","const ht=ecHinT();e.hin=e.hin>ht?Math.max(ht,e.hin*.85):ecEntre(e.hin*(1+(d>0?d*1.15*Math.min(1,2*(1-e.hin/ht)):d))-(e.hin>1&&d<=0?(e.hin-1)*.03:0),.6,ht);")
rep("  else{const[a,b]=ecSuma(e.an);","  else{const en=['entradas','socios','tele','spon','premios'].reduce((s,k)=>s+(e.an[k]||0),0),so=S.mc.plata-en*ecGuarda();e.di=0;if(so>en*.02){e.di=Math.round(so*.8);mcMover('directiva',-e.di,'La directiva se quedó con parte de lo que sobró');}\n    const[a,b]=ecSuma(e.an);")
rep("multas:'Multas',","multas:'Multas',directiva:'Directiva',")
rep("  if(e.vd&&e.vd.length&&S.se.fecha===0)","  if(e.di>0&&S.se.fecha===0&&!S.se.fin)o.push(`<div class=\"mc-f\"><span>La directiva se quedó con ${plata(e.di)}<small>Te dejan ${plata(Math.max(0,m.plata))} para la temporada</small></span></div>`);\n  if(e.vd&&e.vd.length&&S.se.fecha===0)")
open(f,'w').write(s);print('plata ok')
