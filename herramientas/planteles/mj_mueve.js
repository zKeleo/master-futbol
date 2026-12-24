/* Mi jugador: el movimiento. Los futbolistas 3D (mj3d) se mueven con grabaciones de personas reales (mj_captura.js), pasadas a su cuerpo.
   Una jugada es: actores con un recorrido [[t,x,y],...] y gestos (pega, vuela, salta, festeja, lamenta), y la pelota por tramos (la lleva alguien, o va por el piso o por el aire).
   El paso sale de los metros que avanza cada uno, así los pies no patinan. */
(()=>{
const{PO,aV,S,uni}=mj3d,rad=Math.PI/180,TAU=2*Math.PI,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),su=v=>{v=cl(v);return v*v*(3-2*v);},mz=(a,b,t)=>a+(b-a)*t,dan=a=>((a+3*Math.PI)%TAU+TAU)%TAU-Math.PI,fr=x=>x-Math.floor(x);
/* --- las grabaciones --- */
const bin=t=>{const b=atob(t),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u.buffer;};
const CAP={};for(const[k,c]of Object.entries(window.mjCap)){const v=new Int8Array(bin(c.v)),r=new Int16Array(bin(c.r));CAP[k]={...c,F:Array.from({length:c.n},(_,i)=>({v:Array.from({length:13},(_,h)=>[0,1,2].map(q=>v[i*39+h*3+q]/127)),r:[0,1,2].map(q=>r[i*3+q]/10)}))};}
const mzV=(A,B,t)=>t<=0?A:t>=1?B:{v:A.v.map((a,i)=>uni(a.map((x,q)=>mz(x,B.v[i][q],t)))),r:A.r.map((x,q)=>mz(x,B.r[q],t)),cab:mz(A.cab||0,B.cab||0,t),ro:mz(A.ro||0,B.ro||0,t),son:(t<.5?A:B).son,mal:(t<.5?A:B).mal,sue:(t<.5?A:B).sue};
const OT=[0,1,2,6,7,8,3,4,5,11,12,9,10],esp=p=>({...p,v:OT.map((q,i)=>{const[a,b,c]=p.v[q];return i<2?[-a,b,-c]:[a,-b,c];}),r:[p.r[0],-p.r[1],p.r[2]]});
const cua=(k,x,vuelta)=>{const F=CAP[k].F,n=F.length;if(vuelta)x=fr(x)*n;else x=cl(x,0,n-1);const i=Math.floor(x);return mzV(F[i%n],F[vuelta?(i+1)%n:Math.min(n-1,i+1)],x-i);};
/* --- correr: camina, trota, corre y pica, según la velocidad --- */
const PASO=[['camina',1.900],['trota',3.600],['corre',4.800],['pica',6.600]].map(([k,v])=>({k,v,D:CAP[k].D*S})),DL=CAP.lado.D*S;
const entre=v=>{let i=0;while(i<PASO.length-2&&v>PASO[i+1].v)i++;return[PASO[i],PASO[i+1],su((v-PASO[i].v)/(PASO[i+1].v-PASO[i].v))];},largo=v=>{const[a,b,t]=entre(v);return mz(a.D,b.D,t)*(v<1.900?mz(.6,1,cl(v/1.900)):1);};
const paso=(v,f)=>{const[a,b,t]=entre(v);return mzV(cua(a.k,f,1),cua(b.k,f,1),t);};
const quieto=t=>cua('quieto',(t%8<4?t%4:4-t%4)*6);
/* cuánto baja la suela más baja desde la cadera: para apoyar en el piso las poses armadas a mano */
const baja=v=>{let m=0;for(const[a,p,f]of[[3,4,5],[6,7,8]]){const t=-1.500+v[a][2]*23+v[p][2]*22,z=v[f][2],d=-Math.sqrt(Math.max(0,1-z*z));m=Math.min(m,t+d*3.500,t+z*8.600+d*2.500-1.700);}return m;};
const piso=p=>({...p,r:[p.r[0],p.r[1],-baja(p.v)]});
/* --- la volada del golero: de esto no hay grabación, son cinco poses sacadas de fotos. Hacia la izquierda del golero; la otra es en espejo --- */
const VU=(()=>{const P=(a,l)=>{const A=a*rad,U=[0,Math.sin(A),Math.cos(A)],L=[0,Math.cos(A),-Math.sin(A)];return{v:[L,L,U,...l].map(uni),r:[0,0,0]};};
  return[[-.260,aV('ataja')],
    [-.100,piso({...P(24,[[.35,-.62,-.70],[-.35,-.18,-.92],[.9,-.3,0],[.72,.42,-.55],[-.42,.1,-.90],[.9,.4,0],[.55,.1,-.82],[.85,.35,.1],[.45,.75,-.45],[.7,.65,.25]]),cab:4})],
    [.060,piso({...P(48,[[.05,-.72,-.69],[-.05,-.70,-.71],[.7,-.3,-.6],[.85,.25,-.42],[-.25,.05,-.96],[.85,.35,-.2],[.5,.6,.1],[.4,.85,.35],[.35,.85,.35],[.25,.9,.45]]),cab:0})],
    [.260,{...P(82,[[-.05,-.93,-.28],[-.22,-.95,-.18],[.3,-.9,-.1],[.62,-.74,-.2],[-.35,-.92,-.1],[.45,-.85,-.1],[.28,.88,.38],[.1,.95,.22],[.22,.96,.12],[.05,.99,.1]]),r:[0,0,34]}],
    [.480,{...P(93,[[.12,-.98,-.02],[-.3,-.95,0],[.4,-.88,0],[.45,-.89,-.02],[-.45,-.89,0],[.4,-.9,0],[.35,.9,.22],[.2,.97,.02],[.3,.95,.05],[.1,.99,0]]),r:[0,0,9.500]}],
    [.900,{...P(90,[[.30,-.94,.02],[-.45,-.88,0],[.4,-.9,0],[.5,-.86,-.02],[-.55,-.83,0],[.4,-.9,0],[.55,.78,.15],[.3,.94,-.05],[.45,.88,0],[.2,.97,0]]),r:[0,0,8.500]}]];})();
const vuela=(d,s)=>{let i=0;while(i<VU.length-2&&d>VU[i+1][0])i++;const[a,A]=VU[i],[b,B]=VU[i+1];const p=mzV(A,B,i===2?Math.sin(cl((d-a)/(b-a))*Math.PI/2):su((d-a)/(b-a)));return s>0?p:esp(p);};
const vlat=d=>d<-.08?0:d<.050?4.200*su((d+.080)/.130):d<.440?4.200:4.200*Math.exp(-(d-.440)*7); // metros por segundo hacia el costado
/* --- la barrida (d=0: cuando llega a la pelota) y la caída (d=0: cuando lo tocan), y cómo se levantan. Todo grabado --- */
const sin0=p=>({...p,r:[0,0,p.r[2]],sue:1});
const barre=d=>d<.900?sin0(cua('barrida',cl((d+.420)*30*1.050,0,18))):mzV(sin0(cua('barrida',18)),sin0(cua('sienta',(d-.900)*20*1.750)),su((d-.900)/.300));
const caePo=d=>d<1.350?sin0(cua('cae',d*30)):mzV(sin0(cua('cae',23)),sin0(cua('arriba',(d-1.350)*20*1.500)),su((d-1.350)/.350));
const BAR=2.200,CAE=2.900;
/* --- los brazos de una pose sobre las piernas de otra --- */
const brazos=(p,q,w)=>{if(w<=0)return p;const Q=aV(q),v=p.v.map((a,i)=>i<9?a:uni(a.map((x,k)=>mz(x,Q.v[i][k],w))));return{...p,v,son:w>.5?Q.son:p.son,mal:w>.5?Q.mal:p.mal,cab:mz(p.cab||0,Q.cab||0,w)};};
const punta=(p,l)=>{const v=p.v,i=l<0?3:6,L=v[0];return[0,1,2].map(q=>p.r[q]+L[q]*l*4.700+v[i][q]*23+v[i+1][q]*22+v[i+2][q]*7+(q===2?-1.500:0));};

const HZ=60,DP=.2;
/* de una patada: en qué cuadro va, su peso, y su pose. z: {k:'pega',t,a:[x,y],toma:1..3,zur:1} */
const pat=z=>{const k=z.pen?'pen'+z.pen:z.cab?'cabezazo':'pega'+(z.toma||1),c=CAP[k],vel=z.vel||(z.cab?1.050:1.150);return{c,vel,t0:z.t-c.imp/vel,t1:z.t+(c.T-c.imp)/vel,k};};
const pPat=(z,t)=>{const q=pat(z),p=cua(q.k,(t-q.t0)*q.vel*q.c.fps);return z.zur?esp(p):p;},wPat=(z,t)=>{const q=pat(z);return(z.pen?1:su((t-q.t0)/DP))*(1-su((t-q.t1+.400)/.400));};
const lejos=(A,B)=>{let s=0;for(let i=2;i<13;i++)for(let q=0;q<3;q++)s+=(A.v[i][q]-B.v[i][q])**2*(i<9?2:1);return s;};
const fase=(v,p)=>{let m=1e9,f=0;for(let i=0;i<48;i++){const d=lejos(paso(v,i/48),p);if(d<m){m=d;f=i/48;}}return f;};
/* prepara una jugada: recorre el tiempo una vez y guarda dónde está cada uno, hacia dónde mira y en qué parte del paso va */
// inclinar el cuerpo entero desde los pies: ro hacia el costado izquierdo, ca hacia adelante (radianes)
const inclina=(p,ro,ca)=>{if(Math.abs(ro)+Math.abs(ca)<.004)return p;const a=Math.cos(ro),b=Math.sin(ro),c=Math.cos(ca),d=Math.sin(ca),g=([f,l,u])=>{const l2=l*a+u*b,u2=u*a-l*b;return[f*c+u2*d,l2,u2*c-f*d];};return{...p,v:p.v.map(g),r:g(p.r)};};
const mano=(p,l)=>{const v=p.v,i=l<0?9:11,U=v[2],H=uni(v[1]),k=H[0]*U[0]+H[1]*U[1]+H[2]*U[2],L=uni(H.map((x,q)=>x-U[q]*k));return[0,1,2].map(q=>p.r[q]+U[q]*26+L[q]*l*10.300+v[i][q]*15.500+v[i+1][q]*(14.500+4));};
const frente=p=>[0,1,2].map(q=>p.r[q]+p.v[2][q]*46+(q===0?7:0));
/* el pie o las manos van a buscar la pelota: a.toca=[{t,que:'pie'|'manos',p:[x,y,z],an,de}] */
function alcanza(p,q,a,t){for(const z of a.toca||[]){const d=t-z.t,w=d<0?su(1+d/(z.an||.180)):z.queda?1:su(1-d/(z.de||.200));if(w<=0)continue;const c=Math.cos(q.ya),s=Math.sin(q.ya),X=(z.p[0]-q.x)/S,Y=(z.p[1]-q.y)/S,m=[X*c+Y*s,Y*c-X*s,(z.p[2]+.200)/S];const v=p.v.slice();
    if(z.que==='pie'){const e=l=>{const u=punta(p,l);return Math.hypot(u[0]-m[0],u[1]-m[1]);},l=z.l??=e(-1)<=e(1)?-1:1,i=l<0?3:6,h=[0,1,2].map(k=>p.r[k]+v[0][k]*l*4.700-(k===2?1.500:0)),an=h.map((x,k)=>x+v[i][k]*23+v[i+1][k]*22),dh=Math.hypot(m[0]-h[0],m[1]-h[1])||1,ob=[m[0]-(m[0]-h[0])/dh*12,m[1]-(m[1]-h[1])/dh*12,Math.max(6,m[2]-2)],g=an.map((x,k)=>x+(ob[k]-x)*w);const o=dob([0,0,0],g.map((x,k)=>x-h[k]),23,22,[1,l*.150,.2]);v[i]=o[0];v[i+1]=o[1];}
    else for(const l of[-1,1]){const i=l<0?9:11,U=v[2],k0=v[1][0]*U[0]+v[1][1]*U[1]+v[1][2]*U[2],L=uni(v[1].map((x,k)=>x-U[k]*k0)),h=[0,1,2].map(k=>p.r[k]+U[k]*26+L[k]*l*10.300),an=h.map((x,k)=>x+v[i][k]*15.500+v[i+1][k]*14.500),ob=[m[0]-3,m[1]+l*4.500*Math.abs(L[1]),m[2]+l*4.500*L[2]],g=an.map((x,k)=>x+(ob[k]-x)*w);const o=dob([0,0,0],g.map((x,k)=>x-h[k]),15.500,14.500,[-.4,l*.6,-.5]);v[i]=o[0];v[i+1]=o[1];}
    p={...p,v};}return p;}
/* hacia dónde va mirando alguien. f(n) da [ángulo que querría, cuánta certeza]: con poca certeza (pasitos, acomodarse) casi no manda, así nadie gira detrás de
   cada paso que da. Siempre se da vuelta por el lado corto, y como se sabe toda la jugada, el giro se reparte antes y después en vez de llegar tarde */
function rumbo(N,f,y0,s=8){
  const D=new Float64Array(N),C=new Float64Array(N),o=new Array(N);let y=y0;for(let n=0;n<N;n++){const[a,c]=f(n,y);D[n]=y+dan(a-y);C[n]=c;y+=(D[n]-y)*Math.min(.300,.140*c);o[n]=y;}
  const r=s*3,K=[];for(let i=-r;i<=r;i++)K.push(Math.exp(-i*i/(2*s*s)));
  let Y=o.map((b,n)=>{let a=0,w=0;for(let i=-r;i<=r;i++){const m=n+i;if(m<0||m>=N)continue;const k=K[i+r];a+=k*(C[m]*D[m]+.040*o[m]);w+=k*(C[m]+.040);}return a/w;});
  // nadie gira más rápido que una persona (unos 500 grados por segundo): si hace falta, empieza a girar antes
  for(let vu=0;vu<12;vu++){const m=new Float32Array(N);let algo=0;for(let n=1;n<N;n++)if(Math.abs(Y[n]-Y[n-1])>.150){algo=1;for(let i=-12;i<=11;i++)if(n+i>=0&&n+i<N)m[n+i]=Math.max(m[n+i],1-Math.abs(i+.500)/12.500);}
    if(!algo)break;Y=Y.map((y,n)=>{if(!m[n])return y;let a=0,w=0;for(let i=-9;i<=9;i++){const k=Math.exp(-i*i/32);a+=k*Y[cl(n+i,0,N-1)];w+=k;}return y+(a/w-y)*m[n];});}
  return Y;
}
function arma(j){
  const N=Math.ceil(j.dura*HZ)+1;
  const pos=(r,t)=>{if(t<=r[0][0])return r[0].slice(1,3);for(let i=0;i<r.length-1;i++)if(t<=r[i+1][0]){const a=r[Math.max(0,i-1)],b=r[i],c=r[i+1],d=r[Math.min(r.length-1,i+2)],h=c[0]-b[0],u=(t-b[0])/h,u2=u*u,u3=u2*u;return[1,2].map(k=>{const va=i===0?(c[k]-b[k])/h:(c[k]-a[k])/(c[0]-a[0]),vb=i+2>=r.length?0:(d[k]-b[k])/(d[0]-b[0]);return(2*u3-3*u2+1)*b[k]+(u3-2*u2+u)*h*va+(-2*u3+3*u2)*c[k]+(u3-u2)*h*vb;});}return r[r.length-1].slice(1,3);};
  const A=j.actores.map(a=>{
    const T=[],G=a.gestos||[],PG=G.filter(z=>z.k==='pega'),VG=G.find(z=>z.k==='vuela'),TG=G.find(z=>z.k==='tira');let[x,y]=pos(a.r,0),e=[0,0];
    for(let n=0;n<N;n++){const t=n/HZ,p0=pos(a.r,t),p1=pos(a.r,t+1/HZ);let vx=(p1[0]-p0[0])*HZ,vy=(p1[1]-p0[1])*HZ;
      T.push({x,y});
      for(const z of PG){const q=pat(z),w=wPat(z,t);if(z.yk==null&&t>=q.t0-.250)z.yk=Math.atan2(z.a[1]-y,z.a[0]-x);if(w>0){const i=(t-q.t0)*q.vel*q.c.fps,g=k=>{const r=cua(q.k,k).r;return[r[0],r[1]*(z.zur?-1:1)];},b0=g(i),b1=g(i+.500),k=S*q.vel*q.c.fps*2,f=(b1[0]-b0[0])*k,l=(b1[1]-b0[1])*k,c=Math.cos(z.yk),s=Math.sin(z.yk);vx=mz(vx,f*c-l*s,w);vy=mz(vy,f*s+l*c,w);}}
      const SG=G.find(z=>(z.k==='barre'||z.k==='cae')&&t>z.t-(z.k==='barre'?.420:0)&&t<z.t+(z.k==='barre'?BAR:CAE));
      if(TG&&t>TG.t+TG.v.de-.02){const d=t-TG.t,k=(TG.v.X(d+1/HZ)-TG.v.X(d))*HZ;vx=0;vy=-TG.s*k;}
      else if(SG){const d=t-SG.t;if(SG.yk==null){const v=Math.hypot(vx,vy);SG.yk=SG.a?Math.atan2(SG.a[1]-y,SG.a[0]-x):v>.500?Math.atan2(vy,vx):0;SG.v0=SG.k==='barre'?Math.max(4.500,Math.min(6.800,v)):Math.min(6,v);}const w=SG.k==='barre'?SG.v0*(1-su((d+.150)/.950)):SG.v0*(1-su(d/.850));vx=Math.cos(SG.yk)*w;vy=Math.sin(SG.yk)*w;}
      else if(VG&&t>VG.t-.300&&t<VG.t+1.600){const d=t-VG.t,w=su((d+.300)/.200),v=vlat(d)*(VG.fz||1),h=(VG.ya??Math.PI)+VG.s*Math.PI/2;vx=mz(vx,Math.cos(h)*v,w);vy=mz(vy,Math.sin(h)*v,w);}
      else if(PG.some(z=>z.pen)){if(t>PG[0].t){const w=wPat(PG[0],t);vx*=w;vy*=w;}}
      else{const en=PG.some(z=>wPat(z,t)>.500);if(!en){const u=PG.reduce((m,z)=>t>z.t?Math.min(m,mz(.500,1.600,su((t-z.t-.600)/1.200))):m,1.600),ex=(p0[0]-x)*2.200,ey=(p0[1]-y)*2.200,e=Math.hypot(ex,ey),k=e>u?u/e:1;vx+=ex*k;vy+=ey*k;}}
      T[n].vx=vx;T[n].vy=vy;x+=vx/HZ;y+=vy/HZ;}
    T[N-1].vx=T[N-2].vx;T[N-1].vy=T[N-2].vy;let v=Math.hypot(T[0].vx,T[0].vy);for(const q of T){const w=Math.hypot(q.vx,q.vy);v+=(w-v)*.160;q.v=v;}
    { // cuánto acelera, suavizado: para inclinarse en las curvas y al arrancar o frenar
      const s=[];for(let n=0;n<N;n++){const i=Math.max(0,n-7),k=Math.min(N-1,n+7),h=(k-i)/HZ||1;s.push([(T[k].vx-T[i].vx)/h,(T[k].vy-T[i].vy)/h]);}let ax=0,ay=0;{const v=n=>Math.hypot(T[n].vx,T[n].vy),o=n=>Math.atan2(T[n].vy,T[n].vx);let i=0;while(i<N-1&&v(i)<1)i++;rumbo(N,n=>[o(n),su((v(n)-.700)/1.300)],v(i)<1?a.ya0??0:o(i),9).forEach((h,n)=>T[n].hb=h);}T.forEach((q,n)=>{ax+=(s[n][0]-ax)*.150;ay+=(s[n][1]-ay)*.150;q.ax=ax;q.ay=ay;});}
    return{...a,T};});
  /* la pelota */
  const B=[];const pie=(i,z)=>{const q=A[i].T[Math.min(N-1,Math.round(z.t*HZ))],p=pPat(z,z.t),u=z.cab?frente(p):punta(p,z.zur?1:-1),c=Math.cos(z.yk),s=Math.sin(z.yk),f=u[0]*S+.200,l=u[1]*S;return[q.x+f*c-l*s,q.y+f*s+l*c,Math.max(0,u[2]*S-(z.cab?.200:.250))];};
  /* el paso de cada uno: se acomoda para llegar bien parado a la patada */
  for(const a of A){const PG=(a.gestos||[]).filter(z=>z.k==='pega'),D=[0];for(let n=1;n<N;n++)D.push(D[n-1]+a.T[n].v/HZ/largo(a.T[n].v));let c=a.f0||0;
    if(PG[0]){const q=pat(PG[0]),n=cl(Math.round(q.t0*HZ),0,N-1);c=fase(Math.max(1.500,a.T[n].v),pPat(PG[0],q.t0+.080))-D[n]-.02;}
    a.T.forEach((q,n)=>{const t=n/HZ;for(const z of PG)if(!z.ok&&wPat(z,t)>.980&&t>z.t){z.ok=1;const p=pat(z),m=cl(Math.round((p.t1-.200)*HZ),0,N-1);z.sal=[n,fase(Math.max(1.500,a.T[m].v),pPat(z,p.t1-.200))-D[m]];}const z=PG.filter(z=>z.sal&&n>=z.sal[0]).pop();q.f=D[n]+(z?z.sal[1]:c);});let l=0;for(const q of a.T){q.fl=l;l+=q.v/HZ/DL;}}
  const Z=s=>s.pie==null?null:A[s.pie].gestos.find(z=>z.k==='pega'&&Math.abs(z.t-s.t0)<.020);
  // el que le pega de primera se acomoda para estar justo donde llega la pelota
  j.pelota.forEach((s,i)=>{const b=j.pelota[i-1];if(s.pie==null)return;const z=Z(s);if(b&&b.lleva==null&&b.a){const m=pie(s.pie,z);let ex=b.a[0]-m[0],ey=b.a[1]-m[1];const d=Math.hypot(ex,ey),k=z.pen?1:Math.min(1,1.800/(d||1));ex*=k;ey*=k;A[s.pie].T.forEach((q,n)=>{const t=n/HZ-s.t0,w=z.pen?1:t<0?su(1+t/1.100):su(1-t/1.300);q.x+=ex*w;q.y+=ey*w;});}s.de=pie(s.pie,z);});
  // último control: nadie atraviesa a nadie; se corre el que no está con la pelota (lo de antes de congelarse no se toca)
  if(j.aparta!=null){const n0=Math.round(j.aparta*HZ),cal=(i,t)=>{if(A[i].arq)return 3;for(const s of j.pelota){if(s.lleva===i&&t>s.t0-.200&&t<s.t1+.100)return 2;if(s.pie===i&&t>s.t0-1&&t<s.t0+.250)return 2;}for(const z of A[i].gestos||[])if((z.k==='barre'||z.k==='cae')&&t>z.t-.400&&t<z.t+2.500)return 2;return 0;},ju=(a,b,t)=>[a,b].every(i=>A[i].gestos?.some(z=>z.k==='barre'||z.k==='cae')||j.pelota.some(s=>s.lleva===i&&Math.abs(t-s.t1)<1));
    for(let vu=0;vu<14;vu++){let m=null;for(let n=n0+14;n<N;n+=5)for(let a=0;a<A.length;a++)for(let b=a+1;b<A.length;b++){const p=A[a].T[n],q=A[b].T[n],dx=q.x-p.x,dy=q.y-p.y;if(Math.abs(dx)>.900||Math.abs(dy)>.900)continue;const t=n/HZ,mi=ju(a,b,t)?.600:.850,d=Math.hypot(dx,dy);if(d<mi-.060&&(!m||mi-d>m.f)){const ca=cal(a,t),cb=cal(b,t);if(ca===cb&&ca)continue;m={f:mi-d,a,b,n,d,dx,dy,ca,cb};}}
      if(!m)break;const{a,b,n}=m,p=A[a].T[n],q=A[b].T[n],wx=q.vx-p.vx,wy=q.vy-p.vy,vw=Math.hypot(wx,wy);let u=m.d>.150?[m.dx/m.d,m.dy/m.d]:null;if(!u||vw>1.500){const k=vw>.300?[-wy/vw,wx/vw]:[0,1],s=m.dx*k[0]+m.dy*k[1]>=0?1:-1;u=[k[0]*s,k[1]*s];}
      const an=vw>1.500?.420:.800,mu=(i,s)=>A[i].T.forEach((z,k)=>{const e=(k-n)/HZ/an,g=Math.exp(-e*e)*cl((k-n0)/HZ/.450);if(g>.005){z.x+=u[0]*s*m.f*1.080*g;z.y+=u[1]*s*m.f*1.080*g;}});if(m.ca>m.cb)mu(b,1);else if(m.cb>m.ca)mu(a,-1);else{mu(a,-.500);mu(b,.500);}}}
  // llevándola: cada toque la adelanta un poco y el que corre la alcanza; nunca se para ni vuelve
  const lle=(i,n)=>{n=cl(n,0,N-1);const q=A[i].T[n],h=q.hb,k=fr(q.f+.080),to=.850+.300*largo(q.v)*cl(q.v/3)*k*(1-k);return[q.x+Math.cos(h)*to+Math.sin(h)*.150,q.y+Math.sin(h)*to-Math.cos(h)*.150,0];};
  const PZ=j.pelota;PZ.forEach((s,i)=>{const q=PZ[i+1];if(s.lleva==null&&q&&q.pie!=null)s.a=pie(q.pie,Z(q));else if(s.lleva==null&&q&&q.lleva!=null){const n=Math.round(q.t0*HZ);s.a=A[q.lleva].arq?s.a:lle(q.lleva,n);if(!A[q.lleva].arq)(A[q.lleva].toca??=[]).push({t:q.t0,que:'pie',p:s.a});q.de=null;}if(s.lleva==null&&s.pie==null&&!s.de)s.de=!i?s.a:PZ[i-1].a||lle(PZ[i-1].lleva,Math.round(s.t0*HZ));});
  const her=(p0,v0,p1,v1,T,u)=>{const u2=u*u,u3=u2*u;return[0,1].map(k=>(2*u3-3*u2+1)*p0[k]+(u3-2*u2+u)*T*v0[k]+(3*u2-2*u3)*p1[k]+(u3-u2)*T*v1[k]).concat(0);};
  let M=[[1,0,0],[0,1,0],[0,0,1]],w=[0,0,0];
  for(let n=0;n<N;n++){const t=n/HZ;let b=null,sg=null;for(const s of PZ)if(t>=s.t0||!b){if(t<s.t0)break;sg=s;const u=cl((t-s.t0)/(s.t1-s.t0));
      if(s.lleva!=null){b=lle(s.lleva,n);const z=A[s.lleva].gestos?.filter(z=>z.k==='pega').find(z=>Math.abs(z.t-s.t1)<.020),TT=Math.min(.700,s.t1-s.t0);
        // el último toque antes de pegarle: la pelota rueda sola hasta el lugar justo
        if(z&&s.t1-t<TT){const m=pie(s.lleva,z),a=Math.round((s.t1-TT)*HZ),p0=lle(s.lleva,a),p1=lle(s.lleva,a+3),v0=[(p1[0]-p0[0])*20,(p1[1]-p0[1])*20],d=Math.hypot(m[0]-p0[0],m[1]-p0[1]),e=[(m[0]-p0[0])/(d||1),(m[1]-p0[1])/(d||1)],v=Math.min(Math.hypot(...v0),d/TT*1.900);b=her(p0,e.map(x=>x*v),m,e.map(x=>x*Math.min(1.200,d/TT)),TT,1-(s.t1-t)/TT);}}
      else{ // va sola: por el piso frena de a poco; por el aire casi no frena y cae con la gravedad
        const e=s.fr?1-(1-u)**s.fr:u*(1+(s.alto?.080:.260)*(1-u)),c=s.cur||[0,0],k=4*e*(1-e),z0=s.de[2]||0,z1=s.a[2]||0;b=[mz(s.de[0],s.a[0],e)+c[0]*k,mz(s.de[1],s.a[1],e)+c[1]*k,Math.max(0,s.cae?z0+(z1-z0)*u*u:mz(z0,z1,u)+(s.alto||0)*4*u*(1-u))];}}
    // el giro se va acumulando: por el piso rueda para donde va; por el aire gira más lento, para atrás o de costado si va con efecto
    const a=n?B[n-1]:{x:b[0],y:b[1]},vx=(b[0]-a.x)*HZ,vy=(b[1]-a.y)*HZ,v=Math.hypot(vx,vy)||1e-6,aire=b[2]>.120&&sg&&sg.lleva==null,W=sg?.cur?[0,0,-Math.sign(sg.cur[1]*(sg.a[0]-sg.de[0])||1)*9]:aire?[vy/v*7,-vx/v*7,0]:[-vy/v*15*Math.tanh(v/.230/15),vx/v*15*Math.tanh(v/.230/15),0];
    w=w.map((x,i)=>x+(W[i]-x)*.250);const g=Math.hypot(...w)/HZ;if(g>1e-5){const u=uni(w),c=Math.cos(g),q=Math.sin(g);M=M.map(m=>{const d=u[0]*m[0]+u[1]*m[1]+u[2]*m[2],x=[u[1]*m[2]-u[2]*m[1],u[2]*m[0]-u[0]*m[2],u[0]*m[1]-u[1]*m[0]];return m.map((k,i)=>k*c+x[i]*q+u[i]*d*(1-c));});}
    B.push({x:b[0],y:b[1],z:b[2],v,M});}
  /* hacia dónde mira: al correr, hacia donde va; quieto o marcando, a la pelota. Gira de a poco */
  for(const a of A){const v0=a.T[0];if(!a.arq&&!a.marca&&v0.v>1.800)a.ya0=Math.atan2(v0.vy,v0.vx);const ya0=a.ya0;const ll=a.arq?[]:PZ.filter(s=>s.lleva!=null&&A[s.lleva]===a);
    // para mirar la pelota alcanza con que quede a la vista: el cuerpo gira lo justo y el resto lo hace la cabeza
    const vista=(al,y)=>{const d=dan(al-y);return y+Math.sign(d)*Math.max(0,Math.abs(d)-.900);};
    rumbo(N,(n,y)=>{const q=a.T[n],b=B[n],t=n/HZ,v=Math.hypot(q.vx,q.vy)*.5+q.v*.5,al=Math.atan2(b.y-q.y,b.x-q.x),cb=.010+.300*su((Math.hypot(b.y-q.y,b.x-q.x)-1.500)/4.500), // si le pasa pegada no la sigue con todo el cuerpo
      vd=Math.atan2(q.vy,q.vx);
      // los gestos mandan sobre todo lo demás
      for(const z of a.gestos||[]){if(z.k==='pega'){const p=pat(z);if(t>p.t0-.100&&t<p.t1-.250)return[z.yk,25];}if(z.k==='vuela'&&t>z.t-.350&&t<z.t+1.900)return[z.ya??Math.PI,25];if(z.k==='tira'&&t>z.t+z.v.de-.300)return[Math.PI,25];if((z.k==='barre'||z.k==='cae')&&z.yk!=null&&t>z.t-.350&&t<z.t+(z.k==='barre'?BAR:CAE))return[z.yk,25];}
      if((a.gestos||[]).some(z=>(z.k==='festeja'||z.k==='lamenta')&&t>z.t)&&v<2.200)return[y,0];
      for(const m of a.mira||[])if(t>=m[0]&&t<m[1])return[Math.atan2(m[3]-q.y,m[2]-q.x),1.500];
      if(a.arq){const k=PZ.find(s=>s.lleva!=null&&A[s.lleva]===a);return k&&t>=k.t0-.050?[y,0]:[al,1];}
      if(ll.some(s=>t>s.t0-.150&&t<s.t1))return[q.hb,2];
      const en=(a.marca||[]).some(m=>t>=m[0]&&t<m[1]);
      // el que marca corre mirando de reojo la pelota; los demás miran para donde corren y, si están casi parados, a la pelota
      const c=su((v-1.500)/1.200);if(en){const d=dan(al-vd),o=vd+Math.sign(d)*Math.min(Math.abs(d),mz(1.500,.350,su((v-1.800)/2.200)))*(1-su((Math.abs(d)-1.900)/.900));return c>.350?[o,c]:[vista(al,y),cb];}
      return c>.300?[vd,c]:[vista(al,y),cb*(1-c)];
    },ya0).forEach((y,n)=>a.T[n].ya=y);}
  for(const s of PZ)if(s.lleva!=null&&A[s.lleva].arq){const a=A[s.lleva],n0=Math.round(s.t0*HZ),p0=B[Math.max(0,n0-1)],h0=[p0.x,p0.y,p0.z];(a.agarra??=[]).push([s.t0,s.t1]);if(!(a.toca||[]).some(z=>z.que==='manos'&&Math.abs(z.t-s.t0)<.300))(a.toca??=[]).push({t:s.t0,que:'manos',p:h0,an:.300,de:.350});
    for(let n=n0;n<=Math.min(N-1,Math.round(s.t1*HZ));n++){const q=a.T[n],p=cuerpoDe(a,q,n/HZ),d=mano(p,-1),e=mano(p,1),c=Math.cos(q.ya),v=Math.sin(q.ya),m=[0,1,2].map(k=>(d[k]+e[k])/2),w=su((n-n0)/14),X=[q.x+(m[0]*c-m[1]*v)*S,q.y+(m[0]*v+m[1]*c)*S,Math.max(0,m[2]*S-.200)];B[n]={...B[n],x:Math.min(j.gol==null?-.140:9,mz(h0[0],X[0],w)),y:mz(h0[1],X[1],w),z:mz(h0[2],X[2],w),v:0,M:p0.M,mano:1};}}
  /* el pie apoyado queda clavado en el pasto: se busca cada apoyo, se elige un punto fijo y se guarda cuánto hay que correr el pie en cada cuadro */
  for(const a of A){const Q=a.T.map((q,n)=>{const{p}=pose(a,q,n/HZ),c=Math.cos(q.ya),s=Math.sin(q.ya);return[-1,1].map(l=>{const u=punta(p,l);return[q.x+(u[0]*c-u[1]*s)*S,q.y+(u[0]*s+u[1]*c)*S,u[2]];});});
    [0,1].forEach(l=>{const X=new Array(N).fill(null),ap=n=>{if(n<1||n>=N-1)return false;const b=Q[n-1][l],c=Q[n+1][l];return Q[n][l][2]<9.500&&Q[n][l][2]<Q[n][1-l][2]+5&&Math.hypot(c[0]-b[0],c[1]-b[1])*HZ/2<.600+.420*a.T[n].v;};
      for(let n=0;n<N;){if(!ap(n)){n++;continue;}let m=n;while(m<N&&ap(m))m++;if(m-n>2){let x=0,y=0;const lg=m-n;if(lg<70){for(let i=n;i<m;i++){x+=Q[i][l][0]/lg;y+=Q[i][l][1]/lg;}for(let i=n;i<m;i++)X[i]=[x-Q[i][l][0],y-Q[i][l][1]];}}n=m;}
      const Y=X.map(v=>v||[0,0]);for(let k=0;k<3;k++){const Z=Y.map(v=>v.slice());for(let n=1;n<N-1;n++)for(const q of[0,1])Y[n][q]=X[n]&&X[n-1]&&X[n+1]?Z[n][q]:(Z[n-1][q]+Z[n][q]*2+Z[n+1][q])/4;}
      a.T.forEach((q,n)=>{(q.pi??=[])[l]=Y[n];});});}
  return hornea({...j,A,B,N});
}
const dob=(a,b,l1,l2,po)=>{let v=b.map((x,i)=>x-a[i]),d=Math.hypot(...v)||1e-6;const mx=(l1+l2)*.998;if(d>mx){v=v.map(x=>x*mx/d);d=mx;}const u=v.map(x=>x/d),t=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-t*t)),k=po[0]*u[0]+po[1]*u[1]+po[2]*u[2],w=uni(po.map((x,i)=>x-u[i]*k)),r=u.map((x,i)=>x*t+w[i]*h);return[uni(r),uni(v.map((x,i)=>x-r[i]))];};
function clava(p,q){const c=Math.cos(q.ya),s=Math.sin(q.ya),v=p.v.slice();[0,1].forEach(l=>{const[dx,dy]=q.pi[l];if(Math.abs(dx)+Math.abs(dy)<.002)return;const i=l?6:3,f=(dx*c+dy*s)/S,g=(-dx*s+dy*c)/S,a=[0,0,0],m=v[i].map((x,k)=>x*23+v[i+1][k]*22+(k===0?f:k===1?g:0));const po=v[i].map((x,k)=>x-v[i+1][k]);po[0]+=.150;[v[i],v[i+1]]=dob(a,m,23,22,po);});return{...p,v};}
// ningún pie se hunde en el pasto: el que quedaría abajo se levanta doblando la rodilla
function suelo(p){if(p.v[2][2]<.500||p.sue)return p;const v=p.v;let o=null;for(const l of[-1,1]){const i=l<0?3:6,F=v[i+2],h=p.r[2]+v[0][2]*l*4.700-1.500,t=h+v[i][2]*23+v[i+1][2]*22,d=-Math.sqrt(Math.max(0,1-F[2]*F[2])),s=Math.min(t+d*3.500,t+F[2]*8.600+d*2.500-1.700);if(s<-.200){o??=v.slice();const m=[0,1,2].map(k=>v[i][k]*23+v[i+1][k]*22-(k===2?s:0)),k=v[i].map((x,q)=>x-v[i+1][q]);k[0]+=.300;[o[i],o[i+1]]=dob([0,0,0],m,23,22,k);}}return o?{...p,v:o}:p;}
const cuerpoDe=(a,q,t)=>{const p=pose(a,q,t).p;return suelo(alcanza(q.pi&&!p.sue?clava(p,q):p,q,a,t));};
/* deja listas todas las poses de una jugada y alisa los saltos: ningún brazo ni pierna gira más rápido que los de una persona */
function hornea(J){for(const a of J.A){const V=a.V=a.T.map((q,n)=>cuerpoDe(a,q,n/HZ)),N=V.length,an=(u,w)=>Math.acos(cl(u[0]*w[0]+u[1]*w[1]+u[2]*w[2],-1,1))*HZ/rad;
    for(let h=0;h<13;h++){const X=V.map(p=>p.v[h]),tope=h<3?700:h===4||h===7?1900:1500;for(let vu=0;vu<4;vu++){let algo=0;const m=new Float32Array(N);for(let n=1;n<N;n++)if(an(X[n],X[n-1])>tope){algo=1;for(let i=-7;i<=6;i++){const k=n+i;if(k>0&&k<N-1)m[k]=Math.max(m[k],1-Math.abs(i+.500)/7.500);}}if(!algo)break;const Y=X.slice();for(let n=1;n<N-1;n++)if(m[n]>0){const s=[0,0,0];for(let i=-4;i<=4;i++){const x=Y[cl(n+i,0,N-1)],w=Math.exp(-i*i/8);for(let k=0;k<3;k++)s[k]+=x[k]*w;}const u=uni(s);X[n]=uni(Y[n].map((x,k)=>x+(u[k]-x)*m[n]));}}
      V.forEach((p,n)=>{if(p.v[h]!==X[n]){V[n]={...p,v:p.v.slice()};V[n].v[h]=X[n];}});}
    V.forEach((p,n)=>V[n]=suelo(p));
    // la cadera sube y baja sin golpes
    for(let n=2;n<N-2;n++)if(Math.abs(V[n].r[2]-V[n-1].r[2])>3.200){for(let i=-3;i<=3;i++){const k=cl(n+i,1,N-2);V[k]={...V[k],r:[V[k].r[0],V[k].r[1],(V[k-1].r[2]+V[k].r[2]*2+V[k+1].r[2])/4]};}}}
  return J;}
function pose(a,q,t){
  let p=paso(q.v,q.f),al=0;const h=dan(Math.atan2(q.vy,q.vx)-q.ya),co=a.arq?1:su((Math.abs(Math.sin(h))-.550)/.350)*su((q.v-.500)/.8);
  {const at=a.arq?0:su((-Math.cos(h)-.350)/.350);if(at>0)p=mzV(p,paso(q.v,-q.f),at);}
  if(co>0){const L=cua('lado',q.fl,1),iz=(Math.sin(h)>0)!==(CAP.lado.sg>0);p=mzV(p,iz?esp(L):L,co*(a.arq?1:.800));}
  const re=a.arq?mzV(aV('ataja'),piso({...cua('lado',.25,1),r:[0,0,0]}),.25+.12*Math.sin(t*7+(a.f0||0)*6)):quieto(t+(a.f0||0)*9);
  p=mzV(re,p,su((q.v-.150)/(a.arq?1.100:1)));
  {const c=Math.cos(q.ya),s=Math.sin(q.ya),k=a.arq?.4:1;p=inclina(p,cl((q.ay*c-q.ax*s)/9.800*.550,-.260,.260)*k,cl((q.ax*c+q.ay*s)/9.800*.340,-.200,.180)*k);}
  for(const[t0,t1]of a.agarra||[])if(t>t0-.050&&t<t1+.200){const w=su((t-t0-.120)/.300)*(1-su((t-t1)/.200)),k=su((t-t0-.250)/.550)*(1-su((q.v-.600)/.8));p=mzV(brazos(p,'agarra',w),{...aV('agarra')},k*w);}
  for(const z of a.gestos||[]){const d=t-z.t;
    if(z.k==='pega'){const w=wPat(z,t);if(w>0){const g=pPat(z,t);p=mzV(p,{...g,r:[0,0,g.r[2]],cab:z.cab?-6:14},w*(z.su??1));}}
    if(z.k==='vuela'&&d>-.360)p=mzV(p,(k=>({...k,r:[0,0,k.r[2]+(d>.060&&d<.480?Math.sin((d-.060)/.420*Math.PI)*11*(z.alto??1):0)]}))(vuela(d,z.s)),su((d+.360)/.120)*(1-su((d-1.350)/.750)));
    if(z.k==='tira'&&d>z.v.de){const g=z.v.P(d),m=z.s>0?g:esp(g);p=mzV(p,m,su((d-z.v.de)/.220));if(d>z.v.de+.220)p={...p,sue:1};}
    if(z.k==='barre'&&d>-.420&&d<BAR+.200)p=mzV(p,barre(d),su((d+.420)/.160)*(1-su((d-BAR+.200)/.400)));
    if(z.k==='cae'&&d>0&&d<CAE+.200)p=mzV(p,caePo(d),su(d/.160)*(1-su((d-CAE+.200)/.400)));
    if(z.k==='salta'&&d>-.500&&d<.500){const c=CAP.salto,g=cua('salto',(d+.500)*30);p=mzV(p,{...g,r:[0,0,g.r[2]]},su((d+.500)/.150)*(1-su((d-.300)/.200)));}
    if(z.k==='festeja'&&d>0)p=brazos(brazos(p,'llega',su(d/.300)),'festeja',su((d-.180)/.400)*(.880+.120*Math.sin(t*9+(a.f0||0)*5)));
    if(z.k==='lamenta'&&d>0)p=brazos(p,'lamenta',su(d/.450)*(1-su((q.v-2)/1.500)));}
  // la agarró en el aire: los brazos siguen con la pelota aunque el cuerpo todavía esté bajando
  if(a.arq&&(a.gestos||[]).some(z=>z.k==='salta'))for(const[t0,t1]of a.agarra||[])if(t>t0-.050&&t<t1)p=brazos(p,'agarra',su((t-t0-.060)/.420));
  return{p,al};
}
// cuando va muy fuerte, una estela corta y suave para que el ojo la siga
const estela=(P,J,n,c)=>{const v=J.B[n].v,k=cl((v-11)/10);if(k<=0||n<5)return'';const R=x=>Math.round(x*10)/10,q=[0,1,2,3,4,5].map(i=>{const b=i?J.B[n-i]:c;return P(b.x,b.y,b.z+.170);}),L=[],D=[];q.forEach((p,i)=>{const a=q[Math.max(0,i-1)],b=q[Math.min(5,i+1)],h=Math.hypot(b[0]-a[0],b[1]-a[1])||1,w=p[2]*.190*(1-i/5);L.push([p[0]-(b[1]-a[1])/h*w,p[1]+(b[0]-a[0])/h*w]);D.unshift([p[0]+(b[1]-a[1])/h*w,p[1]-(b[0]-a[0])/h*w]);});return`<path d="M${L.concat(D).map(p=>R(p[0])+' '+R(p[1])).join('L')}Z" fill="#fff" opacity="${Math.round(k*22)/100}"/>`;};
/* un cuadro: devuelve el svg de los futbolistas y la pelota, de lejos a cerca */
function cuadro(J,P,t,vi){
  const x=cl(t,0,J.dura)*HZ,n=Math.min(J.N-2,Math.floor(x)),u=x-n,m=(a,b,k)=>mz(a[k],b[k],u),b0=J.B[n],b1=J.B[n+1],b={x:m(b0,b1,'x'),y:m(b0,b1,'y'),z:m(b0,b1,'z')};
  const L=J.A.filter(a=>{if(!vi)return 1;const q=a.T[n],p=P(q.x,q.y);return p[0]>vi[0]&&p[0]<vi[2]&&p[1]>vi[1]&&p[1]<vi[3];}).map(a=>{const q0=a.T[n],q1=a.T[n+1],q={};for(const k of['x','y','v','f','fl','vx','vy','ax','ay'])q[k]=m(q0,q1,k);if(Math.abs(q1.f-q0.f)>.200)q.f=q0.f;q.ya=q0.ya+dan(q1.ya-q0.ya)*u;q.pi=[0,1].map(l=>[0,1].map(k=>mz(q0.pi[l][k],q1.pi[l][k],u)));let{p,al}=pose(a,q,t);p=alcanza(clava(p,q),q,a,t);return{e:P(q.x,q.y)[2],h:()=>mj3d.pone(P,{...a.base,x:q.x,y:q.y,ya:q.ya/rad,m:null,mi:[b.x,b.y],po:p,al})};});
  const s0=P(b.x,b.y),pe=estela(P,J,n,b)+mj3d.pelota(P,b.x,b.y,b.z,1,(u<.5?b0:b1).M);
  const den=b.x>.12&&b.y>-3.700; // adentro del arco (o detrás, del lado de allá)
 if(!den)L.push({e:s0[2],h:()=>pe});
  return{gente:L.sort((a,c)=>a.e-c.e).map(l=>l.h()).join(''),red:den?pe:'',b};
}
/* lo mismo, pero para pintar en el lienzo: la lista de futbolistas (de lejos a cerca), la pelota y su estela */
function escena(J,P,t,vi){
  const x=cl(t,0,J.dura)*HZ,n=Math.min(J.N-2,Math.floor(x)),u=x-n,b0=J.B[n],b1=J.B[n+1],b={x:mz(b0.x,b1.x,u),y:mz(b0.y,b1.y,u),z:mz(b0.z,b1.z,u),M:(u<.5?b0:b1).M,v:mz(b0.v,b1.v,u)},L=[];if(J.de){const w=1-su((t-J.de.t)/.300);if(w>0){const k=Math.round(J.de.t*HZ),z=J.de.J.B[Math.min(J.de.J.N-1,k)],r0=J.B[k];b.x+=(z.x-r0.x)*w;b.y+=(z.y-r0.y)*w;b.z=Math.max(0,b.z+(z.z-r0.z)*w);}}
  for(const a of J.A){const q0=a.T[n],p0=P(q0.x,q0.y);if(vi&&(p0[0]<vi[0]||p0[0]>vi[2]||p0[1]<vi[1]||p0[1]>vi[3]))continue;const q1=a.T[n+1];
    let X=mz(q0.x,q1.x,u),Y=mz(q0.y,q1.y,u),ya=q0.ya+dan(q1.ya-q0.ya)*u,po=u<.020?a.V[n]:mzV(a.V[n],a.V[n+1],u);
    // al seguir después de elegir: de la pose congelada a la que toca, sin salto
    if(J.de){const w=1-su((t-J.de.t)/.380);if(w>0){const D=J.de.J,z=D.A[J.A.indexOf(a)],k=Math.min(D.N-1,n),k0=Math.min(D.N-1,Math.round(J.de.t*HZ)),r0=a.T[Math.round(J.de.t*HZ)];X+=(z.T[k0].x-r0.x)*w;Y+=(z.T[k0].y-r0.y)*w;ya+=dan(z.T[k].ya-ya)*w;if(w>.020)po=mzV(po,z.V[k],w);}}
    L.push({...a.base,id:J.A.indexOf(a),or:a.O&&a.O[Math.min(a.O.length-1,Math.floor(n/3))],e:p0[2],x:X,y:Y,ya:ya/rad,mi:[b.x,b.y],po,yo:a.yo});}
  L.sort((a,c)=>a.e-c.e);let es=null;const k=cl((b.v-11)/10);if(k>0&&n>5&&!b0.mano){es={k,p:[]};for(let i=0;i<6;i++){const c=i?J.B[n+1-i]:b;es.p.push(P(c.x,c.y,c.z+.200));}}
  return{L,b,eb:P(b.x,b.y)[2],es,den:b.x>.120&&b.y>-3.700};
}
window.mjMueve={escena,cuerpoDe,clava,pose,punta,arma,cuadro,paso,su,cl,CAP};
})()
