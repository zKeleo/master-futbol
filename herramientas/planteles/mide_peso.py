# Cuánto pesa cada decisión del partido de Mi club. python3 mide_peso.py [partidos]   (bash probar.sh mide_peso.py 3000)
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
N=sys.argv[1] if len(sys.argv)>1 else '3000'
JS=r"""()=>{
S.config.ritmo='todos';for(let i=0;i<5;i++)jugarFecha();mcMejores();const out=[],t=S.mc.club,mi=S.teams[t].lv,all=Object.values(S.teams).filter(x=>S.jug[x.id]&&x.id!==t),N=NN,cerca=d=>all.slice().sort((a,b)=>Math.abs(a.lv-mi-d)-Math.abs(b.lv-mi-d))[0].id,P=[0,0,0,0,0,0];
S.mc.dt.es='parejo';const T=mcTac();T.pg=T.pp='';for(const k in S.mc.en)S.mc.en[k]=100;
const saca=(p,ps,n)=>{const sl=mcSlots(p.fo),L=p.on.map((k,i)=>[k,i]).filter(([k,i])=>k&&ps.includes(sl[i][0])&&p.ini.includes(k)).sort((a,b)=>(p.r0[a[1]]-enCae(p,a[0]))-(p.r0[b[1]]-enCae(p,b[0])));for(const[k,i]of L.slice(0,n)){const b=pvBanco(p,sl[i][3]).filter(j=>j[2]===sl[i][0])[0];if(b)pvCambia(p,i,jk(b));}};
const corre=(n,d,x0,min,fn)=>{let g=0,c=0,v=0,e=0;const r=cerca(d);for(let q=0;q<N;q++){const p=q%2?pvNuevo('',t,r,0):pvNuevo('',r,t,0);while(p.min<min)pvMin(p);if(x0!=null){p.gm=x0>0?1:0;p.gr=x0<0?1:0;}fn(p);while(p.st!=='fin')pvMin(p);g+=p.gm;c+=p.gr;v+=p.gm>p.gr;e+=p.gm===p.gr;}out.push([n,'rival '+(d>0?'+':'')+d,'gana '+(v/N*100).toFixed(1),'empata '+(e/N*100).toFixed(1),'puntos '+((3*v+e)/N).toFixed(2),'goles '+(g/N).toFixed(2)+' a '+(c/N).toFixed(2)].join(' | '));};
for(const d of[-12,0,12]){corre('todo el partido normal',d,null,0,p=>{});corre('siempre atacar',d,null,0,p=>{p.act=1});corre('siempre defender',d,null,0,p=>{p.act=-1});}
for(const[x,n]of[[-1,'perdiendo'],[1,'ganando'],[0,'empatando']])for(const d of x?[0]:[0])for(const[m,fn]of[['nada',p=>{}],['atacar',p=>{p.act=1}],['defender',p=>{p.act=-1}],['3 cambios de ataque',p=>saca(p,['A','M'],3)],['3 cambios de defensa',p=>saca(p,['D','M'],3)],['atacar y 3 cambios arriba',p=>{p.act=1;saca(p,['A','M'],3)}],['defender y 3 cambios atrás',p=>{p.act=-1;saca(p,['D','M'],3)}]])corre(`${n} 1 al 60: ${m}`,d,x,60,fn);
return out}"""
exec(arma("    for x in await pg.evaluate('c=>__t(c)','('+JS.replace('NN',N,1)+')()'): print(x)\n",'URU','sudamerica'))
