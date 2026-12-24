# Cuánto pesa lo que decide el técnico. bash probar.sh mide_tecnico.py ideas|lados|formas|charla|todo [partidos]
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
Q=sys.argv[1] if len(sys.argv)>1 else 'todo';N=sys.argv[2] if len(sys.argv)>2 else '3000'
JS=r"""()=>{
S.config.ritmo='todos';for(let i=0;i<5;i++)jugarFecha();mcMejores();const out=[],t=S.mc.club,mi=S.teams[t].lv,all=Object.values(S.teams).filter(x=>S.jug[x.id]&&x.id!==t),N=NN,cerca=d=>all.slice().sort((a,b)=>Math.abs(a.lv-mi-d)-Math.abs(b.lv-mi-d))[0].id,P=[0,0,0,0,0,0];
S.mc.dt.es='parejo';const T=mcTac();T.pg=T.pp='';for(const k in S.mc.en)S.mc.en[k]=100;
const saca=(p,ps,n)=>{const sl=mcSlots(p.fo),L=p.on.map((k,i)=>[k,i]).filter(([k,i])=>k&&ps.includes(sl[i][0])&&p.ini.includes(k)).sort((a,b)=>(p.r0[a[1]]-enCae(p,a[0]))-(p.r0[b[1]]-enCae(p,b[0])));for(const[k,i]of L.slice(0,n)){const b=pvBanco(p,sl[i][3]).filter(j=>j[2]===sl[i][0])[0];if(b)pvCambia(p,i,jk(b));}};
const corre=(n,d,x0,min,fn)=>{let g=0,c=0,v=0,e=0;const r=cerca(d);for(let q=0;q<N;q++){const p=q%2?pvNuevo('',t,r,0):pvNuevo('',r,t,0);while(p.min<min)pvMin(p);if(x0!=null){p.gm=x0>0?1:0;p.gr=x0<0?1:0;}fn(p);while(p.st!=='fin')pvMin(p);g+=p.gm;c+=p.gr;v+=p.gm>p.gr;e+=p.gm===p.gr;}out.push([n,'rival '+(d>0?'+':'')+d,'gana '+(v/N*100).toFixed(1),'empata '+(e/N*100).toFixed(1),'puntos '+((3*v+e)/N).toFixed(2),'goles '+(g/N).toFixed(2)+' a '+(c/N).toFixed(2)].join(' | '));};

const base=()=>{S.mc.dt.es='parejo';Object.assign(T,{alt:1,sal:1,por:1,int:1,rol:{}});S.mc.f='4-3-3';mcMejores();S.mc.chs=[];};
const vs=(n,es,re,d=0,pre=()=>{},fn=()=>{},rf)=>{base();S.mc.dt.es=es;pre();corre(n,d,null,0,p=>{if(re)p.re=re;if(rf){p.rf=rf;p.zr=null;}fn(p);});};
const Q=QQ;
if(Q==='ideas'){vs('la idea le gana','contra','presion');vs('idea pareja','parejo','presion');vs('la idea pierde','toque','presion');vs('toque a cerrojo','toque','cerrojo');vs('contra a cerrojo','contra','cerrojo');}
if(Q==='lados'){for(const d of[0,12]){vs('sin elegir lado','parejo','parejo',d);vs('mejor lado','parejo','parejo',d,()=>{},p=>{const e=pvLado(p);p.la=1+e.indexOf(Math.max(...e));});vs('peor lado','parejo','parejo',d,()=>{},p=>{const e=pvLado(p);p.la=1+e.indexOf(Math.min(...e));});vs('donde dice el ayudante','parejo','parejo',d,()=>{},p=>{const z=pvZonaR(p);p.la=1+z.indexOf(Math.min(...z));});}
 const h={};for(const r of all.slice(0,300)){const p=pvNuevo('',t,r.id,0),z=pvZonaR(p),m=Math.min(...z);h[m<=-2.5?'flojea':'no']=(h[m<=-2.5?'flojea':'no']||0)+1;}out.push('rivales con un lado flojo '+JSON.stringify(h));}
if(Q==='formas'){const F=Object.keys(FORMAS);for(const f of F){for(const r of F)vs(f+' contra '+r,'parejo','parejo',0,()=>{S.mc.f=f;mcMejores();},()=>{},r);}}
if(Q==='charla'){for(const x of[-2,-1,0,1,2])for(const c of['',...Object.keys(CHARLA)]){base();corre(`va ${x} al 45: ${c||'nada'}`,0,null,45,p=>{p.gm=Math.max(0,x);p.gr=Math.max(0,-x);S.mc.chs=[];if(c)pvCharla(p,c);});}}
if(Q==='partes'){const idea=(p,d)=>{const G={toque:'presion',cerrojo:'toque',contra:'cerrojo',presion:'contra'}[p.re];if(G&&G!=='cerrojo')p.es=G;else if(d>5)p.es='contra';},lado=p=>{const e=pvLado(p);p.la=1+e.indexOf(Math.max(...e));},charla=p=>{while(p.min<45)pvMin(p);S.mc.chs=[];const x=p.gm-p.gr;pvCharla(p,x<=-2?'calma':x<0?'apreta':x>1?'felicita':'calma');},fin=p=>{while(p.min<62)pvMin(p);p.act=p.gm<p.gr?1:p.gm>p.gr?-1:0;};
 const d=12;vs('nada','parejo',null,d);vs('siempre contra','contra',null,d);vs('idea que toca','parejo',null,d,()=>{},p=>idea(p,d));vs('lado','parejo',null,d,()=>{},lado);vs('charla','parejo',null,d,()=>{},charla);vs('atacar/defender al 62','parejo',null,d,()=>{},fin);}
if(Q==='todo'){for(const d of[0,12]){vs('no toca nada','parejo',null,d);vs('buen técnico','parejo',null,d,()=>{},p=>{const G={toque:'presion',cerrojo:'toque',contra:'cerrojo',presion:'contra'}[p.re];if(G&&G!=='cerrojo')p.es=G;else if(d>5)p.es='contra';const e=pvLado(p);p.la=1+e.indexOf(Math.max(...e));while(p.min<45)pvMin(p);S.mc.chs=[];const x=p.gm-p.gr;pvCharla(p,x<=-2?'calma':x<0?'apreta':x>1?'felicita':x===1?'calma':'calma');while(p.min<62)pvMin(p);p.act=p.gm<p.gr?1:p.gm>p.gr?-1:0;});}}
return out}"""
exec(arma("    for x in await pg.evaluate('c=>__t(c)','('+JS.replace('NN',N,1).replace('QQ',repr(Q),1)+')()'): print(x)\n",'URU','sudamerica'))
