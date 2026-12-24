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
/* los números de un tiro. que: gol, ataja, afuera, palo; lado: 1 izquierda, -1 derecha, 0 medio (como se ve); alto; gk: para qué lado se tira el golero; q: si se la queda */
function planea(R,{que,lado:l,alto,gk,q}){
  const p={que,lado:l,gk,to:Math.floor(R()*4),m:R()<.5?1:-1,v:mz(20,25,R()),q:q??R()<.350,c:R(),e:R(),h:R()};let y,z;
  if(que==='gol'){y=l?l*mz(2.050,3.150,R()):mz(-.6,.6,R());z=alto?mz(1.250,1.950,R()):mz(.150,.550,R());}
  else if(que==='ataja'){y=l?l*mz(1.650,2.750,R()):mz(-.350,.350,R());z=alto?mz(.900,1.500,R()):l?mz(.200,.550,R()):mz(.5,1,R());p.v=mz(19,22,R());p.gk=l;}
  else if(que==='afuera'){p.alt=!l||alto;y=p.alt?l?l*mz(1,2.800,R()):mz(-1,1,R()):l*mz(4.350,5.200,R());z=p.alt?mz(3.050,3.700,R()):mz(.300,1.500,R());p.v=p.alt?24:23;}
  else{p.tr=!l||alto&&R()<.6;y=p.tr?l?l*mz(.8,2.700,R()):mz(-.8,.8,R()):l*3.660;z=p.tr?2.440:mz(.300,1.900,R());p.v=24;}
  p.y=y;p.z=z;p.D=mz(1.900,2.500,R());p.Z=mz(.200,1.100,R());return p;
}
// uno cualquiera, para la tanda que solo se mira
function alAzar(entra,R){
  const w=R(),que=entra?'gol':w<.620?'ataja':w<.840?'afuera':'palo',l=R()<(que==='gol'?.080:que==='ataja'?.120:0)?0:R()<.5?1:-1,x=R();
  return planea(R,{que,lado:l,alto:R()<(que==='gol'?.4:.45),gk:que==='gol'?!l?(x<.5?1:-1):x<.560?-l:x<.930?l:0:x<.6?-l||1:l||-1});
}
function tiro(e,p,n,esp=0){
  const TK=CARR[p.to]+esp,A=[-11,0,0],{que,y,z,m}=p,l=Math.sign(y)||1,D=Math.min(2.500,p.D),pel=[];let gk,fin,t1;
  const sal=a1=>{t1=TK+Math.hypot(a1[0]+11,a1[1])/p.v;pel.push({t0:TK,t1,pie:0,a:a1,alto:0,pen:p.to+1,yk:p.yk??Math.atan2(a1[1],a1[0]+11)*.700-(p.to===2?.240:0)});},tira=(s,D,Z,t,o)=>s?({hace:'tira',lado:s,D,Z,t,...o}):{hace:'nada',t};
  if(que==='gol'){sal([1.700,y,z]);pel.push({t0:t1,t1:t1+.260,a:[1.450,y*.960,0]},{t0:t1+.260,t1:t1+1.200,a:[1,y*.880,0],fr:2});
    gk=p.lado&&p.gk===p.lado?tira(p.gk,Math.max(1.500,Math.abs(y)-.450),cl(z+(z>.7?-.350:.350),.150,1.600),t1+.040):tira(p.gk,D,p.Z,t1+mz(-.060,.060,p.h));fin='gol';}
  else if(que==='ataja'){const me=!p.lado,q=me||p.q;sal([-.600,y,z]);if(q)pel.push({t0:t1,t1:t1+2.400,lleva:1});else pel.push({t0:t1,t1:t1+1.200,a:[-4.200,l*mz(6.500,9,p.e),0],alto:.500,fr:1.500});gk=me?{t:t1,lado:l,alto:cl(z/2),hace:'ataja parado',saca:1}:tira(p.lado,Math.abs(y),z,t1,{saca:1,queda:q});fin='atajado';}
  else if(que==='afuera'){const k=(11+FX-.600)/11;sal([FX-.600,y*k,p.alt?.200+(z-.200)*k:Math.max(.150,z-.300)]);pel.push({t0:t1,t1:t1+1,a:[FX-2.500,y*k*1.050,0],alto:.300,fr:1.500});gk=tira(p.gk,D,p.Z,TK+.500);fin='afuera';}
  else{sal([-.120,y,z]);pel.push({t0:t1,t1:t1+1.100,a:p.tr?[-6,y*1.200,0]:[-5.500,l*mz(5.500,8,p.e),0],alto:p.tr?1.300:.600,fr:1.300});gk=tira(p.gk,D,p.Z,t1+.020);fin='afuera';}
  const d=t1+1.700;
  const g={id:'pen'+n,puesto:e?'golero':'delantero',tipo:'Penal',dura:d,t0:.1,fin,act:[{eq:e?'r':'n',r:[[0,-13,1.500],[d,-13,1.500]]},{eq:e?'n':'r',arq:1,r:esp?[[0,-.300,-m*.320],[esp,-.300,m*.320],[TK-.950,-.300,0],[TK-.550,-.450,0],[d,-.500,0]]:[[0,-.300,-m*.120],[TK-1.150,-.300,m*.200],[TK-.550,-.450,0],[d,-.500,0]]}],
    pel:[{t0:0,t1:TK,a:A},...pel],golero:{i:1,alto:0,lado:1,...gk,saca:!!gk.saca,lado:(gk.lado||1)<0?'izq':'der'}};
  return{g,que,t1,dura:d,tk:TK,plan:p,s:que==='gol'?1:0};
}
let V=null;const saca=()=>{if(!V)return;V.vivo=0;removeEventListener('resize',V.re);V=null;};
/* cambia({k,i,L,g,...}) avisa cada cosa que pasa, para que la pantalla ponga los puntitos y el cartel.
   Con o.vivo la tanda se decide a medida que se juega: sig(L) da el próximo {e, yo} o null si terminó; plan(i,e) los datos de un tiro de otro;
   cuando te toca, o.pide(tipo) muestra las zonas y X.elige(zona) sigue; arq(i) da el tiro que viene y cuándo aparece la pista; hecho(L) guarda. */
const ESP=1.150;
function tanda(el,o){
  saca();mj2d.liviano=false;FO??=fondo(P0);const R=dado((o.sem||7)+(o.vivo?o.vivo.L.length*131:0)),vi=o.vivo,L=vi?vi.L:orden(o.pen,R),K=Jugadas._K({mio:o.mio.kit,riv:o.riv.kit}),cv=el.querySelector('canvas'),li=mjLienzo(cv,{P:P0,cancha:FO,red:JC.red,palos:JC.palos,W,H,HM,PB});
  const cu=[0,0],T=[],nom=(e)=>{const q=(e?o.riv:o.mio).pat;return q[cu[e]++%q.length];},ident=i=>(o.sem||7)%997+'-'+i;
  const pon=(i,e,s,p,yo)=>T[i]={e,s,quien:nom(e),arq:(e?o.mio:o.riv).arq,n:i,...tiro(e,p,ident(i),yo?ESP:0),yo};
  if(!vi)L.forEach(([e,s],i)=>pon(i,e,s,alAzar(s,R)));else L.forEach(([e,s],i)=>{nom(e);T[i]={e,s,ya:1};});
  const J={},haz=i=>{if(!T[i]||T[i].ya)return null;if(J[i])return J[i];const x=T[i],l=lista(x.g,K);[x.quien,x.arq].forEach((q,k)=>{if(q.num)l.actores[k].base.num=q.num;if(q.car!=null)l.actores[k].base.car=q.car%16;});const j=arma(l);mj2d.acomoda(j,P0);return J[i]=j;};
  // el teléfono más alto o más largo que 844x390: se llena sin deformar, con el arco siempre entero
  const mide=()=>{const b=cv.getBoundingClientRect();if(!b.width)return;li.mide(b.width/W);};
  const X=V={vivo:1,i:0,t:0,L,T};mide();
  const C=()=>{const x=T[X.i],w=su((X.t-x.tk+.100)/.750),z=1+.140*w;return[mz(430,452,w),mz(311,292,w),z];};
  const pinta=()=>{const j=haz(X.i);if(j)li.pinta(j,X.t,C());};
  // dónde quedó el arco en la pantalla, para poner las zonas encima
  X.arco=()=>{const b=cv.getBoundingClientRect(),k=b.width/W,h=b.height/k,x=0,y=cl(311-h/2,0,HM-h),p=[P0(0,3.660,2.440),P0(0,-3.660,2.440),P0(0,3.660,0),P0(0,-3.660,0)],l=(p[0][0]+p[2][0])/2,r=(p[1][0]+p[3][0])/2,a=(p[0][1]+p[1][1])/2,c=(p[2][1]+p[3][1])/2;return{x:(l-x)*k,y:(a-y)*k,w:(r-l)*k,h:(c-a)*k};};
  const di=k=>{const x=T[X.i],g=[0,0];T.slice(0,X.i+(k==='tiro'?0:1)).forEach(q=>g[q.e]+=q.s);o.cambia&&o.cambia({k,i:X.i,L:T.map(q=>[q.e,q.s]),g,e:x.e,s:x.s,quien:x.quien,arq:x.arq,que:x.que,yo:x.yo});};
  const prox=i=>{ // el próximo tiro en la tanda que se juega
    const q=vi.sig(T.slice(0,i).map(x=>[x.e,x.s]));if(!q)return false;
    if(!q.yo){const p=planea(R,vi.plan(i,q.e));T[i]=null;pon(i,q.e,p.que==='gol'?1:0,p,q.esp);if(q.esp)T[i].yo=null;}
    else if(q.yo==='pat'){const to=R()<.5?0:2;pon(i,q.e,0,{...planea(R,{que:'gol',lado:1,alto:0,gk:0}),to,yk:to?-.300:-.040},'pat');}
    else{const a=vi.arq(i),p=planea(R,{que:a.que||'gol',lado:a.lado,alto:a.alto,gk:0});if(p.que==='gol'&&a.lado)p.y=a.lado*mz(2,2.650,p.c);pon(i,q.e,p.que==='gol'?1:0,p,'arq');T[i].pista=a.pista;}
    return true;};
  const pone=i=>{if(vi&&!T[i]&&!prox(i))return false;delete J[i-1];X.i=i;X.t=0;X.d=0;X.p=0;X.f=0;X.w=0;X.fa=T[i].yo||'';X.ps=0;di('tiro');if(X.fa)o.pide(X.fa);if(!vi)setTimeout(()=>V===X&&haz(i+1),350);if(o.quieto)quieto();return true;};
  const cierra=()=>{if(X.f)return;X.f=1;o.fin&&o.fin(T.map(q=>[q.e,q.s]));};
  const sigue=()=>{if(vi?!pone(X.i+1):X.i>=T.length-1||!pone(X.i+1))cierra();};
  /* elegiste: se rearma el tiro con lo que pasó. zona: {lado, alto}; vi.elige devuelve {que, gk} */
  X.elige=z=>{const x=T[X.i];if(!X.fa||X.d)return;const q=vi.elige(X.fa,X.i,z,x.plan),p0=x.plan,p=x.yo==='pat'?{...planea(R,{que:q.que,lado:z.lado,alto:z.alto,gk:q.gk}),to:p0.to,m:p0.m,yk:p0.yk}:{...p0,que:q.que,gk:q.gk,q:q.q};
    if(x.yo==='arq'&&q.que==='ataja'){p.gk=p0.lado;p.v=Math.min(p0.v,22);if(p0.lado&&p0.z>1.5)p.z=1.5;}
    const v=J[X.i];Object.assign(x,tiro(x.e,p,ident(X.i),ESP));delete J[X.i];const j=haz(X.i);if(x.yo==='arq'&&v)j.de={J:v,t:X.t};X.fa='';X.el=1;if(o.quieto)quieto();};
  const fue=()=>{const x=T[X.i];X.d=1;vi&&vi.hecho&&vi.hecho(T.slice(0,X.i+1).map(q=>[q.e,q.s]),x);di('fue');o.suena&&o.suena(x.s?'gol':x.que,x.e);};
  // sin animaciones: se ve quieto cómo terminó cada tiro
  const quieto=()=>{const x=T[X.i];if(X.fa){X.t=.300;pinta();if(X.fa==='arq'&&x.pista!=null)o.pista&&o.pista();return;}X.t=Math.min(x.dura-.05,x.t1+.350);pinta();fue();if(o.quieto!==1)return;setTimeout(()=>V===X&&!X.f&&sigue(),1100);};
  X.toca=()=>{if(X.f||X.fa||o.quieto)return;if(!X.d){const x=T[X.i];X.t=Math.max(X.t,x.yo?Math.min(x.tk-.150,x.t1):x.t1);return;}sigue();};
  X.re=()=>{mide();pinta();o.mueve&&o.mueve();};addEventListener('resize',X.re);
  let an=0,pr=16,cua=0;const paso=n=>{if(!X.vivo||!cv.isConnected){if(V===X)saca();return;}const d=an?Math.min(n-an,50):0;an=n;pr+=(d-pr)*.1;if(++cua>25&&pr>24){li.baja();pr=16;cua=0;}
    const x=T[X.i];if(!X.f){
      if(X.fa==='pat'){X.w+=d/1000;X.t=ESP/2*(1-Math.cos(X.w*1.500));} // esperando que elijas: el golero se mueve sobre la línea
      else{const lento=X.fa==='arq'?X.t<ESP-.450?1:.400:x.yo==='pat'&&X.t<ESP-.100?2:1;X.t+=d/1000*lento;
        if(X.fa==='arq'){if(!X.ps&&x.pista!=null&&X.t>=ESP+(x.tk-ESP)*x.pista){X.ps=1;o.pista&&o.pista();}if(X.t>=x.tk-.030)X.elige({lado:0,tarde:1});}}
      if(!X.p&&X.t>=T[X.i].tk&&!X.fa){X.p=1;o.suena&&o.suena('patea');}if(!X.d&&!X.fa&&X.t>=T[X.i].t1)fue();}
    if(X.t<=T[X.i].dura)pinta();if(X.t>T[X.i].dura-.250&&!X.f)sigue();requestAnimationFrame(paso);};
  X.ve=(i,t)=>{X.vivo=0;X.i=i;X.t=t;pinta();};X.haz=haz;
  if(!pone(vi?L.length:0)){cierra();return X;}pinta();if(!o.quieto)requestAnimationFrame(paso);return X;
}
Object.assign(window.Jugadas,{tanda,tandaSaca:saca,_orden:orden,_dado:dado});
})();
