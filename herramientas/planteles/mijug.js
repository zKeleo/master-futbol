/* ---------- Mi jugador ----------
   La carrera de un futbolista. El club donde jugás es S.mc, como en Mi club, pero lo maneja solo el ayudante (once, cambios, compras): por eso andan
   igual el partido en vivo, las tablas, las copas, las lesiones y los goleadores. Lo tuyo va en S.mj:
   {n, c (cara), p (país), z (zurdo), nu (número), pu (puesto, 0 a 9), es (forma de jugar), q (las cualidades, con decimales), te (techo),
    tec y hin (técnico e hinchada, 0 a 100), sel (qué hacer esta semana), sem:{f (fecha en que se hizo), id}, pl (si vas de titular en el próximo partido),
    ct:{h (hasta qué año), s (sueldo por mes)}, an (lo de este año: pj, mi, g, a, no y nn para la nota, am, ro), q0 (cómo arrancaste el año),
    his (cada temporada), vis (las jugadas que ya salieron), le (lesión sin resolver), leV, leY (el año del tratamiento especial),
    of (ofertas), fs (el cierre del año), ret (el retiro)}. Mientras se crea el futbolista, S.mjN es el borrador.
   Tu jugador es uno más de S.jug[club], con la marca j[13]=1. El mercado automático no lo toca: el nivel, los pases y el retiro salen de acá.
   En el partido, S.mc.pv.mj lleva lo tuyo; mj.jg es la jugada que está en pantalla, con la suerte ya sorteada: cerrar el juego no sirve para repetirla. */
const mjJ=()=>S.jug[S.mc.club].find(j=>j[13]),mjK=()=>jk(mjJ()),mjEn=()=>mcEn(mjK());
const mjLim=(x,a,b)=>Math.max(a,Math.min(b,x));
const MJ_Q=['vel','gam','rem','fis','pas','def'],MJ_QA=['ref','sal','jue','fis','pas','def'];
const MJ_QN={vel:'Velocidad',gam:'Gambeta',rem:'Remate',fis:'Físico',pas:'Pase',def:'Defensa',ref:'Reflejos',sal:'Salida',jue:'Pies'};
const mjQs=(pu=S.mj.pu)=>pu?MJ_Q:MJ_QA,mjQN=(k,pu=S.mj.pu)=>!pu&&k==='def'?'Mando':MJ_QN[k];
// cuánto pesa cada cualidad en el nivel, según el puesto (en el orden de MJ_Q, o de MJ_QA para el arquero)
const MJ_W=[[.38,.22,.12,.1,.04,.14],[.24,.12,.04,.16,.16,.28],[.12,.03,.03,.28,.12,.42],[.24,.12,.04,.16,.16,.28],[.08,.08,.05,.22,.27,.3],[.1,.15,.12,.18,.33,.12],[.12,.27,.2,.08,.3,.03],[.27,.28,.21,.08,.13,.03],[.27,.28,.21,.08,.13,.03],[.2,.15,.35,.2,.08,.02]];
// las formas de jugar de cada puesto: [nombre, frase, la cualidad que sube]
const MJ_LAT=[['Con recorrido','Vas y volvés todo el partido','vel'],['Marcador','No te pasan en el mano a mano','def'],['De buen centro','Llegás al fondo y la ponés','pas']],MJ_EXT=[['Veloz','Ganás en la carrera y llegás al fondo','vel'],['Habilidoso','Dejás rivales en el camino','gam'],['Goleador','Cerrás hacia el medio y le pegás','rem']];
const MJ_ES=[[['Bajo el arco','Volás de palo a palo','ref'],['Valiente','Salís a cortar todo lo que llega','sal'],['De buen pie','Sos uno más para salir jugando','jue']],MJ_LAT,
  [['De marca','Te le pegás al nueve y no respira','def'],['Fuerte de arriba','Ganás todas por el aire','fis'],['Con salida','La sacás limpia desde atrás','pas']],MJ_LAT,
  [['Recuperador','Cortás y la das fácil','def'],['Motor','Corrés por dos','fis'],['De buen pie','Cada jugada empieza en vos','pas']],
  [['Cerebro','Ves el pase antes que nadie','pas'],['Ida y vuelta','Estás en las dos áreas','fis'],['Llegador','Aparecés de atrás y le pegás','rem']],
  [['Enganche','Dejás al nueve de cara al gol','pas'],['Atrevido','Encarás y desarmás defensas','gam'],['Con gol','Le pegás de afuera y entra','rem']],MJ_EXT,MJ_EXT,
  [['Goleador','Una que tenés, una que va adentro','rem'],['Rápido','Picás a la espalda del central','vel'],['De área','Aguantás al central y ganás de cabeza','fis']]];
// los entrenamientos: [nombre, qué sube, cuánto cansa, piernas que cuesta]
const MJ_EN={vel:['Velocidad','Sube tu pique','Cansa mucho',7],gam:['Uno contra uno','Sube tu gambeta','Cansa',4],rem:['Definición','Sube tu remate','Cansa',4],fis:['Gimnasio','Sube tu físico','Cansa mucho',7],pas:['Pases','Sube tu pase','Cansa poco',2],def:['Marca','Sube tu defensa','Cansa',4],
  ref:['Tiro tras tiro','Suben tus reflejos','Cansa',4],sal:['Centros','Sube tu salida','Cansa',4],jue:['Con los pies','Sube tu juego','Cansa poco',2],man:['Ordenar atrás','Sube tu mando','Cansa poco',2],tec:['Con el técnico','Te tiene en cuenta','Cansa poco',2],des:['Descansar','Recuperás piernas','No mejorás',0]};
const mjNum=()=>[1,4,2,3,5,8,10,7,11,9],mjPais=p=>NACION[p]||PAISES[p]||'';
const mjAp=()=>apellidoJ(S.mj.n,S.mj.p),mjEdad=()=>edadJ(mjJ()),mjPl=(n,a,b)=>n===1?a:b;

/* --- las cualidades y el nivel --- */
const mjPeso=pu=>Object.fromEntries(mjQs(pu).map((k,i)=>[k,MJ_W[pu][i]]));
const mjMedia=(q,pu)=>{const w=mjPeso(pu);let s=0;for(const k in w)s+=w[k]*q[k];return s;};
function mjNace(pu,es,L){ // reparte un nivel en cualidades según el puesto y la forma de jugar
  const w=mjPeso(pu),q={};for(const k in w){const d=w[k]-1/6;q[k]=d*(d>0?46:125);}q[MJ_ES[pu][es][2]]+=5;
  const m=mjMedia(q,pu);for(const k in q)q[k]=mjLim(L+q[k]-m,12,97);const r=L-mjMedia(q,pu);for(const k in q)q[k]=mjLim(q[k]+r,12,97);return q;
}
function mjPone(){ // deja el nivel y el techo en el jugador del plantel
  const M=S.mj,j=mjJ();j[5]=Math.round(mjLim(mjMedia(M.q,M.pu),18,97));j[6]=Math.max(j[5],Math.round(mjLim(M.te,18,97)));
}
// de joven el techo no se ve justo: se va aclarando con los años
const mjTecho=()=>{const M=S.mj,e=mjEdad();return Math.max(mjJ()[5],Math.min(97,Math.round(M.te+(hash(M.n+M.y0)%7-3)*mjLim((23-e)/5,0,1))));};
// cuánto puede crecer en un año el que hace todo bien, por edad
const MJ_CR=[6.4,6.3,6,5.5,4.9,4.2,3.4,2.7,2.1,1.6,1.2,.9,.6,.5,.4,.3],mjCrece=e=>MJ_CR[mjLim(e-17,0,15)];
const mjFalta=()=>{const M=S.mj;return mjLim((M.te-mjMedia(M.q,M.pu))/8,.04,1.12);};
function mjSube(k,x){const M=S.mj;M.q[k]=mjLim(M.q[k]+x*mjLim((M.te+11-M.q[k])/12,.08,1),12,98);}
function mjTodo(x){const M=S.mj,w=mjPeso(M.pu);let s=0;for(const k in w)s+=w[k]*Math.sqrt(w[k]);for(const k in w)mjSube(k,x*Math.sqrt(w[k])/s);}
// técnico e hinchada: cada vez cuesta más llegar a la punta
const mjMueve=(x,d)=>mjLim(x+d*(d>0?100-x:x)/50,0,100);
/* --- la semana: una sola cosa --- */
// adentro de mjCtx ya se está en la fecha que se va a jugar
const mjFeK=()=>S.year+'|'+S.se.fecha;
const mjCtx=fn=>{const c=PV_C,d=fePen()?0:1;PV_C=S.mc.pv&&S.mc.pv.c||pvComp()||'';S.se.fecha+=d;try{return fn();}finally{S.se.fecha-=d;PV_C=c;}};
function mjOps(fe=pvFe()){ // dos entrenamientos que van rotando, el técnico y descansar
  const M=S.mj,w=mjPeso(M.pu),L=mjQs().filter(k=>w[k]>=.1||k===MJ_ES[M.pu][M.es][2]),n=L.length,f=S.year*7+fe,a=f%n,b=(a+1+Math.floor(f/n)%(n-1))%n;return[L[a],L[b],'tec','des'];
}
const mjEj=k=>MJ_EN[!S.mj.pu&&k==='def'?'man':k];
const mjElige=()=>{const O=mjOps(),s=S.mj.sel;return O.includes(s)?s:O[0];};
const mjHecho=()=>{const s=S.mj.sem;return!!s&&s.f===S.year+'|'+pvFe();};
function mjSemana(){ // se aplica una vez por fecha, antes de jugar
  const M=S.mj,m=S.mc,f=mjFeK();if(M.ret||M.sem&&M.sem.f===f)return;const k=mjK(),O=mjOps(S.se.fecha),id=O.includes(M.sel)?M.sel:O[0];M.sem={f,id};M.sel=id;if(mcLes(k))return;
  if(id==='des'){m.en[k]=Math.min(100,Math.round(mcEn(k)+(100-mcEn(k))*.5));return;}
  m.en[k]=Math.max(15,mcEn(k)-mjEj(id)[3]);if(id==='tec'){M.tec=mjMueve(M.tec,3.6);mjTodo(mjCrece(mjEdad())*.1/Math.max(24,S.se.total));mjPone();return;}
  mjSube(id,mjCrece(mjEdad())*mjFalta()*2.9/Math.max(24,S.se.total)*(id===MJ_ES[M.pu][M.es][2]?1.12:1));mjPone();
}
/* --- el once del ayudante --- */
const mjForma=(t,pu)=>{const F=Object.keys(FORMAS).filter(f=>mcSlots(f).some(s=>s[3]===pu));return F[hash(t+'|'+S.year+'|fo')%F.length]||'4-3-3';};
const mjDT=t=>{const r=rng(hash(t+'dt'+S.year));return{n:nombreNuevo(S.teams[t].p,r),p:S.teams[t].p,e:48,o:'futbolista',c:0,es:Object.keys(IDEAS)[hash(t+'|id|'+S.year)%6]};};
// titular o al banco: tu nivel contra el de tu competencia, lo que confía el técnico y las piernas. Lo que se muestra en la semana es lo que pasa
function mjPlan(){
  const M=S.mj,m=S.mc,yo=mjJ(),k=jk(yo),c=mjFeK()+'|'+(PV_C||'')+'|'+(mcLes(k)?1:0)+(mcSus(k)?1:0);if(M.pl&&M.pl.c===c)return M.pl;
  const P=M.pl={c,ti:0,s:-1,co:'',nv:0,no:M.ret?'ret':mcLes(k)?'les':mcSus(k)?'sus':''};if(P.no)return P;
  const C=mcSlots(m.f).map(s=>s[3]),L=mcL().filter(j=>j!==yo&&!mcNo(jk(j))),v=(j,q)=>mcRinde(j,q)-(mcEn(jk(j))<45?20:0),A=puArma(L,C,v),cop=S.se.copas[PV_C],x=(M.tec-50)*.08+(M.hin-50)*.02+(cop&&cop.def.p!=='INT'?2:0)+(mcEn(k)<42?-12:0);
  let b=null;C.forEach((q,s)=>{if((q===0)!==(M.pu===0)||puLejos(yo,q)>5)return;const d=mcRinde(yo,q)+x-(A[s]?mcRinde(A[s],q):-20);if(!b||d>b.d)b={d,s,j:A[s]};});
  if(!b)return P;P.s=b.s;P.co=b.j?jk(b.j):'';P.nv=b.j?b.j[5]:0;P.ti=b.d>=-.25?1:0;P.d=+b.d.toFixed(1);
  // a los pibes el técnico les da una chance cada tanto (y al arquero suplente, las copas del país)
  if(!P.ti&&edadJ(yo)<=21&&b.d>=(M.pu?-11:-16)&&mcEn(k)>=60&&(hash(m.club+'|'+c)%(M.pu?5:4)===0||!M.pu&&cop&&cop.def.p!=='INT'))P.ti=P.ch=1;
  return P;
}
function mjOnce(){
  const m=S.mc,yo=mjJ(),P=mjPlan(),C=mcSlots(m.f).map(s=>s[3]),fij=C.map((_,i)=>P.ti&&i===P.s?yo:null),L=mcL().filter(j=>j!==yo&&!mcNo(jk(j)));
  m.on=puArma(L,C,(j,q)=>mcRinde(j,q)-(mcEn(jk(j))<45?20:0),fij).map(j=>j?jk(j):null);m.fal=[];return[];
}
function mjAntes(){S.mc.nov=[];mjSemana();mjOnce();}
/* --- las jugadas ---
   Las dibuja jugadas.js (window.Jugadas), que se baja la primera vez. Si todavía no está (o no hay internet), el partido usa las de repuesto (mjGen),
   que solo sirven para simular: tienen las mismas cualidades y probabilidades parecidas. */
let MJ_CA=null,MJ_OK=false,MJ_NO=false,MJ_VA=null; // MJ_VA: quién elige al simular (lo usan las pruebas). Si no, al azar
function mjCarga(){return MJ_CA=MJ_CA||new Promise((ok,no)=>{if(window.Jugadas)return ok();const s=document.createElement('script');s.src='jugadas.js';s.onload=ok;s.onerror=no;document.head.appendChild(s);}).then(()=>window.Jugadas.lista()).then(()=>{MJ_OK=true;MJ_NO=false;}).catch(()=>{MJ_CA=null;MJ_NO=true;});}
const mjHay=()=>MJ_OK&&!!window.Jugadas;
const MJ_GEN={a:[['Pegarle al arco','rem',.19,1,0],['Pase al compañero','pas',.52,.3,0],['Encarar','gam',.46,.32,0]],d:[['Salirle a trabar','def',.6,0,.38],['Cerrar el pase','def',.66,0,.42],['Aguantar con el cuerpo','fis',.6,0,.36]],g:[['Salir a achicar','sal',.62,0,.42],['Aguantar en la línea','ref',.62,0,.42],['Jugártela a un palo','ref',.55,0,.36]]};
function mjGen(o){const k=o.puesto==='ARQ'?'g':(o.tipo?o.tipo==='defensa':Math.random()<({LD:.7,DFC:.88,LI:.7,MCD:.6,MC:.3,MCO:.08}[o.puesto]||0))?'d':'a',R=o.rivs.length?o.rivs.reduce((s,r)=>s+r.nv,0)/o.rivs.length:o.yo.q.fis;
  return{id:'g'+k+Math.floor(Math.random()*40),gen:k,mates:o.comp.filter(x=>x.pos!=='ARQ').map(x=>x.nom),op:MJ_GEN[k].map(([t,q,b,g,gc])=>{const v=o.yo.q[q]||50,p=mjLim(b+(v-R)*(g===1?.008:.011)-(1-o.piernas)*.1,.06,g===1?.33:.9);return{t,q,qn:(MJ_QN[q]||'').toLowerCase(),v,p:+p.toFixed(3),g,gc};})};}
// qué pasa si sale o no sale la opción i, sin animación. u: la segunda suerte, ya sorteada
function mjRes(J,i,s,u){
  if(!J.gen&&window.Jugadas&&Jugadas.resuelve)try{const r=Jugadas.resuelve(J,i,s);if(r)return r;}catch(e){}
  const x=J.op[i],g=x.g==null?({rem:1,pas:.62,gam:.5}[x.q]||0):x.g,gc=x.gc==null?({def:.45,ref:.7,sal:.7,fis:.4}[x.q]||0):x.gc,def=gc>0,gol=s?!def&&u<g?1:0:def&&u<gc?-1:0,pas=x.q==='pas',C=J.mates||[];
  return{id:J.id,op:i,sale:s,gol,autor:gol===1?pas?{nom:C[Math.floor(u/Math.max(.01,g)*C.length)]||''}:'yo':null,asist:gol===1&&pas?'yo':null,tit:gol===1?'¡Gol!':gol?'Terminó en gol':s?def?'La cortaste':'Salió bien':def?'Te ganaron':x.q==='rem'?'Se fue desviada':'Te la sacaron',tx:x.t,ic:gol===1?'gol':s?'bien':x.q==='rem'?'afuera':'mal',
    nota:gol===1?pas?.8:1.1:gol?-.7:s?def?.45:.25:def?-.25:-.2,tec:gol===1?4:gol?-3:s?2:-1,hin:gol===1?6:gol?-3:s?2:-1,pier:-2,tarjeta:!s&&x.q==='def'&&u>.86?'am':null};
}
const mjKit=t=>{const T=S.teams[t],[a,b]=colores(T);return{col:[a,b,b],pat:FRANJAS.has(T.n)?'rayas':'lisa'};};
function mjDatos(p,tipo){ // lo que necesita jugadas.js para armar una jugada de este partido
  const M=S.mj,k=p.mj.k,sl=mcSlots(p.fo),i=p.on.indexOf(k),sr=mcSlots(p.rf),q={};for(const x of[...MJ_Q,...MJ_QA])q[x]=Math.round(M.q[x]||0);const adv=S.config.localia&&!p.n?LOC_BASE*factorLocal(p.h):0;
  return{puesto:PUS[M.pu][0],evita:(M.vis||[]).slice(),tipo:tipo||null,yo:{nom:mjAp(),num:mjJ()[1],cara:M.c,zurdo:!!M.z,q},mio:mjKit(S.mc.club),riv:mjKit(p.r),
    comp:p.on.map((x,n)=>{const j=x&&n!==i&&mcJ(x);return j?{nom:apellidoJ(j[0],j[3]),num:j[1],pos:PUS[sl[n][3]][0],nv:j[5]}:null;}).filter(Boolean),
    rivs:p.ri.on.map((r,n)=>({nom:apellidoJ(r.j[0],r.j[3]),num:r.j[1],pos:PUS[p.ri.on.length===11&&sr[n]?sr[n][3]:{P:0,D:2,M:5,A:9}[r.j[2]]][0],nv:r.j[5]})),
    dif:Math.round(pvFuerza(p)-S.teams[p.r].lv+(p.loc?adv:-adv)),piernas:pvPiernas(p,k)/100};
}
function mjArma(p){const o=mjDatos(p);if(mjHay())try{return Jugadas.arma(o);}catch(e){}return mjGen(o);}
/* --- el partido --- */
const MJ_NO0=[.42,.13,.12,.13,.08,.13,.14,.12,.12,.14]; // para que la nota promedio sea pareja en todos los puestos
const MJ_LA=[3.1,3,3,3,3.2,3.4,3.7,3.8,3.8,3.7]; // cuántas jugadas te tocan, más o menos, en un partido entero
function mjPrep(p){
  const M=S.mj,k=mjK(),i=p.on.indexOf(k),no=mcNo(k),az=Math.random,b=p.mj={k,ti:i>=0?1:0,no:no?1:0,la:MJ_LA[M.pu]*(.55+az()*.9),xg:0,xc:0,xm:0,r:0,t:0,h:0,pi:0,j:[],n:0,u:-9,ent:null,sal:[60+Math.floor(az()*8),70+Math.floor(az()*8),80+Math.floor(az()*6)],ot:[58+Math.floor(az()*10),70+Math.floor(az()*12)],e0:mcEn(k)};
  if(!b.ti&&!no&&mcEn(k)>=35&&az()<(M.pu?.86:.05)*(M.tec<25?.5:1))b.ent=Math.round(50+az()*30-(M.tec-50)*.1);
  if(no||!b.ti&&!b.ent)return;
  // cuántos goles traen tus jugadas, en promedio: eso se le descuenta al resto del partido, para que el equipo no gane de más
  const v=p.on.slice();if(i<0)p.on[Math.max(0,mjLugar(p))]=k;if(p.km[k]==null)p.km[k]=0;
  try{const n=6;for(let q=0;q<n;q++){const J=mjArma(p);b.xm+=Math.max(...J.op.map(x=>x.p*(x.g||0)))/n;for(let z=0;z<3;z++){const x=J.op[z];if(x.g!=null||x.gc!=null){b.xg+=x.p*(x.g||0)/n/3;b.xc+=(1-x.p)*(x.gc||0)/n/3;continue;}
    const a=mjRes(J,z,true,az()).gol,c=mjRes(J,z,false,az()).gol;b.xg+=(x.p*(a===1)+(1-x.p)*(c===1))/n/3;b.xc+=(x.p*(a===-1)+(1-x.p)*(c===-1))/n/3;}}}
  finally{p.on=v;if(i<0)delete p.km[k];}
}
// en qué lugar entrarías desde el banco
function mjLugar(p){const yo=mjJ(),sl=mcSlots(p.fo);let b=-1,bv=1e9;p.on.forEach((k,i)=>{const j=k&&mcJ(k);if(!j||(sl[i][3]===0)!==(S.mj.pu===0))return;const v=puLejos(yo,sl[i][3])*4+(p.r0[i]==null?0:p.r0[i]-pvDes(p.km[k]||0))*.5;if(v<bv){bv=v;b=i;}});return b;}
function mjTasas(p){
  const T=pvTasas(p),b=p.mj;if(!b||p.on.indexOf(b.k)<0){if(b)b.ra=0;return T;}
  const[g,c,dif]=T,def=S.mj.pu<=4,x=p.gm-p.gr;let la=b.la*(b.ti?1:1.35)*mjLim(1+(def?-dif:dif)*.015,.72,1.3)*(pvTk(p)>68&&x?(x<0)===!def?1.25:.85:1);
  // tope: que el que elige siempre lo mejor no pase de ocho goles (tuyos o que armaste) cada diez partidos
  if(b.xm>.01)la=Math.min(la,.82/b.xm);if(b.xg>.01)la=Math.min(la,.72*g/b.xg);if(b.xc>.01)la=Math.min(la,.78*c/b.xc);b.ra=la/88;return[g-la*b.xg,c-la*b.xc,T[2],T[3]];
}
function mjCambios(p){ // los cambios del técnico, a partir del segundo tiempo
  const b=p.mj,sl=mcSlots(p.fo),mi=p.min,i=p.on.indexOf(b.k);if(p.cam<1||mi<46||p.xt)return;
  const sale=n=>{const x=pvBanco(p,sl[n][3]).find(j=>jk(j)!==b.k||b.ent);if(x){if(jk(x)===b.k)b.ent=null;pvCambia(p,n,jk(x));}};
  if(b.ent&&i<0&&p.en[b.k]==null&&mi>=b.ent){b.ent=null;const n=mjLugar(p);if(n>=0)pvCambia(p,n,b.k);return;}
  if(i>0&&b.ti&&b.sal[0]<=mi){b.sal.shift();const e=pvPiernas(p,b.k);if(Math.random()<.03+(e<40?.45:e<50?.18:0)+(b.r<-.5?.25:0))return sale(i);}
  if(b.ot[0]<=mi){b.ot.shift();let n=-1,e=1e9;p.on.forEach((k,q)=>{if(!k||!q||k===b.k)return;const v=pvPiernas(p,k);if(v<e){e=v;n=q;}});if(n>0)sale(n);}
}
function mjMin(p,solo){
  const b=p.mj;if(b)mjCambios(p);const r=pvMin(p,true);if(p.st==='fin'||!b||r&&r!=='at'||!b.ra||p.min<2)return r;
  const tk=pvTk(p);if(b.n>=6||p.on.indexOf(b.k)<0||p.les.includes(b.k)||tk-b.u<5||Math.random()>=b.ra)return r;
  if(!solo&&!mjHay()){mjCarga();if(!MJ_NO)return r;} // todavía se están bajando: que toque un poco más tarde
  b.u=tk;b.n++;const J=mjArma(p),M=S.mj;M.vis=[...(M.vis||[]),J.id].slice(-60);
  if(solo){const i=MJ_VA?MJ_VA(J):Math.floor(Math.random()*3);mjAplica(p,mjRes(J,i,Math.random()<J.op[i].p,Math.random()));return r;}
  b.jg={J:JSON.parse(JSON.stringify(J)),u:Math.random(),u2:Math.random(),x:tk,ch:null};return'jug';
}
// una jugada tuya terminó: se suma al partido
function mjAplica(p,r){
  const b=p.mj,k=b.k,i=p.on.indexOf(k),yo=`<b>${esc(mjAp())}</b>`,li=s=>String(s||'').replace(/[.\s]+$/,'');
  const suyo=()=>{const a=r.autor&&r.autor!=='yo'&&r.autor.nom,x=a&&p.ri.on.find(o=>apellidoJ(o.j[0],o.j[3])===a);return x||pvSorteo(p.ri.on.map(o=>[o,o.w]))||p.ri.on[p.ri.on.length-1];};
  let ic=r.ic,tit=li(r.tit),tx=li(r.tx);
  if(r.gol===1){let q=k,n=i;if(r.autor!=='yo'){const a=r.autor&&r.autor.nom;n=p.on.findIndex(x=>x&&x!==k&&mcJ(x)&&apellidoJ(mcJ(x)[0],mcJ(x)[3])===a);if(n<0){const z=pvSorteo(p.on.map((x,m)=>[m,x&&x!==k&&m?pvW(x,m):0]));n=z==null?i:z;}q=p.on[n];}
    p.gm++;p.ti[0]++;p.ar[0]++;p.go.push([0,q,n,pvM(p)]);if(r.asist==='yo'&&q!==k)p.as[k]=(p.as[k]||0)+1;p.x=90;p.y=50;pvDi(p,'gol',0,q===k?`¡Gol de ${yo}! ${tx}`:`¡Gol de <b>${pvAp(q)}</b>! ${r.asist==='yo'?'La puso':'La empezó'} ${esc(mjAp())}`);tit=q===k?'Gol tuyo':`Gol de ${mcJ(q)?apellidoJ(mcJ(q)[0],mcJ(q)[3]):''}`;ic='gol';}
  else if(r.gol===-1){const x=suyo();p.gr++;p.ti[1]++;p.ar[1]++;p.go.push([1,Math.max(0,x.x),0,pvM(p)]);p.x=10;p.y=50;const a=apellidoJ(x.j[0],x.j[3]);pvDi(p,'gol',1,`Gol de ${esc(a)} para ${esc(nombre(p.r))}`);tit=`Gol de ${a}`;ic='mal';}
  else{if(ic==='afuera')p.ti[0]++;else if(!S.mj.pu&&r.sale){p.ti[1]++;p.ar[1]++;p.at=(p.at||0)+1;}pvDi(p,r.sale?'at':'ti',0,`${yo}: ${esc((tit||tx).replace(/^./,c=>c.toLowerCase()))}`);}
  b.r+=((r.nota||0)-MJ_NO0[S.mj.pu])*1.5;b.t+=r.tec||0;b.h+=r.hin||0;b.pi+=r.pier||0;b.j.push([pvM(p),tx||tit,tit,ic]);
  if(r.tarjeta==='ro'||r.tarjeta==='am'&&p.am[k])pvRoja(p,k,i,r.tarjeta==='am'?1:0);else if(r.tarjeta==='am'){p.am[k]=p.min;pvDi(p,'am',0,`Amarilla para ${yo}`);}
}
function mjNota(p){ // tu nota sale de lo que hiciste, más algo del resultado
  const b=p.mj;if(!b||p.en[b.k]==null)return;const k=b.k,mi=pvJugo(p,k),f=Math.min(1,mi/70),d=Math.sign(p.gm-p.gr),at=S.mj.pu<=4,lv=mjJ()[5]-S.teams[p.r].lv;
  p.no[k]=+mjLim(6.05+.25*f+gauss()*.28*f+b.r+d*.25*f+(at?(p.gr?-.16*Math.max(0,p.gr-1):.35):0)*f+mjLim(lv*.02,-.25,.25)*f+(S.mj.pu?0:(p.at||0)*.09)-(p.am[k]?.2:0)-(p.ro.some(r=>r[0]===k)?1.4:0),2.5,10).toFixed(1);
}
function mjPartido(cid,p,d){ // terminó: qué te dejó
  const M=S.mj,b=p.mj,m=S.mc,A=M.an;if(!b)return;const k=b.k,mi=p.en[k]==null?0:Math.max(1,pvJugo(p,k)),R=b.fin={mi,t0:Math.round(M.tec),h0:Math.round(M.hin),e0:b.e0,x:null};
  if(!mi){if(!b.no)M.hin=mjLim(M.hin-.3,0,100);}
  else{const no=p.no[k]||6,Q={...M.q};A.pj++;A.mi+=mi;A.no+=no;A.nn++;A.g+=p.go.filter(g=>!g[0]&&g[1]===k).length;A.a+=p.as[k]||0;if(p.am[k])A.am++;if(p.ro.some(r=>r[0]===k))A.ro++;
    M.tec=mjMueve(M.tec,mjLim(b.t*.4+(no-6.35)*2.6,-6,6));M.hin=mjMueve(M.hin,mjLim(b.h*.35+(no-6.4)*2.4+d*.4,-6,6));
    m.en[k]=Math.max(12,Math.round(b.e0-(b.e0-pvPiernas(p,k))*.8+b.pi*.5));
    const L=S.se.ligas[(mcLiga()||{}).id],n=Math.max(22,L?L.rounds.length:30);mjTodo(mjCrece(mjEdad())*.62/n*Math.min(1.1,mi/85)*mjLim(.3+(no-5.7)*.72,.12,2.1)*mjFalta());mjPone();
    const s=Object.keys(M.q).filter(x=>Math.round(M.q[x])>Math.round(Q[x]));if(s.length)R.x=[s[0],1];}
  if(!R.x){const w=mjPeso(M.pu),s=Object.keys(M.q).filter(x=>w[x]>=.1).map(x=>[x,(M.q[x]+.5)%1]).sort((a,b)=>b[1]-a[1])[0];if(s[1]>.55)R.x=[s[0],0];}
  R.t1=Math.round(M.tec);R.h1=Math.round(M.hin);R.e1=mcEn(k);
}
function mjFecha(){ // después de cada fecha: las piernas vuelven, y todo tiende a calmarse
  const M=S.mj,m=S.mc,k=mjK();if(M.ret)return;M.tec+=(50-M.tec)*.03;M.hin+=(45-M.hin)*.025;const e=mcEn(k);m.en[k]=Math.min(100,Math.round(e+(100-e)*(mjEdad()>31?.46:.52)));
  const d=tiFalta(k);if(d>0&&M.leV!==m.les[k]){M.leV=m.les[k];if(d>=2)M.le={d};}if(M.le&&d<2)M.le=null;
}
/* --- el año que se cierra --- */
const mjAnio=()=>({pj:0,mi:0,g:0,a:0,no:0,nn:0,am:0,ro:0});
function mjCierre(h){
  const M=S.mj,m=S.mc,j=mjJ(),t=m.club,e=edadJ(j),A=M.an,id=Object.keys(h.ligas).find(x=>h.ligas[x].tabla.some(r=>r[0]===t)),l=id&&h.ligas[id],pos=l?l.tabla.findIndex(r=>r[0]===t)+1:0,no=A.nn?A.no/A.nn:0,ro=S.se.ligas[id]?S.se.ligas[id].rounds.length:30,part=Math.min(1,A.mi/(80*ro));if(M.ret)return;
  const camp=!!l&&campeonesDe(l).includes(t)&&A.pj>0,cop=A.pj?Object.values(h.copas).filter(c=>c.champ===t&&!c.promo).map(c=>c.name):[],nv0=Math.round(mjMedia(M.q0,M.pu));
  // el techo se mueve: una gran temporada de joven lo sube, y no jugar lo baja
  if(e<=27)M.te=mjLim(M.te+mjLim((no-6.3)*4,-2.4,2.6)*(no>6.3?M.te>88?.4:M.te>84?.65:1:1)*Math.min(1,part*1.3)*(e<=23?1:.6)-(part<.2?e<=18?.3:1:0),50,96);
  if(e>=31){const x=[.7,1.2,2,2.7,3.3,3.9,4.5,5,5.5][Math.min(8,e-31)]*(.7+Math.random()*.6)*(part>.5?.92:1.08),D={vel:1.7,fis:1.35,gam:.9,ref:1,sal:.8,def:.65,rem:.45,jue:.3,pas:.1};for(const k in M.q)M.q[k]=mjLim(M.q[k]-x*D[k]*Math.min(1.1,M.q[k]/72),12,97);M.te=Math.min(M.te,mjMedia(M.q,M.pu)+2);}
  {const x=mjMedia(M.q,M.pu)-M.te;if(e>=19&&x>0)for(const k in M.q)M.q[k]=mjLim(M.q[k]-x*.4,12,97);} // el que no rinde se estanca y pierde un poco
  mjPone();M.his.push({y:h.year,t,l:l?l.name:'',tier:l?l.tier:1,pos,camp,cop,pj:A.pj,g:A.g,a:A.a,no:+no.toFixed(2),nv:j[5]});
  M.fs={q0:M.q0,q1:{...M.q},nv0,e,camp,cop,l:l?l.name:'',pos,sube:!!l&&l.asc.includes(t),baja:!!l&&l.desc.includes(t),an:{...A}};
  M.le=null;M.of=e>=39?[]:mjOfertas(no,part,e);
}
function mjNueva(){ // empieza otro año
  const M=S.mj,m=S.mc;Object.assign(m,{dt:mjDT(m.club),en:{},les:{},pg:[],al:{},gl:{},am:{},sus:{},pj:{},inf:{},tr:{},bal:[0,0,0,0],nov:[],pide:mcPide(m.club),fal:[],on:[],f:mjForma(m.club,M.pu)});delete m.tac;
  M.an=mjAnio();M.q0={...M.q};M.pl=M.sem=M.fs=M.of=M.le=null;M.leV=0;M.tec=50+(M.tec-50)*.6;mjPone();mjOnce();S.miPais=S.teams[m.club].p;usarMiPais();const l=mcLiga();if(l){ui.liga=l.id;ui.pais=l.p;}
}
/* --- los contratos --- */
const mjRed=v=>{const u=Math.pow(10,Math.max(1,Math.floor(Math.log10(v))-1));return Math.max(200,Math.round(v/u)*u);};
const mjSueldo=(L,t,d)=>mjRed(9e3*Math.pow(valorDe(L,L,26,S.teams[t])/135e3,.72)*mjLim(1+d*.035,.72,1.3));
// tu lugar en ese equipo: cuánto le sacás (o te saca) el que juega en tu puesto
function mjLugarEn(t,L){const pu=S.mj?S.mj.pu:S.mjN.pu,V=S.jug[t].filter(j=>!j[13]).map(j=>j[5]-puLejos(j,pu)).sort((a,b)=>b-a);return L-(V[pu===2||pu===5?1:0]||40);}
const mjRol=d=>d>=5?['Figura del equipo',100,'Jugás siempre']:d>=.5?['Titular',85,'Jugás casi siempre']:d>=-5?['Vas a pelear el puesto',45,'Jugás de a ratos']:['Arrancás en el banco',20,'Entrás de a poco'];
function mjCopas(y){ // qué copa internacional juega cada club ese año
  const o={};for(const c of copas())if(c.p==='INT'&&!c.efecto&&tocaCopa(c,y))try{const ts=y===S.year&&S.se.copas[c.id]&&S.se.copas[c.id].teams||clasificados(c,'anterior').map(x=>x.id||x);for(const t of ts)if(!o[t]&&typeof t==='string')o[t]=c.name.replace(/^(Copa|CONMEBOL|UEFA|AFC|CAF|Concacaf)\s+/i,'').replace(/^(Copa|CONMEBOL|UEFA)\s+/i,'');}catch(e){}return o;
}
function mjOferta(t,L,C,an){const d=mjLugarEn(t,L),[rol,ju,jt]=mjRol(d);return{t,d:+d.toFixed(1),rol,ju,jt,s:mjSueldo(L,t,d),an,co:C[t]||'',ped:0};}
function mjOfertas(no,part,e){
  const M=S.mj,m=S.mc,j=mjJ(),L=mjMedia(M.q,M.pu),yo=S.teams[m.club],C=mjCopas(S.year+1),libre=M.ct.h<=S.year,az=Math.random,ed=e+1,futuro=ed<=22?mjLim((mjTecho()-L)/8,0,1.6):0,B=[],aj=ed<=21?-8:ed<=23?-6:-4.5;
  for(const l of ligas()){if(l.p==='INT'||l.tier>2)continue;const mc=contClub(l.p)===contClub(yo.p),eu=contClub(l.p)==='E',lejos=/^(KSA|USA|MEX|QAT|UAE|JPN|CHN)$/.test(l.p);
    for(const t of l.teams){const T=S.teams[t];if(!T||t===m.club||T.filial||!S.jug[t]||clasicoNombre(t,m.club)&&az()<.9)continue;
      if(!mc&&!(eu&&T.lv>=58&&(L>=65||ed<=22&&mjTecho()>=78&&L>=60))&&!(lejos&&ed>=29)&&l.p!==j[3])continue;
      if(!libre&&T.lv<yo.lv+1.5||T.lv>L+3+mjLim((no-6.3)*6,-3,5)+futuro*2.5||T.lv<L-(libre?11:7))continue;if(ed>=33&&T.lv>L+1)continue;
      const d=mjLugarEn(t,L);if(d<aj||d>13)continue;let w=az()*3+(l.p===yo.p?1.5:mc?.6:0)+(eu&&!mc?1.2:0)+(T.lv-yo.lv)*.14+futuro-(d<-3?1:0)+(l.p===j[3]&&ed>=31?1.5:0);B.push([w,t]);}}
  B.sort((a,b)=>b[0]-a[0]);const bien=(no-6.45)*1.1+(part-.35)*.9+(M.hin-50)*.008+(ed<=23?.15:0),n=libre?2:(az()<.35+bien?1:0)+(az()<bien-.15?1:0),R=[],ps={};
  for(const[,t]of B){if(R.length>=n)break;const p=S.teams[t].p;if(ps[p]>=1&&B.length>12&&az()<.6)continue;ps[p]=(ps[p]||0)+1;R.push(mjOferta(t,L,C,ed>=33?1:ed>=30?1+Math.floor(az()*2):2+Math.floor(az()*3)));}
  R.sort((a,b)=>S.teams[b.t].lv-S.teams[a.t].lv);if(!R.length&&!libre)return[];
  const o=mjOferta(m.club,L,C,ed>=33?1:2+Math.floor(az()*2)),quiere=!libre||o.d>=-7||ed<=21||M.hin>=72||!R.length;o.mio=1;if(!libre){o.q=1;o.s=M.ct.s;o.an=Math.max(1,M.ct.h-S.year);}else o.s=Math.max(o.s,mjRed(M.ct.s*(ed>=33?.6:.9)));if(quiere)R.splice(Math.min(1,R.length),0,o);return R;
}
// pedir más plata: una vez por oferta. Pueden aceptar, plantarse o irse
function mjPide(i){const M=S.mj,O=M?M.of:S.mjN.of,o=O[i];if(!o||o.ped||o.q)return;o.ped=1;const z=Math.random(),si=mjLim(.42+((M?M.hin:50)-50)*.006+o.d*.015,.2,.75);if(z<si){o.s=mjRed(o.s*(1.15+Math.random()*.2));o.av='Aceptaron';}else if(!o.mio&&O.length>1&&z>si+(1-si)*.5){O.splice(i,1);ui.mjO=0;ui.mjAv=`${nombre(o.t)} se retiró: era mucha plata`;return;}else o.av='No suben más';}
function mjEntra(j,t){const L=S.jug[t],o=L.find(x=>x[1]===S.mj.nu);if(o)o[1]=numLibre(L);j[1]=S.mj.nu;L.push(j);PLANT.clear();S.jugN=(S.jugN||0)+1;}
function mjFirma(o){
  const M=S.mj,m=S.mc,j=mjJ(),a=m.club;if(o.t!==a){S.jug[a].splice(S.jug[a].indexOf(j),1);j[11]=S.year+1;if(j[10]==null)j[10]=[];mjEntra(j,o.t);m.club=o.t;M.tec=48;M.hin=44;}
  M.ct={h:o.q?M.ct.h:S.year+o.an,s:o.s};nuevaTemporada();ui.tab='mcSem';ui.mjO=0;ui.mjAv='';
}
function mjSigue(){const M=S.mj,O=M.of||[];if(mjEdad()>=39)return mjRetiro();if(O.length){ui.tab='mcOf';ui.mjO=0;ui.mjAv='';return;}nuevaTemporada();ui.tab='mcSem';}
function mjRetiro(){const M=S.mj;M.ret={y:S.year,e:mjEdad(),t:S.mc.club};M.of=null;ui.tab='mjCar';}
/* --- empezar --- */
function mjEmpieza(){if(!S.jug)armarPlanteles(S);mjBorr();S.miPais=null;ui.tab='inicio';}
function mjBorr(){const ps=[...new Set(ligas().map(l=>l.p))].filter(p=>p!=='INT'),p=ps.includes('URU')?'URU':ps[0];S.mjN={paso:'crear',n:'',c:0,p,z:0,pu:7,nu:7,es:0};return S.mjN;}
const mjParecido=p=>{const ps=[...new Set(ligas().filter(l=>l.tier===1&&l.p!=='INT').map(l=>l.p))];if(ps.includes(p))return p;const c=ps.filter(q=>contClub(q)===contClub(p));return(c.length?c:ps)[hash(p)%(c.length||ps.length)];};
function mjPrimeras(){ // tres clubes chicos o medianos de tu país
  const N=S.mjN,p=mjParecido(N.p),l=ligas().filter(l=>l.p===p).sort((a,b)=>a.tier-b.tier)[0],T=l.teams.filter(t=>S.teams[t]&&!S.teams[t].filial&&S.jug[t]).sort((a,b)=>S.teams[b].lv-S.teams[a].lv),n=T.length,r=Math.random,ix=n<4?T.map((_,i)=>i):[.42,.66,.88].map(q=>Math.min(n-1,Math.floor(n*(q+r()*.1)))),E=[...new Set(ix)].map(i=>T[i]);
  while(E.length<3&&E.length<n)E.push(T.find(t=>!E.includes(t)));
  const me=E.reduce((s,t)=>s+S.teams[t].lv,0)/E.length,L=mjLim(mjLim(Math.min(...E.map(t=>-mjLugarEn(t,0)))-4.5,me-11,me-6.5),22,62),C=mjCopas(S.year);N.L=+L.toFixed(1);N.of=E.map((t,i)=>mjOferta(t,L,C,2+i%2));N.paso='of';ui.mjO=0;
}
function mjArranca(o){
  const N=S.mjN,t=o.t,T=S.teams[t];let n=N.n.trim();while(Object.values(S.jug).some(L=>L.some(j=>j[0]===n&&j[4]===S.year-17)))n+=' ';
  S.mj={n:N.n.trim(),c:N.c,p:N.p,z:N.z,nu:N.nu,pu:N.pu,es:N.es,q:mjNace(N.pu,N.es,N.L),te:Math.max(76+Math.random()*5,N.L+10),tec:47,hin:46,y0:S.year,sel:null,sem:null,pl:null,ct:{h:S.year+o.an-1,s:o.s},an:mjAnio(),his:[],vis:[],le:null,of:null,fs:null,ret:null};
  const j=[n,N.nu,PU_L(N.pu),N.p,S.year-17,40,60,0,0,null,[],S.year,''+N.pu,1];mjEntra(j,t);
  S.mc={dt:mjDT(t),club:t,plata:0,hasta:9999,cl:0,pide:mcPide(t),conf:60,f:mjForma(t,N.pu),on:[],en:{},les:{},pg:[],al:{},gl:{},am:{},sus:{},inf:{},tr:{},pj:{},bal:[0,0,0,0],nov:[],his:[],can:[],fal:[]};
  mjPone();S.mj.q0={...S.mj.q};mjOnce();S.miPais=T.p;usarMiPais();const l=mcLiga();if(l){ui.liga=l.id;ui.pais=l.p;}ui.eqPais=T.p;delete S.mjN;ui.mjModo=false;ui.tab='mcSem';mjCarga();
}
/* --- el reloj del partido: como en Mi club, pero se frena cuando te toca una --- */
let MJ_EL=null;
// las pantallas propias entran enteras: no se desplazan
function mjFijo(){const f=!!S.mj&&/^(mcSem|mjYo|mjEq|mjCar)$/.test(ui.tab)&&!document.body.classList.contains('en-inicio');document.body.classList.toggle('mj0',f);if(f)scrollTo(0,0);}
function mjTic(ms=0){
  if(!MJ_OK&&!MJ_NO)mjCarga();
  clearTimeout(tPv);const p=pvA(),va=!!p&&p.st==='viv'&&!p.pa&&!!$('.ptd.viv');sonFondo();if(!va)return;
  tPv=setTimeout(()=>{const p=pvA();if(!p||p.st!=='viv'||p.pa||!$('.ptd.viv'))return;const n=p.ev.length,on=p.on.join(),g0=p.gm,g1=p.gr;let r=pvCon(()=>mjMin(p));if(r!=='jug'&&p.gm>g0)r='gol';else if(r!=='jug'&&p.gr>g1)r='golr';const de=r==='gol'?2800:r==='golr'?2000:r==='agr'?700:0;
    if(r==='jug'){guardarYa();render();return;}if(r==='gol'||r==='golr')sonPasa(r==='gol'?'gol':'contra');else sonMinuto(p,n);
    if(p.st==='fin'){const fin=()=>{ui.pvf=pvCierra();sonFinal();render();};if(de){pvPinta(p,n,r);tPv=setTimeout(fin,de);}else fin();return;}
    if(r==='ent'||p.ent2){const pausa=()=>{p.ent2=0;p.pa=1;p.ent=1;son('pito2');guardar();render();};if(de){pvPinta(p,n,r);tPv=setTimeout(pausa,de);}else pausa();return;}
    // un cambio redibuja la pantalla: si en ese minuto hubo gol, primero se ve el festejo entero
    if(p.on.join()!==on){guardar();if(de){pvPinta(p,n,r);tPv=setTimeout(()=>{if(pvA()===p&&$('.ptd.viv'))render();},de);}else render();return;}if(r&&r!=='agr')guardar();pvPinta(p,n,r);mjTic(de);},PV_MS+ms);
}
function mjMonta(){ // pone la jugada en pantalla. Si ya estaba, la deja como está
  const p=pvA(),g=p&&p.mj&&p.mj.jg,V=$('#mjj');if(!g||!V){if(MJ_EL&&!g){try{Jugadas.saca();}catch(e){}MJ_EL=null;}return;}
  if(MJ_EL&&MJ_EL.x===g.x){if(V!==MJ_EL)V.replaceWith(MJ_EL);return;}
  const cierra=r=>{const q=pvA();if(!q||!q.mj||q.mj.jg!==g)return;pvCon(()=>mjAplica(q,r));q.mj.jg=null;try{Jugadas.saca();}catch(e){}MJ_EL=null;guardarYa();render();},solo=()=>{const i=g.ch==null?Math.floor(g.u2*3):g.ch;cierra(mjRes(g.J,i,g.u<g.J.op[i].p,g.u2));},
    marca=x=>`<header class="pt-cab"></header>${pvCon(()=>pvMarca(x===1?{...p,gm:p.gm+1}:x===-1?{...p,gr:p.gr+1}:p))}`;
  // ya habías elegido cuando se cerró el juego: vale esa, sin volver a elegir
  if(g.J.gen||g.ch!=null&&!(g.J.h||[]).length&&mjHay())return void setTimeout(solo);
  if(mjHay()&&(g.J.h||[]).length){const r=Jugadas.queda(g.J);if(r)return void setTimeout(()=>cierra(r));}
  if(!mjHay()){if(!V.dataset.e){V.dataset.e=1;mjCarga().then(()=>{if(mjHay())mjMonta();else solo();});}return;}
  MJ_EL=V;V.x=g.x;try{Jugadas.monta(V,g.J,{cab:marca(0),marca,quieto:reduceMov(),suena:(q,o)=>q==='patea'||q==='toca'?son(q,o):sonPasa(q,o),suerte:(i,q,n)=>{g.ch=i;return(n?Math.random():g.u)<q;},elige:()=>{guardarYa();},fin:cierra});}catch(e){console.error(e);MJ_EL=null;solo();}
}
// el tratamiento de la lesión
const mjEsp=d=>Math.max(1,Math.round(d*.5));
function mjCura(){const M=S.mj,m=S.mc,k=mjK(),d=tiFalta(k),v=ui.mjL||'des';ui.mjL=null;if(!M.le||d<1){M.le=null;return;}if(v==='esp'&&M.leY!==S.year){M.leY=S.year;m.les[k]=S.se.fecha+mjEsp(d);}else if(v==='inf'){delete m.les[k];m.inf=m.inf||{};m.inf[k]={h:S.se.fecha+d,d};m.en[k]=Math.min(mcEn(k),72);}M.leV=m.les[k]||0;M.le=null;M.pl=null;}
function mjTrasPartido(){if(S.mj){ui.irFecha=false;scrollTo(0,0);}if(S.mj&&S.mj.le&&!S.se.fin){ui.mjV=ui.tab;ui.tab='mjLes';ui.mjL='des';}}
function mjJugar(){ // el botón de jugar. Devuelve si ya se ocupó
  if(S.mj.ret||S.se.fin)return true;if(S.mj.le){ui.mjV='mcSem';ui.tab='mjLes';ui.mjL='des';return true;}if(!pvAbrir())return false;
  const p=pvA();if(p.mj&&p.mj.no){pvSolo(p);pvCierra();pvSigue();mjTrasPartido();}return true;
}
function mjAct(a,v){
  const M=S.mj,N=S.mjN;
  switch(a){
    case'mjCara':N.c=(N.c+(+v)+MJ_CARAS.length)%MJ_CARAS.length;return true;
    case'mjPie':N.z=+v;return true;
    case'mjNu':N.nu=(N.nu+(+v)-1+99)%99+1;N.nuT=1;return true;
    case'mjPu':N.pu=+v;N.es=0;if(!N.nuT)N.nu=mjNum()[+v];return true;
    case'mjEs':N.es=+v;return true;
    case'mjSeg1':if(!N.n.trim()){const i=$('.mj-da input');if(i){i.classList.add('falta');i.focus();}return false;}mjPrimeras();guardar();scrollTo(0,0);return true;
    case'mjAtras':if(N){if(N.paso==='of')N.paso='crear';else ui.partidas=true;return true;}ui.tab=ui.tab==='mcOf'?'temporada':S.se.fin?'mjCar':'mcSem';return true;
    case'mjVer':ui.mjO=+v;ui.mjAv='';return true;
    case'mjPlata':mjPide(+v);guardar();return true;
    case'mjFirma':{const o=(N?N.of:M.of)[+v];if(!o)return true;if(N)mjArranca(o);else mjFirma(o);guardarYa();scrollTo(0,0);return true;}
    case'mjSel':if(mjHecho())return false;M.sel=v;guardar();return true;
    case'mjSigue':mjSigue();guardarYa();scrollTo(0,0);return true;
    case'mjRet':confirmar('mjRet',()=>{mjRetiro();guardarYa();});return false;
    case'mjTemp':ui.tab='temporada';scrollTo(0,0);return true;
    case'mjLe':ui.mjL=v;return true;
    case'mjCura':mjCura();ui.tab=ui.mjV||'mcSem';ui.mjV=null;guardar();return true;
    case'mjHasta':while(!S.se.fin&&!mcProx().length)jugarFecha();if(!S.se.fin){ui.rev=null;ui.tab='mcSem';guardarYa();return true;}ui.rev=null;ui.ronda={};ui.tab='temporada';guardarYa();return true;
    case'mjOtra':ui.partidas=true;ui.tab='inicio';return true;
  }return false;
}
function pfMj(h){const x=S.mj.his[S.mj.his.length-1];PF.mj=(PF.mj||0)+1;if(!x||x.y!==h.year)return;PF.ti+=(x.camp?1:0)+x.cop.length;if(Object.entries(h.copas).some(([id,c])=>c.champ===S.mc.club&&x.pj&&(comp(id)||{}).p==='INT'))pfLogro('int');}
/* ===== lo que se ve ===== */
const mjSrc=id=>{const t=S.teams[id];return t.escudo==='db'?ESC[id]:t.escudo;};
/* --- tu futbolista: mismo dibujo plano que el técnico, más joven y con la camiseta del club ---
   cara: [piel, sombra, pelo, corte (0 corto con volumen, 1 rulos, 2 largo con vincha, 3 rapado, 4 mechón al costado, 5 rodete), barba (0 no, 1 candado corto)] */
const MJ_CARAS=[['#E2AD86','#C68B66','#3B271D',0,0],['#8A5A3C','#6F452C','#17120F',1,0],['#F0C3A0','#DDA47F','#8A5227',4,0],['#C48A62','#A87049','#241A15',3,1],['#D9A27C','#C08863','#2A1C16',2,0],['#6E4530','#553322','#120E0C',3,0],['#F0C3A0','#DDA47F','#C98B3A',0,0],['#D9A27C','#C08863','#1F1612',5,1]];
let mjFn=0;
const mjPelo=(c,cor)=>({
0:`<path d="M99 106C95 92 97 82 101 76L169 76C173 82 175 92 171 106L167 92C160 84 110 84 103 92Z" fill="${c}" opacity=".72"/><path d="M100 86C92 62 108 42 134 41C150 36 178 50 171 86C164 80 158 78 150 79C134 82 116 76 108 79C104 80 102 83 100 86Z" fill="${c}"/><path d="M112 58C122 50 138 49 150 54" stroke="#fff" stroke-opacity=".13" stroke-width="5" fill="none" stroke-linecap="round"/>`,
1:`<path d="M98 108C94 90 97 78 103 72H167C173 78 176 90 172 108L167 90H103Z" fill="${c}" opacity=".75"/>${[[104,72,13],[114,58,15],[131,50,16],[149,52,15],[163,63,14],[168,77,10],[120,70,12],[136,68,13],[152,70,12],[101,83,8]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`).join('')}${[[112,55],[131,46],[150,50],[163,62]].map(([x,y])=>`<path d="M${x-6} ${y+3}q6-7 12 0" stroke="#fff" stroke-opacity=".12" stroke-width="3" fill="none"/>`).join('')}`,
2:`<path d="M100 92C100 66 116 56 135 56C154 56 170 66 170 92Z" fill="${c}"/><path d="M95 128C86 72 104 43 136 43C168 43 184 72 175 128C172 110 170 96 164 82C148 88 128 82 120 74C112 86 99 96 95 128Z" fill="${c}"/><path d="M99 84C112 74 156 74 171 84L170 91C154 82 116 82 100 91Z" fill="#F2F4F8"/>`,
3:`<path d="M98 104C94 68 110 51 135 51C160 51 176 68 172 104C170 92 167 84 161 79C146 73 124 73 109 79C103 84 100 92 98 104Z" fill="${c}" opacity=".86"/>`,
4:`<path d="M98 108C94 92 96 80 101 74L168 74C174 82 176 94 172 108L167 92C160 86 110 86 103 92Z" fill="${c}" opacity=".8"/><path d="M99 90C90 62 112 40 142 42C168 42 182 62 172 88C168 80 164 74 156 70C146 82 122 90 99 90Z" fill="${c}"/>`,
5:`<circle cx="135" cy="36" r="13" fill="${c}"/><path d="M97 106C92 66 108 46 135 46C162 46 178 66 173 106C170 88 162 72 135 70C108 72 100 88 97 106Z" fill="${c}"/>`})[cor];
const mjFig=(i,tid,num,{vb='0 0 270 316',fondo=true,col=null,arq=false}={})=>{
  const[piel,som,pe,cor,bar]=MJ_CARAS[i%MJ_CARAS.length],t=tid&&S.teams[tid],[a,b]=arq&&t?['#2E9E6B','#1E7450']:t?colores(t):col||['#F2F4F8','#C9D3E6'],fr=t&&!arq&&FRANJAS.has(t.n),k='mjf'+(++mjFn);
  const C='M92 201L116 187C122 200 148 200 154 187L178 201L196 210C200 240 199 280 199 316H71C71 280 70 240 74 210Z',mi='M92 201L72 208C54 216 46 236 41 268L74 276C78 262 80 250 81 240Z',md='M178 201L198 208C216 216 224 236 229 268L196 276C192 262 190 250 189 240Z';
  const banda=fr?[71,97,123,149,175].map((x,n)=>n%1===0?`<rect x="${x+13}" y="180" width="13" height="140" fill="${b}"/>`:'').join(''):'';
  const fondoS=fondo?dtSvg(0).match(/<svg[^>]*>([\s\S]*?)<path d="M52 316/)[1]:'';
  return`<svg class="mjf" viewBox="${vb}" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><defs><clipPath id="${k}"><path d="${C}"/></clipPath></defs>${fondoS}
<path d="M44 262C40 284 38 300 38 316H70C71 300 73 286 74 270Z" fill="${piel}"/><path d="M226 262C230 284 232 300 232 316H200C199 300 197 286 196 270Z" fill="${piel}"/><path d="M62 270L74 270C73 286 71 300 70 316H60C60 300 61 284 62 270Z M196 270L208 270C209 284 210 300 210 316H200C199 300 197 286 196 270Z" fill="${som}"/>
<path d="${mi}" fill="${fr?a:b}"/><path d="${md}" fill="${fr?a:b}"/><path d="M41 268L74 276L76 268L43 260Z M229 268L196 276L194 268L227 260Z" fill="${!t&&col?col[2]:fr?b:a}"/>
<path d="${C}" fill="${a}"/><g clip-path="url(#${k})">${banda}<path d="M71 222C78 250 79 290 77 316H66V210Z M199 222C192 250 191 290 193 316H204V210Z" fill="#0B1530" opacity=".16"/></g>
<path d="M92 201C84 214 81 226 81 240 M178 201C186 214 189 226 189 240" stroke="#0B1530" stroke-opacity=".28" stroke-width="2" fill="none"/>
<path d="M119 160h32v28c0 9-8 14-16 14s-16-5-16-14z" fill="${som}"/><path d="M113 187C120 206 150 206 157 187L161 190C154 214 116 214 109 190Z" fill="${t?b:col?col[2]:'#8FA3C9'}"/>
<path d="M99 106c0-32 16-46 36-46s36 14 36 46c0 36-17 66-36 66s-36-30-36-66z" fill="${piel}"/><ellipse cx="98" cy="118" rx="6.500" ry="10.500" fill="${som}"/><ellipse cx="172" cy="118" rx="6.500" ry="10.500" fill="${som}"/>
${bar?`<path d="M117 146q18-9 36 0c1 13-7 24-18 24s-19-11-18-24z" fill="${pe}" opacity=".85"/><path d="M123 151q12-4 24 0q-4 7-12 7t-12-7z" fill="${piel}"/>`:''}
<path d="M121 148q14 11 28 0q-3 12-14 12t-14-12z" fill="#fff"/><path d="M121 148q14 11 28 0" stroke="${som}" stroke-width="2.500" fill="none" stroke-linecap="round"/>
${mjPelo(pe,cor)}<path d="M110 102q9-6 18-2M142 100q9-4 18 2" stroke="${pe}" stroke-width="4.500" fill="none" stroke-linecap="round"/><circle cx="120" cy="114" r="3.500" fill="#1B1512"/><circle cx="150" cy="114" r="3.500" fill="#1B1512"/><path d="M135 115l-3 15q4 4 8 1" stroke="${som}" stroke-width="3.200" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
${num?`<text x="${t?118:135}" y="252" text-anchor="middle" style="font:800 46px/1 var(--tit)" ${/^#f[0-9a-f]f/i.test(a)&&!fr||!t?`fill="${t?b:'#16244A'}"`:'fill="#fff" stroke="#0B1530" stroke-width="7" stroke-linejoin="round" paint-order="stroke"'}>${num}</text>`:''}${t&&mjSrc(tid)?`<image href="${mjSrc(tid)}" x="148" y="217" width="30" height="30"/>`:''}</svg>`;};
const MJ_TABS=[['mcSem','La semana'],['mjYo','Mi jugador'],['mjEq','Equipo'],['ligas','Tabla'],['copas','Copas'],['mjCar','Mi carrera']];
const mjNv=n=>`<em class="nv ${nvC(n)}">${n}</em>`,mjDin=v=>v>=9.95e5?'US$ '+(v/1e6).toFixed(1).replace('.',',').replace(',0','')+' M':v>=1e3?'US$ '+String(+(v/1e3).toFixed(v<1e4?1:0)).replace('.',',')+' mil':'US$ '+v;
const mjMed=(n,v,tx,de)=>`<div class="mj-me"><div><span>${n}${de!=null&&v!==de?`<em class="${v>de?'su':'ba'}">${v>de?'+':'−'}${Math.abs(v-de)}</em>`:''}</span><b>${tx}</b></div><i role="img" aria-label="${v} de 100"><u style="width:${v}%"></u>${de!=null&&v!==de?`<s style="left:${Math.min(v,de)}%;width:${Math.abs(v-de)}%" class="${v>de?'su':'ba'}"></s>`:''}</i></div>`;
const mjTxP=v=>v>=88?'A pleno':v>=66?'Bien':v>=45?'Cansado':'Fundido',mjTxT=v=>v>=85?'Sos su preferido':v>=64?'Confía en vos':v>=44?'Te observa':v>=25?'Tiene dudas':'No te quiere',mjTxH=v=>v>=86?'Sos ídolo':v>=74?'Corea tu nombre':v>=57?'Te quiere':v>=38?'Te conoce poco':v>=22?'Murmura':'Te silba';
const mjTit=(t,sub='',bot='',at='mjAtras')=>`<header class="top mj-tit">${at?CASA_BTN('mcAtras','','Volver').replace('data-act="mcAtras"',`data-act="${at}"`):''}<div class="mc-tit"><h1>${t}</h1>${sub?`<p>${sub}</p>`:''}</div>${bot?`<div class="acciones">${bot}</div>`:''}</header>`;
const mjPant=(cab,c,k='')=>`<div class="mcw mjw ${k}">${cab}${c}</div>`,mjBoton=(a,t,v='',c='btn prim')=>`<button class="${c}" data-act="${a}"${v!==''?` data-v="${v}"`:''}>${t}</button>`;
// la foto con el nombre y un dato a la derecha
const mjCorto=n=>n.length>16&&n.includes(' ')?n[0]+'. '+mjAp():n,mjFoto=(sub,der='',{vb='0 26 270 290',nom=mjCorto(S.mj.n),t=S.mc.club}={})=>`<section class="mj-yo">${mjFig(S.mj.c,t,S.mj.nu,{vb,arq:!S.mj.pu})}<footer><div><b class="${nom.length>16?'xl':nom.length>12?'l':''}">${esc(nom)}</b><span>${sub}</span></div>${der}</footer></section>`;
// la cancha parada con los diez puestos, el arco rival arriba. q: {puesto: clase}
const MJ_LU=[[50,93],[84,75],[50,79],[16,75],[50,64],[50,50],[50,35],[84,24],[16,24],[50,14]];
const mjCancha=(q,tocar)=>`<div class="mj-ca"><svg viewBox="0 0 160 220" preserveAspectRatio="none" aria-hidden="true">${[0,2,4,6].map(i=>`<rect y="${i*27.5}" width="160" height="27.5" fill="#1C6245"/>`).join('')}<g fill="none" stroke="#F2F4F8" stroke-opacity=".34" stroke-width="1.4"><path d="M6 6H154V214H6z M6 110H154 M42 6V38H118V6 M62 6V18H98V6 M42 214V182H118V214 M62 214V202H98V214"/></g></svg><i class="cc"></i>${MJ_LU.map(([x,y],i)=>{const k=q[i]||'';return`<${tocar?'button':'span'} class="mj-pu ${k}" style="left:${x}%;top:${y}%"${tocar?` data-act="mjPu" data-v="${i}" aria-pressed="${k==='si'}" aria-label="${PUS[i][1]}"`:''}><b class="pu p${PU_L(i)}">${PUS[i][0]}</b></${tocar?'button':'span'}>`;}).join('')}</div>`;
/* --- crear --- */
function vMjNuevo(){
  const N=S.mjN.paso?S.mjN:mjBorr();if(N.paso==='of')return vMjOfer(N.of);
  const con=[...new Set(ligas().filter(l=>l.p!=='INT').map(l=>l.p))].sort((a,b)=>mjPais(a).localeCompare(mjPais(b))),otros=Object.keys(NACION).filter(p=>!con.includes(p)).sort((a,b)=>NACION[a].localeCompare(NACION[b])),op=p=>`<option value="${p}"${p===N.p?' selected':''}>${esc(mjPais(p)||p)}</option>`,fl=(d,l,p)=>`<button class="mj-fl" data-act="mjCara" data-v="${d}" style="${p}" aria-label="${l}">${MCI(d<0?'<path d="M15 5l-7 7 7 7"/>':'<path d="M9 5l7 7-7 7"/>')}</button>`;
  return mjPant(mjTit('Tu futbolista','Arrancás a los 17, con todo por delante',mjBoton('mjSeg1','Seguir')),`<div class="mj-cr">
<div class="mj-fo">${mjFig(N.c,null,N.nu)}${fl(-1,'Aspecto anterior','left:8px')}${fl(1,'Otro aspecto','right:8px')}</div>
<div class="mj-da"><label>Nombre<input type="text" maxlength="22" value="${esc(N.n)}" placeholder="Tu nombre" data-ch="mjN" autocomplete="off" spellcheck="false"></label><label>De dónde sos<select data-ch="mjP"><optgroup label="Con liga en esta partida">${con.map(op).join('')}</optgroup><optgroup label="Otros países">${otros.map(op).join('')}</optgroup></select></label><div class="mj-do"><span>Pie hábil</span><div class="seg"><button data-act="mjPie" data-v="0" aria-pressed="${!N.z}">Derecho</button><button data-act="mjPie" data-v="1" aria-pressed="${!!N.z}">Zurdo</button></div></div><div><span>Número</span><div class="mj-nu"><button data-act="mjNu" data-v="-1" aria-label="Número anterior">${MCI('<path d="M15 5l-7 7 7 7"/>')}</button><b class="num">${N.nu}</b><button data-act="mjNu" data-v="1" aria-label="Número siguiente">${MCI('<path d="M9 5l7 7-7 7"/>')}</button></div></div></div>
<div class="mj-dn"><span>Dónde jugás</span>${mjCancha({[N.pu]:'si'},true)}</div>
<div class="mj-es"><span>${PUS[N.pu][1]}, ¿cómo jugás?</span>${MJ_ES[N.pu].map(([n,d,c],i)=>`<button class="mj-op" data-act="mjEs" data-v="${i}" aria-pressed="${i===N.es}"><b>${n}</b><em>${mjQN(c,N.pu)}</em><small>${d}</small></button>`).join('')}</div></div>`);
}
/* --- las ofertas: el elegido con borde blanco y el único botón lima --- */
const mjLum=c=>{let h=/^#(..)(..)(..)/.exec(c);if(!h)return c.startsWith('hsl')?.12:.3;const f=x=>{x=parseInt(x,16)/255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4;};return .2126*f(h[1])+.7152*f(h[2])+.0722*f(h[3]);};
function vMjOfer(O){
  const N=S.mjN,M=S.mj,sel=Math.min(ui.mjO||0,O.length-1),nu=N?N.nu:M.nu,cla=t=>{const n=nombre(t).length;return n>19?'xl':n>13?'l':'';};
  const T=(o,i)=>{const[a,b]=colores(S.teams[o.t]),si=i===sel,l=ligas().find(l=>l.teams.includes(o.t)),q=(o.q?'Quedarme':o.mio?'Renovar':'Firmar')+(nombre(o.t).length>8?'':` ${o.q?'en':'con'} ${esc(nombre(o.t))}`);
    return`<article class="of-c${si?' si':''}" style="--c1:${a};--c2:${b};--cl:${mjLum(a)>.2?'#0B1530':'#fff'}"><header>${dot(o.t)}<div><h2 class="${cla(o.t)}">${esc(nombre(o.t))}</h2><small>${o.mio?'Tu club':esc(l&&(N||l.p===S.miPais)?l.name:PAISES[S.teams[o.t].p]||'')}</small></div><i class="of-f" aria-hidden="true"></i></header>
<div class="of-r">${camiseta(o.t,nu,(N||M).pu===0,96)}<div><b>${o.rol}</b><span>${o.jt}</span><i role="img" aria-label="${o.ju} de 100"><u style="width:${o.ju}%"></u></i></div></div>
<dl><div><dt>Sueldo</dt><dd>${mjDin(o.s)} <small>por mes</small></dd></div><div><dt>Contrato</dt><dd>${o.an} ${mjPl(o.an,'año','años')}${o.q?` <small>más</small>`:''}</dd></div><div><dt>Copas</dt><dd class="${o.co?o.co.length>14?'l':'':'no'}">${o.co?esc(o.co):'No juega'}</dd></div></dl>
<footer>${si?`<button class="btn prim" data-act="mjFirma" data-v="${i}">${q}</button>${o.q?'':o.ped?`<span class="of-av">${o.av||''}</span>`:`<button class="btn of-mas" data-act="mjPlata" data-v="${i}">Pedir más plata</button>`}`:`<button class="btn" data-act="mjVer" data-v="${i}">Ver esta oferta</button>`}</footer></article>`;};
  const libre=M&&M.ct.h<=S.year,sin=libre&&!O.some(o=>o.mio),sub=ui.mjAv?esc(ui.mjAv):N?'Elegí dónde empezar':sin?`${esc(nombre(S.mc.club))} no te renueva el contrato`:libre?'Terminó la temporada y se te vence el contrato':`Tenés contrato hasta fin de ${M.ct.h}, pero te vinieron a buscar`;
  return mjPant(mjTit('Te quieren',sub,!N&&mjEdad()>=34?mjBoton('mjRet',ui.conf==='mjRet'?'Tocá de nuevo para retirarte':'Retirarme','','btn'):''),`<div class="of n${O.length}">${O.map(T).join('')}</div>`);
}
/* --- arriba: tu club y el botón de jugar --- */
function vMjTop(){
  const m=S.mc,se=S.se,M=S.mj,p=mcPos(m.club),l=mcLiga(),sin=!se.fin&&!mcProx().length,ult=sin&&!mcQueda();
  const b=M.ret?mjBoton('mjOtra','Nueva carrera'):se.fin?mjBoton('mjTemp','Ver tu año'):M.le?mjBoton('jugar','Ver la lesión'):sin?mjBoton('mjHasta',ult?'Terminar la temporada':'Ir al próximo partido'):mjBoton('jugar',fePen()?esc(fePaso()):`${mcProx()[0]&&mcProx()[0].f===pvFe()?'Jugar':'Pasar'} la fecha ${se.fecha+1}`);
  return`${CASA_BTN()}<button class="mc-yo" data-act="equipo" data-id="${m.club}">${dot(m.club)}<span><b>${esc(nombre(m.club))}</b><small>${se.fin?`Terminó la ${se.year}`:p?`${p[0]}.º en ${esc(l.name)}, fecha ${se.fecha} de ${se.total}`:`${esc(l?l.name:'')}, temporada ${se.year}`}</small></span></button><div class="acciones">${b}</div>`;
}
/* --- la semana --- */
const MJ_OF=['arquero','lateral','zaguero','lateral','cinco','volante','enganche','extremo','extremo','delantero'],mjFechas=n=>n===1?'1 fecha':n+' fechas';
// sin partido fijado, ¿a tu club le puede quedar algo? Una etapa que no se sorteó (el Clausura mientras se juega la final del Intermedio), una llave o una copa en la que seguís vivo.
// Devuelve lo que sigue, o '' si de verdad terminó el año para vos
function mcQueda(){
  const t=S.mc.club,se=S.se;if(se.fin)return'';
  const fuera=(ko,ts)=>{let v=ts?ts.includes(t):true;for(const r of ko||[]){const x=r.ties.find(x=>x.a===t||x.b===t);if(!x)v=false;else if(x.w)v=x.w===t;else v=true;}return!v;};
  const et=(L,h)=>{if(!L||!L.etapas||se.fecha>=h)return'';for(const e of L.etapas){if(!e.empezo)return e.n;if(e.tipo==='llave'&&e.cup&&!e.gana&&!fuera(e.cup.ko,e.teams))return e.n;}return'';};
  const l=mcLiga(),L=l&&se.ligas[l.id],q=et(L,L?L.rounds.length:0);if(q)return q;
  for(const id in se.copas){const c=se.copas[id],u=c.fechas&&c.fechas[c.fechas.length-1];if(c.champ||!u||se.fecha>u||se.fecha===u&&!(se.cop||[]).includes(id))continue;
    // un repechaje o una liguilla de fin de año que todavía no se armó: con la tabla de hoy, ¿entrás?
    if(!c.teams){let v=false;try{v=clasificados(c.def,'actual').some(x=>(x&&x.id||x)===t);}catch(e){}if(v)return nomComp(id);continue;}
    if(!c.teams.includes(t))continue;
    if(c.L){if(et(c.L,1e9))return nomComp(id);continue;}if(!(c.ko||[]).length||!fuera(c.ko))return nomComp(id);}
  return'';
}
function vMjSem(){
  mjCarga();const M=S.mj,m=S.mc,j=mjJ(),k=jk(j),x=mcProx()[0],hoy=x&&x.f===pvFe(),t=m.club,ya=mjHecho(),el=ya?M.sem.id:mjElige(),e=mcEn(k),d=tiFalta(k);
  const P=hoy?mjCtx(mjPlan):null,co=P&&P.co&&mcJ(P.co),con=co?esc(apellidoJ(co[0],co[3])):'',Q=q=>{const p=mcPos(q),n=nombre(q).length;return`<button data-act="equipo" data-id="${q}">${dot(q)}<b class="${n>15?'xl':n>11?'l':''}">${esc(nombre(q))}</b><small>${p?p[0]+'.º':'Nivel '+lv(q)}</small></button>`;};
  let ti;if(d>0)ti=['ma','Estás lesionado',`Volvés en ${mjFechas(d)}`];else if(!hoy){const q=x?'':mcQueda();ti=['',x?`En la fecha ${pvFe()} no jugás`:q?'Esta semana no jugás':'No te quedan partidos este año',x?`Volvés en la ${x.f}`:q?`Lo que sigue: ${esc(q)}`:'Falta que terminen las copas'];}
  else if(P.no==='sus')ti=['ma','Estás suspendido','No podés jugar este partido'];else if(P.ch)ti=['bi','Te dan una oportunidad',con?`${con} descansa y arrancás vos`:'Arrancás de titular'];else if(P.ti)ti=['bi','Vas de titular',con?`${con}, tu competencia, va al banco`:'Nadie te pelea el puesto'];
  else ti=['re','Vas al banco',mcEn(k)<42?'El técnico te quiere dar descanso':con?P.d<-6?`${con} te lleva bastante ventaja`:P.d<-2.5?`Hoy ${con} está mejor que vos`:`${con} te gana por poco`:'Le toca a otro'];
  const cl=x&&clasicoNombre(t,x.r),tit=!x?(mcQueda()?'Semana libre':'La temporada'):cl&&hoy?esc(cl):`${S.se.ligas[x.c]?`Fecha ${x.f}`:esc(nomComp(x.c).replace(/^CONMEBOL |^UEFA /,''))}, ${x.n?'en cancha neutral':x.loc?'de local':'de visitante'}`;
  return`<div class="mj-se">${mjFoto(`${edadJ(j)} años, ${MJ_OF[M.pu]}`,mjNv(j[5]))}
<section class="mc-p mj-px"><h2 class="${tit.length>27?'l':''}">${tit}</h2>${x?`<div class="mj-du${Math.max(nombre(t).length,nombre(x.r).length)>11?' la':''}">${Q(x.loc?t:x.r)}<em>vs.</em>${Q(x.loc?x.r:t)}</div>`:''}<div class="mj-ti ${ti[0]}"><b>${ti[1]}</b><span>${ti[2]}</span></div></section>
<section class="mc-p mj-tr"><h2>${ya?'Lo que hiciste esta semana':'¿Qué hacés esta semana?'}</h2><div>${mjOps().map(o=>{const[n,a,b]=mjEj(o);return`<button class="mj-op" data-act="mjSel" data-v="${o}" aria-pressed="${o===el}"${d>0||ya&&o!==el?' disabled':''}><b>${n}</b><small>${a}<br>${b}</small></button>`;}).join('')}</div></section>
<section class="mj-ms">${mjMed('Tus piernas',e,mjTxP(e))}${mjMed('El técnico',Math.round(M.tec),mjTxT(M.tec))}${mjMed('La hinchada',Math.round(M.hin),mjTxH(M.hin))}</section></div>`;
}
/* --- la ficha --- */
const mjBarra=(n,v,a)=>`<div class="mj-q"><span>${n}</span><i role="img" aria-label="${v} de 100"><u style="width:${Math.min(a,v)}%"></u>${v!==a?`<s class="${v<a?'ba':''}" style="left:${Math.min(a,v)}%;width:${Math.abs(v-a)}%"></s>`:''}</i><b class="num">${v}</b><small class="${v<a?'ba':''}">${v>a?'+'+(v-a):v<a?'−'+(a-v):''}</small></div>`;
const mjNota1=(s,n)=>n?(s/n).toFixed(1).replace('.',','):'–';
function vMjYo(){
  const M=S.mj,j=mjJ(),A=M.an,q={},X=PUS.map((p,i)=>[i,PU_X[M.pu][i]]).filter(x=>x[0]!==M.pu&&(x[0]===0)===(M.pu===0)),bi=X.filter(x=>x[1]<=4).map(x=>x[0]),ma=X.filter(x=>x[1]>4&&x[1]<=6).map(x=>x[0]);q[M.pu]='si';bi.forEach(i=>q[i]='bien');ma.forEach(i=>q[i]='mas');
  const CO=['Arquero','Lateral derecho','Zaguero','Lateral izquierdo','Volante central','Volante','Enganche','Extremo derecho','Extremo izquierdo','Delantero'],nom=L=>{L=L.slice();const o=[];if(L.includes(7)&&L.includes(8)){o.push('Extremo');L=L.filter(i=>i!==7&&i!==8);}if(L.includes(1)&&L.includes(3)){o.push('Lateral');L=L.filter(i=>i!==1&&i!==3);}o.push(...L.map(i=>CO[i]));const r=o.slice(0,2);if(r.join().length>19)r.pop();return r.map((x,n)=>n?x.toLowerCase():x).join(' o ');};
  return`<div class="mj-fi">${mjFoto(`${edadJ(j)} años, ${M.z?'zurdo':'derecho'}`,'',{vb:'0 36 270 280'})}
<section class="mc-p mj-cu"><h2>Tus cualidades</h2><p>Este año</p>${mjQs().map(k=>mjBarra(mjQN(k),Math.round(M.q[k]),Math.round(M.q0[k]))).join('')}</section>
<div class="mj-de"><section class="mj-ni">${mjNv(j[5])}<div><b>${mjTecho()>j[5]?`Podés llegar a ${mjTecho()}`:'Estás en tu mejor nivel'}</b><span>Valés ${plata(valorJ(j,S.mc.club))}</span></div></section>
<section class="mc-p mj-pt"><h2>Tu lugar</h2><div>${mjCancha(q)}<ul><li><b>${PUS[M.pu][1]}</b>Tu puesto</li>${bi.length?`<li><b>${nom(bi)}</b>También rendís</li>`:''}${ma.length?`<li class="m"><b>${nom(ma)}</b>Te cuesta</li>`:''}${M.pu?'':'<li><b>Solo el arco</b>Ahí no te cambia nadie</li>'}</ul></div></section></div>
<section class="mj-an"><h2>Este año</h2>${[[A.pj,mjPl(A.pj,'partido','partidos')],[A.g,mjPl(A.g,'gol','goles')],[A.a,mjPl(A.a,'asistencia','asistencias')],[mjNota1(A.no,A.nn),'de nota']].map(([a,b])=>`<div><b class="num">${a}</b><span>${b}</span></div>`).join('')}</section></div>`;
}
/* --- el equipo: lo arma el técnico, vos mirás --- */
function vMjEq(){
  const M=S.mj,m=S.mc,yo=mjJ(),sl=mcSlots(m.f),fin=S.se.fin||!mcProx().length&&!mcQueda();if(!fin)mjCtx(()=>{mjOnce();});
  const nom=(j,l)=>esc(apellidoJ(j[0],j[3])),fila=j=>{const k=jk(j),l=mcLes(k);return`<div class="jf${j===yo?' yo':''}">${puj(j)}<span class="no">${esc(j[0])}${l?`<small>Lesionado, ${mjFechas(tiFalta(k))}</small>`:''}</span><span class="nv ${nvC(j[5])}">${j[5]}</span></div>`;};
  const sup=mcL().filter(j=>!m.on.includes(jk(j))).sort((a,b)=>b[5]-a[5]);
  return`<div class="mc-eq mj-eq"><div class="cancha">${CANCHA}${sl.map(([,x,y],i)=>{const j=m.on[i]&&mcJ(m.on[i]);return j?`<div class="ju pj${j===yo?' yo':''}" style="left:${x}%;top:${y}%">${camiseta(m.club,j[1]||'',j[2]==='P',38)}${jugNom(j,false)}${jugNv(j[5])}</div>`:'';}).join('')}</div><section class="mc-sup"><p class="mj-eqd"><b>${m.f}</b>${m.on.includes(jk(yo))?'El técnico te pone de entrada':tiFalta(jk(yo))?'Te esperan de vuelta':'Por ahora, mirás desde el banco'}</p><div class="mc-p"><h2>Suplentes</h2><div class="mc-lista">${sup.map(fila).join('')}</div></div></section></div>`;
}
/* --- tu carrera: el camino por los clubes, con una sola línea de nivel. Sirve para cualquier cantidad de años --- */
const MJ_COPITA=`<svg viewBox="0 0 20 22" aria-hidden="true"><path d="M5 4H2.200c0 4 1.500 6 4.300 6.300M15 4h2.800c0 4-1.500 6-4.300 6.300" fill="none" stroke="#D9A21F" stroke-width="1.700" stroke-linecap="round"/><path d="M4.800 2h10.400v5.500a5.200 5.200 0 0 1-10.400 0z" fill="#F2C230"/><path d="M10 2h5.200v5.500A5.200 5.200 0 0 1 10 12.700z" fill="#D9A21F"/><path d="M9 12h2v4H9z" fill="#D9A21F"/><path d="M5.500 16h9v4h-9z" fill="#F2C230"/></svg>`;
function mjTramos(){const M=S.mj,A=M.his.map(h=>({y:h.y,t:h.t,n:h.nv,g:[...(h.camp?[h.l]:[]),...h.cop]}));if(!M.ret&&!S.se.fin||!A.length)A.push({y:S.year,t:S.mc.club,n:mjJ()[5],g:[],ya:1});const T=[];for(const a of A){const u=T[T.length-1];if(u&&u.t===a.t){u.h=a.y;u.n++;}else T.push({t:a.t,d:a.y,h:a.y,n:1});}return[A,T];}
function vMjCar(){
  const M=S.mj,[A,T]=mjTramos(),N=A.length,an=Math.min(innerWidth-2*Math.max(.03*innerWidth,16),1400),px=an/N,X=i=>(i+.5)/N*100,mi=Math.min(...A.map(a=>a.n)),ma=Math.max(...A.map(a=>a.n)),rg=Math.max(10,ma-mi),Y=n=>100-(n-(mi+ma-rg)/2)/rg*100,co=n=>n.replace(/\s*\d{4}$/,'').replace(/^CONMEBOL |^UEFA /,'');
  const cada=px>=52?1:px>=30?2:Math.ceil(60/px),pun=A.map((a,i)=>`${X(i)} ${Y(a.n)}`),lin=`0 ${Y(A[0].n)} ${pun.join(' ')} 100 ${Y(A[N-1].n)}`,mx=A.findIndex(a=>a.n===ma);
  const ver=i=>i===0||i===N-1||i===mx||px>=52&&T.some(t=>t.d===A[i].y),his=M.his,s=k=>his.reduce((x,h)=>x+h[k],0)+(M.ret||S.se.fin?0:M.an[k]),tt=his.reduce((x,h)=>x+(h.camp?1:0)+h.cop.length,0);
  let pre=-9;const ult=i=>{if(!ver(i))return'';if(i!==N-1&&(N-1-i)*px<46)return'';if(i!==N-1&&i!==mx&&(i-pre)*px<40)return'';if(i===mx&&i-pre>0&&(i-pre)*px<34&&pre>=0)return'';pre=i;return i===N-1?mjNv(A[i].n):`<b>${i||px<70?'':'<small>Nivel</small> '}${A[i].n}</b>`;};
  return`<div class="ca${T.some((t,i)=>t.n*px-(i?28:12)<148)?' ang':''}"><section class="ca-v" style="grid-template-columns:${T.map(t=>`minmax(0,${t.n}fr)`).join(' ')}" aria-label="Tu camino">${T.map((t,i)=>{const w=t.n*px-(i?28:12);return`<div class="ca-t ${i===T.length-1?'fin ':''}${w<74?'c3':w<148?'c2':w<215?'c1':''}" style="--c:${colores(S.teams[t.t]||{n:'x',p:'x'})[0]}" title="${esc(nombre(t.t))}">${w>=215?camiseta(t.t,M.nu,!M.pu,62):''}<div><b class="${nombre(t.t).length>14?'l':''}">${dot(t.t)}<span>${esc(nombre(t.t))}</span></b><small class="num">${t.d===t.h?t.d:`${t.d} a ${t.h}`}</small></div></div>`;}).join('')}
<div class="ca-g"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><polygon points="0 200 ${lin} 100 200" fill="#0B1530" opacity=".3"/><polyline points="${lin}" fill="none" stroke="#F2F4F8" stroke-width="2.500" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg>
${A.map((a,i)=>`<div class="ca-n${i===N-1?' u':''}" style="left:${X(i)}%;top:${Y(a.n)}%">${a.g.length?`${MJ_COPITA}${a.g.length>1?`<em>${a.g.length}</em>`:''}${px>=76?`<span style="width:${Math.min(110,px-6)}px">${esc(co(a.g[0]))}</span>`:''}`:'<i></i>'}${ult(i)}</div>`).join('')}</div>
<div class="ca-e">${A.map((a,i)=>i===N-1||i%cada===0&&(N-1-i)*px>=50?`<span style="left:${X(i)}%">${a.y}</span>`:'').join('')}</div></section>
<section class="ca-b"><div class="ca-q"><i>${mjFig(M.c,S.mc.club,0,{vb:'46 27 176 150',arq:!M.pu})}</i><div><b>${esc(M.n)}</b><small>${M.ret?`Te retiraste a los ${M.ret.e}`:`${mjEdad()} años, ${N} ${mjPl(N,'temporada','temporadas')}`}</small></div></div>
<p class="ca-s">${[[s('pj'),'partido','partidos'],[s('g'),'gol','goles'],[s('a'),'asistencia','asistencias'],[tt,'título','títulos']].map(([n,a,b])=>`<span><b>${n}</b>${mjPl(n,a,b)}</span>`).join('')}</p>
<div class="ca-u">${M.ret?`<div><b>Mejor nivel: ${ma}</b><small>En ${A[mx].y}, con ${esc(nombre(A[mx].t))}</small></div>`:`<div><b>${mjDin(M.ct.s)} por mes</b><small>Contrato hasta fin de ${M.ct.h}</small></div>`}</div></section></div>`;
}
/* --- el fin de la temporada --- */
function vMjTemp(){
  const M=S.mj,F=M.fs,j=mjJ();if(!F){ui.tab='mjCar';return vMjCar();}const A=F.an,w=mjPeso(M.pu),K=mjQs().slice().sort((a,b)=>w[b]-w[a]).slice(0,6),v1=Math.round(mjMedia(F.q1,M.pu)),baja=v1<F.nv0,f=F.e>=34&&!M.ret;
  const gan=[...(F.camp?[`Campeón de liga: ${F.l}`]:[]),...F.cop.map(c=>`Campeón de ${artCopa(c)} ${c}`)].map(x=>x.replace(' de el ',' del ')),ti=gan.length?gan.slice(0,2).map(esc).join('<br>')+(gan.length>2?`<br>y ${gan.length-2} más`:''):F.sube?'Subieron de categoría':F.baja?'Se fueron al descenso':F.pos?`${F.pos}.º en ${esc(F.l.replace(' División',''))}`:'';
  return mjPant(mjTit('Terminó la temporada',`Año ${S.year}, tenés ${F.e}${F.e>=39?'. Es hora de colgar los botines':''}`,`${f&&F.e<39?mjBoton('mjRet',ui.conf==='mjRet'?'Tocá de nuevo para retirarte':'Retirarme','','btn'):''}${mjBoton('mjSigue',F.e>=39?'Retirarme':'Seguir')}`),`<div class="mj-te">${mjFoto(esc(nombre(S.mc.club)),mjNv(j[5]))}
<section class="mc-p mj-ty"><h2>Tu año</h2>${[[A.pj,mjPl(A.pj,'partido','partidos')],[A.g,mjPl(A.g,'gol','goles')],[A.a,mjPl(A.a,'asistencia','asistencias')],[mjNota1(A.no,A.nn),'de nota']].map(([a,b])=>`<div><b class="num">${a}</b><span>${b}</span></div>`).join('')}<p class="${gan.length?'':'no'}">${ti}</p></section>
<section class="mc-p mj-pa"><h2>${baja?'Los años se sienten':v1>F.nv0?'Lo que creciste':'Cómo quedaste'}</h2>${K.map(k=>mjBarra(mjQN(k),Math.round(F.q1[k]),Math.round(F.q0[k]))).join('')}</section></div>`);
}
/* --- la lesión --- */
function vMjLes(){
  const M=S.mj,d=tiFalta(mjK()),cl=tiClasico(),p=ui.mjL||'des',usa=M.leY===S.year,op=(k,a,b,c,no)=>`<button class="ti-op" data-act="mjLe" data-v="${k}" aria-pressed="${p===k}"${no?' disabled':''}><span><b>${a}</b><small>${b}</small></span><em class="num">${c}</em></button>`;if(!M.le||!d){ui.tab='mcSem';return vMjSem();}
  return mjPant(mjTit('Te lesionaste',`${TI_LES(d)}.${cl&&cl<=d+2?` El clásico es ${cl===1?'en la próxima fecha':`en ${cl} fechas`}`:` Te perdés ${mjFechas(d)}`}`,mjBoton('mjCura','Confirmar'),''),`<div class="mj-le">${mjFoto(`Afuera ${mjFechas(d)}`)}
<div class="mj-lo">${op('des','Recuperarte tranquilo','Volvés entero',mjFechas(d))}${op('esp','Tratamiento especial',usa?'El club ya te lo pagó este año':'El club te lo paga una vez por año',mjFechas(mjEsp(d)),usa)}${op('inf','Infiltrarte','Jugás ya, pero te podés volver a romper','Riesgo')}</div></div>`);
}
/* --- el partido: lo que cambia con respecto a Mi club --- */
const mjVas=p=>{const b=p.mj;return`<p class="mj-vas"><b class="${b.ti?'bi':'re'}">${b.ti?'Vas de titular':'Vas al banco'}</b></p>`;};
const mjPie=p=>{const b=p.mj,i=p.on.indexOf(b.k),e=i>=0?pvPiernas(p,b.k):0;return`<p class="mj-pie">${i>=0?`Tus piernas: <b class="${e<45?'re':''}">${mjTxP(e).toLowerCase()}</b>`:p.ro.some(r=>r[0]===b.k)?'Te echaron. Mirás desde el vestuario':p.sa[b.k]!=null?p.les.includes(b.k)?'Saliste lesionado':'Ya saliste':'Estás en el banco'}</p>`;};
const mjPiePinta=p=>{const x=$('.mj-pie');if(x)x.outerHTML=pvCon(()=>mjPie(p));};
const vMjJug=()=>'<div class="mjj" id="mjj"></div>';
function vMjFin(p,t){
  const M=S.mj,b=p.mj,R=b.fin,k=b.k,no=p.no&&p.no[k],mejor=no&&Object.values(p.no).every(n=>n<=no),IC={gol:PV_I.gol,bien:'<path d="M4 12.500l5 5L20 6.500"/>',mal:'<path d="M6 6l12 12M18 6L6 18"/>',afuera:'<path d="M4 20V6h16v14M4 11h16"/>'};
  const sub=!R.mi?'No entraste':p.ro.some(r=>r[0]===k)?'Expulsado':mejor&&no>=7?'La figura del partido':no>=7.6?'Partidazo':no>=6.8?'Buen partido':no>=6?'Cumpliste':no>=5.3?'Pudo ser mejor':'Para olvidar',cop=pvCopa(p);
  const J=b.j.map(([m,a,c,i])=>`<div class="mj-j ${{gol:c==='Gol tuyo'?'go':'bi',bien:'bi',mal:'ma'}[i]||'no'}"><b class="num">${mTx(m)}</b>${ICO(IC[i]||IC.bien,20)}<span>${esc(a)}${c&&c!==a?`<small>${esc(c)}</small>`:''}</span></div>`).join(''),v=R.x&&Math.round(M.q[R.x[0]]);
  return`<div class="ptd mj-fn">${pvCab('','<span></span>','<button class="btn prim" data-act="pvSeg">Seguir</button>')}${pvMarca(p)}<div class="mj-f3">${mjFoto(sub,no?`<strong class="num ${no>=7?'':no>=6?'me':'ma'}">${no.toFixed(1).replace('.',',')}</strong>`:'',{nom:mjAp()})}
<section class="mc-p mj-js n${b.j.length}"><h2>Tus jugadas</h2>${J||`<p class="mj-nada">${!R.mi?'Hoy lo miraste desde el banco.':`Jugaste ${R.mi} ${mjPl(R.mi,'minuto','minutos')} y no te quedó ninguna clara.`}</p>`}${b.j.length<4&&(cop||p.go.length)?`<p class="mj-go">${cop||p.go.map(g=>`${esc(g[0]?((plantel(p.r,S.se.year)[g[1]]||{}).ap||''):mcJ(g[1])?apellidoJ(mcJ(g[1])[0],mcJ(g[1])[3]):'')} ${mTx(g[3])}`).slice(0,6).join(', ')}</p>`:''}</section>
<section class="mc-p mj-ca2"><h2>Lo que te dejó</h2>${mjMed('El técnico',R.t1,mjTxT(R.t1),R.t0)}${mjMed('La hinchada',R.h1,mjTxH(R.h1),R.h0)}${mjMed('Tus piernas',R.e1,mjTxP(R.e1),R.e0)}${R.x?`<p>${mjQN(R.x[0])} <b>${v}</b>${R.x[1]?', subió uno':', a un paso de subir'}</p>`:`<p>${b.no?'':'Para subir, jugá y entrená'}</p>`}</section></div></div>`;
}
