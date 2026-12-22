# qué tan difícil es cada reto, con el ayudante armando el equipo y casi sin mercado
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_retos_base import corre,F
JS="""()=>{const k='%s',N=%d;let g=0;const por={};vuelve();const compra=()=>{let n=0;const peor=p=>{const x=mcL().filter(j=>j[2]===p).map(j=>j[5]).sort((a,b)=>b-a);return x[ONCE[p]-1]||0;};for(const[j,t]of mrcIdx().a.slice()){if(n>=5||S.mc.plata<5e4||mcL().length>=30)break;if(t===S.mc.club||j[5]<peor(j[2])+2)continue;const v=valorJ(j,t);if(v>S.mc.plata*.7)continue;const I=mrcInfo(t,j);if(I.no2||I.p<.35||I.si>S.mc.plata*.8)continue;mrcMover(j,t,S.mc.club,Math.round(I.si));n++;}mcMejores();};const L=[...new Set(rtPueden(k).map(x=>x[1].id))];
for(let z=0;z<N;z++){vuelve();const c=rtPueden(k).filter(x=>x[1].id===L[z%%L.length]),x=k==='cla'?c.slice().sort((a,b)=>(S.teams[b[0]].lv-Math.max(...rtRiv(b[0],b[1]).map(lv)))-(S.teams[a[0]].lv-Math.max(...rtRiv(a[0],a[1]).map(lv))))[0]:c[Math.floor(Math.random()*(k==='can'||k==='inv'?Math.min(3,c.length):c.length))];rtEmpezar(k,x[0]);const niv0=Math.round(S.teams[x[0]].lv);let ini='';
 if(k==='ocho'){const o=ordenDescenso(S.mc.rt.l);ini=(o.length-o.indexOf(S.mc.club))+' desde abajo, '+rtFila()[0].match(/small>([^<]*)<small>/)[1];}
 for(let y=0;y<14&&!S.mc.rt.fin;y++){while(!S.se.fin&&!S.mc.rt.fin){if(S.se.fecha%%3===0)mcMejores();if(k==='fun'&&S.se.fecha===0&&S.mc.plata<0){mrcEstado();for(const j of mcL().slice().sort((a,b)=>valorJ(b,S.mc.club)-valorJ(a,S.mc.club))){const o=mrcOferta(jk(j),true);if(o){mrcMover(j,S.mc.club,o.t,o.m);break;}}}if(S.se.fecha===0&&k!=='can'&&k!=='fun'&&k!=='ocho')compra();jugarFecha();}if(!S.mc.rt.fin)nuevaTemporada();}
 if(S.mc.rt.fin==='si')g++;if(k==='diez'){const b=S.mc.pide.pos===1?'campeon':S.mc.pide.pos<=4?'2a4':'5omas';(window.PB=window.PB||{})[b]=(PB[b]||[0,0]);PB[b][1]++;if(S.mc.rt.fin==='si')PB[b][0]++;}const q=S.mc.rt.fin+' '+(k==='chi'||k==='asc'?niv0+'→'+Math.round(S.teams[S.mc.club].lv)+' ':'')+(ini||S.mc.rt.por.replace(nombre(S.mc.club),'X').slice(0,36));por[q]=(por[q]||0)+1;}
return g+' de '+N+' '+JSON.stringify(por);}"""
async def cuerpo(pg,ev,foto):
    await ev(F)
    for k,n in [('mal',30),('diez',60)]:
        print(k,(await ev(JS%(k,n)))[:700],await ev('()=>JSON.stringify(window.PB||0)'),flush=True)
corre(cuerpo,*sys.argv[1:2])
