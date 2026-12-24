/* La tanda de penales, vista desde atrás del que patea. window.Jugadas.tanda(el,{mio,riv,pen,sem,quieto,suena,cambia,fin}).
   Quién gana y por cuánto ya viene decidido (pen:[los míos, los de ellos]); acá solo se arma un orden de tiros que dé justo eso, y se dibuja con el mismo motor de las jugadas.
   mio/riv: {kit, pat:[{nom,num,car}], arq:{nom,car}} */
(()=>{
const{lista}=mjGuion,{arma,cl,su}=mjMueve,JC=mjCampo,W=844,H=390,HM=640;
const dado=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
const R1=n=>Math.round(n*10)/10,mz=(a,b,t)=>a+(b-a)*t;
/* el orden: se sortea una tanda de verdad hasta que da el resultado. Cada tiro: [quién (0 yo, 1 ellos), si entró] */
function orden(pen,R){
  const[p,q]=pen;
  for(let v=0;v<6000;v++){const g=[0,0],n=[0,0],L=[],x=R()<.5?0:1;let fin=0;
    for(let i=0;i<24&&!fin;i++){const e=i%2?1-x:x,s=R()<.74;n[e]++;if(s)g[e]++;L.push([e,s?1:0]);if(g[0]>p||g[1]>q)break;
      if(n[0]<=5&&n[1]<=5&&(n[0]<5||n[1]<5))fin=g[0]>g[1]+5-n[1]||g[1]>g[0]+5-n[0];else if(n[0]===n[1])fin=g[0]!==g[1];else if(n[0]===5||n[1]===5)fin=n[0]<=5&&n[1]<=5&&(g[0]>g[1]+5-n[1]||g[1]>g[0]+5-n[0]);}
    if(fin&&g[0]===p&&g[1]===q)return L;}
  const L=[];for(let i=0;i<Math.max(5,p,q);i++){L.push([0,i<p?1:0],[1,i<q?1:0]);}return L; // un resultado imposible: se muestran igual
}
/* --- la cancha desde acá: el arco de frente, la tribuna de atrás y el pasto --- */
const FX=8.500;
const P0=JC.mira([-29.500,-3.300,6.100],[0,-.300,1],1460,452,314),PB=(x,y,z=0)=>{const q=P0(x,y,Math.max(0,z-.070));return[q[0],q[1],q[2]*.680];};let FO=null;
function fondo(P){
  const pol=l=>'M'+l.map(q=>{const[a,b]=P(...q);return R1(a)+' '+R1(b);}).join('L')+'Z',ci=(l,w=.120)=>{const A=[],B=[];l.forEach((p,i)=>{const a=l[Math.max(0,i-1)],b=l[Math.min(l.length-1,i+1)],h=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/h*w/2,ny=(b[0]-a[0])/h*w/2;A.push([p[0]+nx,p[1]+ny]);B.unshift([p[0]-nx,p[1]-ny]);});return pol(A.concat(B));},arc=(cx,r,a,b,n=30)=>Array.from({length:n+1},(_,i)=>{const t=(a+(b-a)*i/n)*Math.PI/180;return[cx+r*Math.cos(t),r*Math.sin(t)];});
  let h=`<rect x="-60" y="-60" width="980" height="800" fill="#101D3D"/>`;const Y=24,q=(o,k,z)=>[FX+o,k,z];
  for(let i=0;i<17;i++){const z=1.900+i*.620,o=i*.950;h+=`<path d="${pol([q(o,-Y,z),q(o,Y,z),q(o+.950,Y,z),q(o+.950,-Y,z)])}" fill="#1B2C58"/><path d="${pol([q(o+.950,-Y,z),q(o+.950,Y,z),q(o+.950,Y,z+.620),q(o+.950,-Y,z+.620)])}" fill="#14234A"/>`;}
  // la hinchada, apagada: lo que se mira es el arco
  const col=['#34498A','#2B3E74','#40558F','#2B3E74','#34498A','#5A3352','#2C5560'];
  for(let i=16;i>=0;i--){const g={};let ca='';for(let k=-Y+.4,n=0;k<Y;k+=.740,n++){const v=(n*7+i*13+n*n*3)%17;if(v<2||n%22===21)continue;const[x,y,e]=P(...q(i*.950+.5,k+(v%3)*.090,1.900+i*.620+.250));if(x<-20||x>865||y<-30)continue;const w=R1(e*.270),t=R1(e*.400),r=R1(e*.150);(g[col[(n*5+i*3+v)%7]]??=[]).push(`M${R1(x-w)} ${R1(y+3)}v${R1(-t)}q0 ${-w} ${w} ${-w}t${w} ${w}v${t}z`);ca+=`M${R1(x-r)} ${R1(y-t-w-r*.4)}a${r} ${r} 0 1 0 ${2*r} 0a${r} ${r} 0 1 0 ${-2*r} 0`;}
    for(const c in g)h+=`<path d="${g[c].join('')}" fill="${c}"/>`;h+=`<path d="${ca}" fill="#5D6D9B"/>`;}
  const mu=(a,b,c)=>`<path d="${pol([q(-.1,-Y-9,a),q(-.1,Y+9,a),q(-.1,Y+9,b),q(-.1,-Y-9,b)])}" fill="${c}"/>`;h+=mu(0,1,'#1C2F60')+mu(1,2,'#294078')+mu(1.880,2,'#4C7FC4');
  h+=`<path d="${pol([[-26,-9],[FX,-44],[FX,44],[-26,9]])}" fill="#164F38"/>`;
  const an=x=>9+(x+26)*.90;for(let i=0;i<5;i++)h+=`<path d="${(([a,b])=>pol([[a,-an(a)],[a,an(a)],[b,an(b)],[b,-an(b)]]))([-5.5*i,Math.max(-26,-5.5*(i+1))])}" fill="${i%2?'#1F6B45':'#1B5F40'}"/>`;
  h+=`<path d="${ci([[0,34],[0,-34]])}${ci([[0,20.160],[-9,20.160]])}${ci([[0,-20.160],[-9,-20.160]])}${ci([[-16.500,17],[-16.500,-17]])}${ci([[0,9.160],[-5.500,9.160],[-5.500,9.100]])}${ci([[-5.500,9.160],[-5.500,-9.160]])}${ci([[-5.500,-9.160],[0,-9.160]])}${ci(arc(-11,9.150,127,233))}${pol(arc(-11,.150,0,360,14))}" fill="#E4F1E8" opacity=".7"/>`;
  return h;
}
/* --- un tiro. Todo sale de acá en segundos y metros: el arco es x=0, de y=-3,66 a y=3,66 --- */
// cada grabación de la patada (pen1..pen4) trae su propia carrera: cuánto falta para el golpe cuando arranca
const CARR=[1.750,1.750,1.750,1.150];
function tiro(e,entra,R,n){
  const l=R()<.5?1:-1,que=entra?'gol':(x=>x<.620?'ataja':x<.840?'afuera':'palo')(R()),to=Math.floor(R()*4),TK=CARR[to],A=[-11,0,0],llega=(a,v)=>TK+Math.hypot(a[0]-A[0],a[1])/v;let pel=[],gk=null,fin,t1;
  const fu=mz(20,25,R()),sal=(a1,v)=>{t1=llega(a1,v);pel.push({t0:TK,t1,pie:0,a:a1,alto:0,pen:to+1,yk:Math.atan2(a1[1],a1[0]+11)*.700-(to===2?.240:0)});},tira=(s,D,Z,t,o)=>({hace:'tira',lado:s,D,Z,t,...o});
  if(que==='gol'){const pi=R()<.080,y=pi?mz(-.6,.6,R()):l*mz(2.050,3.150,R()),z=pi?mz(1.200,1.900,R()):R()<.6?mz(.150,.500,R()):mz(.900,1.950,R());sal([1.700,y,z],fu);pel.push({t0:t1,t1:t1+.260,a:[1.450,y*.960,0]},{t0:t1+.260,t1:t1+1.200,a:[1,y*.880,0],fr:2});
    // al otro palo; al mismo, pero corto o tarde; o clavado en el medio
    const w=R(),s=pi?(R()<.5?1:-1):w<.560?-l:w<.930?l:0;gk=!s?{hace:'nada',t:t1}:s===l&&!pi?tira(s,Math.max(1.500,Math.abs(y)-.450),cl(z+(z>.7?-.350:.350),.150,1.600),t1+.040):tira(s,mz(1.900,2.500,R()),mz(.200,1.100,R()),t1+mz(-.060,.060,R()));fin='gol';}
  else if(que==='ataja'){const me=R()<.120,y=me?mz(-.350,.350,R()):l*mz(1.650,2.750,R()),z=me?mz(.7,1.3,R()):R()<.550?mz(.200,.550,R()):mz(.700,1.500,R()),q=me||R()<.350;sal([-.600,y,z],mz(19,22,R()));if(q)pel.push({t0:t1,t1:t1+2.400,lleva:1});else pel.push({t0:t1,t1:t1+1.200,a:[-4.200,l*mz(6.500,9,R()),0],alto:.500,fr:1.500});gk=me?{t:t1,lado:l,alto:cl(z/2),hace:'ataja parado',saca:1}:tira(l,Math.abs(y),z,t1,{saca:1,queda:q});fin='atajado';}
  else if(que==='afuera'){const alt=R()<.550,y=alt?l*mz(.300,2.600,R()):l*mz(4.350,5.200,R()),z=alt?mz(3.050,3.700,R()):mz(.300,1.500,R()),k=(11+FX-.600)/11;sal([FX-.600,y*k,alt?.200+(z-.200)*k:Math.max(.150,z-.300)],alt?24:23);const s=R()<.6?-l:l;pel.push({t0:t1,t1:t1+1,a:[FX-2.500,y*k*1.050,0],alto:.300,fr:1.500});gk=tira(s,mz(1.900,2.500,R()),mz(.200,1.100,R()),TK+.500);fin='afuera';}
  else{const tr=R()<.450,y=tr?l*mz(.500,2.700,R()):l*3.660,z=tr?2.440:mz(.300,1.900,R());sal([-.120,y,z],24);pel.push({t0:t1,t1:t1+1.100,a:tr?[-6,y*1.200,0]:[-5.500,l*mz(5.500,8,R()),0],alto:tr?1.300:.600,fr:1.300});gk=tira(R()<.6?l:-l,mz(1.900,2.500,R()),mz(.300,1.200,R()),t1+.020);fin='afuera';}
  const d=t1+1.700,m=R()<.5?1:-1;
  const g={id:'pen'+n,puesto:e?'golero':'delantero',tipo:'Penal',dura:d,t0:.1,fin,act:[{eq:e?'r':'n',r:[[0,-13,1.500],[d,-13,1.500]]},{eq:e?'n':'r',arq:1,r:[[0,-.300,-m*.120],[TK-1.150,-.300,m*.200],[TK-.550,-.450,0],[d,-.500,0]]}],
    pel:[{t0:0,t1:TK,a:A},...pel],golero:{i:1,alto:0,...gk,saca:!!gk.saca,lado:gk.lado<0?'izq':'der'}};
  return{g,que,t1,dura:d,tk:TK};
}
let V=null;const saca=()=>{if(!V)return;V.vivo=0;removeEventListener('resize',V.re);V=null;};
/* cambia({i,L,g,quien,arq,que}) avisa cada cosa que pasa, para que la pantalla ponga los puntitos y el cartel */
function tanda(el,o){
  saca();mj2d.liviano=false;FO??=fondo(P0);const R=dado(o.sem||7),L=orden(o.pen,R),K=Jugadas._K({mio:o.mio.kit,riv:o.riv.kit}),cv=el.querySelector('canvas'),li=mjLienzo(cv,{P:P0,cancha:FO,red:JC.red,palos:JC.palos,W,H,HM,PB});
  const cu=[0,0],T=L.map(([e,s],i)=>{const q=(e?o.riv:o.mio).pat,k=q[cu[e]++%q.length];return{e,s,quien:k,arq:(e?o.mio:o.riv).arq,n:i,...tiro(e,s,R,(o.sem||7)%997+'-'+i)};});
  const J={},haz=i=>{if(!T[i])return null;if(J[i])return J[i];const x=T[i],l=lista(x.g,K);[x.quien,x.arq].forEach((q,k)=>{if(q.num)l.actores[k].base.num=q.num;if(q.car!=null)l.actores[k].base.car=q.car%16;});const j=arma(l);mj2d.acomoda(j,P0);return J[i]=j;};
  // el teléfono más alto o más largo que 844x390: se llena sin deformar, con el arco siempre entero
  const mide=()=>{const b=cv.getBoundingClientRect();if(!b.width)return;const k=b.width/W;li.mide(k);};
  const X=V={vivo:1,i:0,t:0,L,T};mide();
  const C=()=>{const x=T[X.i],w=su((X.t-x.tk+.100)/.750),z=1+.140*w;return[mz(430,452,w),mz(311,292,w),z];};
  const pinta=()=>{const j=haz(X.i);if(j)li.pinta(j,X.t,C());};
  const di=(k)=>{const x=T[X.i],g=[0,0];T.slice(0,X.i+(k==='tiro'?0:1)).forEach(q=>g[q.e]+=q.s);o.cambia&&o.cambia({k,i:X.i,L,g,e:x.e,s:x.s,quien:x.quien,arq:x.arq,que:x.que,ult:X.i===T.length-1});};
  const pone=i=>{delete J[i-1];X.i=i;X.t=0;X.d=0;X.p=0;di('tiro');setTimeout(()=>V===X&&haz(i+1),350);};
  const sigue=()=>{if(X.i>=T.length-1){if(!X.f){X.f=1;o.fin&&o.fin();}return;}pone(X.i+1);};
  X.toca=()=>{if(X.f)return;if(!X.d){X.t=Math.max(X.t,T[X.i].t1);return;}sigue();};
  X.re=()=>{mide();pinta();};addEventListener('resize',X.re);
  let an=0,pr=16,cua=0;const paso=n=>{if(!X.vivo||!cv.isConnected){if(V===X)saca();return;}const d=an?Math.min(n-an,50):0;an=n;pr+=(d-pr)*.1;if(++cua>25&&pr>24){li.baja();pr=16;cua=0;}
    const x=T[X.i];X.t+=d/1000;if(!X.p&&X.t>=x.tk){X.p=1;o.suena&&o.suena('patea');}if(!X.d&&X.t>=x.t1){X.d=1;di('fue');o.suena&&o.suena(x.s?'gol':x.que,x.e);}
    if(X.t<=x.dura)pinta();if(X.t>x.dura-.250&&!X.f)sigue();requestAnimationFrame(paso);};
  X.ve=(i,t)=>{X.vivo=0;X.i=i;X.t=t;pinta();};X.haz=haz;
  pone(0);pinta();if(!o.quieto)requestAnimationFrame(paso);return X;
}
Object.assign(window.Jugadas,{tanda,tandaSaca:saca,_orden:orden,_dado:dado});
})();
