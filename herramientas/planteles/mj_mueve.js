/* Mi jugador: el movimiento. Motor chico para animar una jugada con los futbolistas 3D (mj3d) y la misma cámara de la escena.
   Una jugada es: actores con un recorrido [[t,x,y],...] y gestos (patea, vuela, festeja, lamenta), y la pelota por tramos (la lleva alguien, o va por el piso o por el aire). */
(()=>{
const PO=mj3d.PO,rad=Math.PI/180,TAU=2*Math.PI,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),su=v=>{v=cl(v);return v*v*(3-2*v);},mz=(a,b,t)=>a+(b-a)*t,dan=a=>((a+3*Math.PI)%TAU+TAU)%TAU-Math.PI;
// mezcla de dos poses
const mezcla=(A,B,t)=>{if(t<=0)return A;if(t>=1)return B;const o={};for(const k of['c','a','g','xd','xi','ro','ar','cab'])o[k]=mz(A[k]||0,B[k]||0,t);for(const k of['pd','pi','md','mi'])o[k]=A[k].map((v,i)=>mz(v,B[k][i],t));
  if(A.cu!=null||B.cu!=null){o.cu=mz(A.cu??A.c,B.cu??B.c,t);o.rl=mz(A.cu!=null?A.rl??80:0,B.cu!=null?B.rl??80:0,t);}const m=t<.5?A:B;o.son=m.son;o.mal=m.mal;return o;};
// un paso completo de carrera, por pierna: [fase, adelante, alto del tobillo, punta del pie hacia abajo]. De 0 a .36 el pie está apoyado
const PIE=[[0,14,7,10],[.1,3,4.500,2],[.22,-11,5,18],[.36,-28,11,55],[.48,-36,21,72],[.6,-25,29,74],[.74,-2,27,45],[.88,18,19,12],[1,14,7,10]];
const pie=f=>{f=((f%1)+1)%1;let i=0;while(f>PIE[i+1][0])i++;const n=PIE.length-1,g=k=>k<0?PIE[n+k]:k>n?PIE[k-n]:PIE[k],a=g(i-1),b=PIE[i],c=PIE[i+1],d=g(i+2),h=c[0]-b[0],t=(f-b[0])/h,ta=k=>{const p=k===0?a:b,q=k===0?c:d,x=k===0?b[0]:c[0];let dp=p[0],dq=q[0];if(dp>x-1e-9)dp-=1;if(dq<x+1e-9)dq+=1;return[1,2,3].map(j=>(q[j]-p[j])/(dq-dp)*h);},A=ta(0),B=ta(1);
  return[1,2,3].map((j,k)=>{const t2=t*t,t3=t2*t;return(2*t3-3*t2+1)*b[j]+(t3-2*t2+t)*A[k]+(-2*t3+3*t2)*c[j]+(t3-t2)*B[k];});};
const corre=(f,w=1)=>{const d=pie(f),i=pie(f+.5),s=Math.cos(TAU*(f-.02)),u=(1+s)/2,q=(v,l)=>[v[0]*w,l*(3.500+1.500*(1-w)),4.500+(v[1]-4.500)*w];
  return{c:48-1.500*Math.cos(2*TAU*(f-.13))*w,a:5+11*w,g:-19*s*w,pd:q(d,-1),xd:d[2]*w,pi:q(i,1),xi:i[2]*w,mi:[mz(-17,26,u),mz(17,8,u),mz(60,68,u)].map((v,k)=>k?v:mz(6,v,w)),md:[mz(26,-17,u),-mz(8,17,u),mz(68,60,u)].map((v,k)=>k?v:mz(6,v,w)),ro:.06,cab:4};};
const quieto=t=>({...PO.parado,c:47.500+.5*Math.sin(t*2.600),a:6,mi:[9,14,52],md:[9,-14,52]}),alerta=t=>({...PO.ataja,c:39+1.200*Math.sin(t*9)});
// los gestos: poses clave alrededor del momento 0
const PATEA=[[-.17,{c:46.500,a:7,g:20,pd:[-31,-6,27],xd:62,pi:[7,5,5],xi:4,mi:[17,31,68],md:[-17,-18,60],ro:.08,cab:18}],[0,{c:46,a:3,g:2,pd:[15,-3,6.500],xd:34,pi:[-3,6,4.500],xi:4,mi:[2,32,62],md:[2,-25,62],ro:.08,cab:20}],[.13,{c:47.500,a:6,g:-20,pd:[37,3,29],xd:14,pi:[-10,5,6],xi:24,mi:[24,10,70],md:[-20,-19,60],ro:.08,cab:8}]];
const gesto=(l,d)=>{if(d<=l[0][0])return l[0][1];for(let i=0;i<l.length-1;i++)if(d<l[i+1][0])return mezcla(l[i][1],l[i+1][1],su((d-l[i][0])/(l[i+1][0]-l[i][0])));return l[l.length-1][1];};
const brazos=(p,q,w)=>{const b=mezcla(p,q,w);return{...p,mi:b.mi,md:b.md,ar:b.ar,son:w>.5?q.son:p.son,mal:w>.5?q.mal:p.mal,a:mz(p.a,q.a,w*.6),cab:b.cab};};

const HZ=60;
/* prepara una jugada: recorre el tiempo una vez y guarda dónde está cada uno, hacia dónde mira y en qué paso va */
function arma(j){
  const N=Math.ceil(j.dura*HZ)+1;
  const pos=(r,t)=>{if(t<=r[0][0])return r[0].slice(1,3);for(let i=0;i<r.length-1;i++)if(t<=r[i+1][0]){const a=r[Math.max(0,i-1)],b=r[i],c=r[i+1],d=r[Math.min(r.length-1,i+2)],h=c[0]-b[0],u=(t-b[0])/h,u2=u*u,u3=u2*u;return[1,2].map(k=>{const va=i===0?(r.sale?.[k-1]??(c[k]-b[k])/h*.5):(c[k]-a[k])/(c[0]-a[0]),vb=i+2>=r.length?0:(d[k]-b[k])/(d[0]-b[0]);return(2*u3-3*u2+1)*b[k]+(u3-2*u2+u)*h*va+(-2*u3+3*u2)*c[k]+(u3-u2)*h*vb;});}return r[r.length-1].slice(1,3);};
  const A=j.actores.map(a=>{const T=[];let ya=a.ya0,di=0,[px,py]=pos(a.r,0);for(let n=0;n<N;n++){const t=n/HZ,[x,y]=pos(a.r,t),v=Math.hypot(x-px,y-py)*HZ;di+=v/HZ;T.push({x,y,v:n?v:0,di,vx:(x-px)*HZ,vy:(y-py)*HZ});px=x;py=y;}T[0].v=T[1].v;T[0].vx=T[1].vx;T[0].vy=T[1].vy;return{...a,T,ya};});
  // la pelota
  const B=[];let g=0,pb=null;
  for(let n=0;n<N;n++){const t=n/HZ;let b=null;for(const s of j.pelota){if(t<s.t0)break;const u=cl((t-s.t0)/(s.t1-s.t0));
      if(s.lleva!=null){const q=A[s.lleva].T[n],v=q.v||1,ux=v>.4?q.vx/v:Math.cos(A[s.lleva].ya),uy=v>.4?q.vy/v:Math.sin(A[s.lleva].ya),to=.95+.32*Math.abs(Math.sin(q.di*1.9))*cl(v/5);b=[q.x+ux*to+uy*.12,q.y+uy*to-ux*.12,0];if(s.de&&u<1){const w=su((t-s.t0)/.18);b=b.map((k,i)=>mz(s.de[i],k,w));}}
      else{const e=1-(1-u)**(s.fr||1),c=s.cur||[0,0],k=4*e*(1-e);b=[mz(s.de[0],s.a[0],e)+c[0]*k,mz(s.de[1],s.a[1],e)+c[1]*k,Math.max(0,mz(s.de[2]||0,s.a[2]||0,e)+(s.alto||0)*4*e*(1-e))];}}
    b=b||[0,0,0];if(pb)g+=Math.hypot(b[0]-pb[0],b[1]-pb[1])/.32*.55;const mv=pb?[b[0]-pb[0],b[1]-pb[1]]:[1,0];B.push({x:b[0],y:b[1],z:b[2],g,mv});pb=b;}
  // hacia dónde mira cada uno: al correr, hacia donde va; quieto, a la pelota. Gira de a poco
  for(const a of A){let ya=a.ya0;for(let n=0;n<N;n++){const q=a.T[n],b=B[n],t=n/HZ,al=Math.atan2(b.y-q.y,b.x-q.x);let ob=a.arq||q.v<1.300?al:Math.atan2(q.vy,q.vx);for(const m of a.mira||[])if(t>=m[0]&&t<m[1])ob=Math.atan2(m[3]-q.y,m[2]-q.x);const vu=(a.gestos||[]).find(z=>z.k==='vuela'&&t>=z.t);if(vu)ob=q.ya0??ya;ya+=cl(dan(ob-ya)*.22,-.14,.14);q.ya=ya;q.al=al;}}
  return{...j,A,B,N};
}
function pose(a,q,t){
  const w=su(q.v/4.200),f=(a.f0||0)+q.di/2.950;let p=a.arq?alerta(t+a.f0):mezcla(quieto(t+(a.f0||0)*7),corre(f,Math.max(.35,cl(q.v/5.500))),w),al=0;
  if(t<.3)p=mezcla(typeof a.po0==='string'?PO[a.po0]:a.po0,p,su(t/.3));
  if(w>.5&&!a.arq)al=.05*Math.max(0,-Math.cos(2*TAU*(f-.13)))*w;
  for(const z of a.gestos||[]){const d=t-z.t;
    if(z.k==='patea'){const u=su((d+.34)/.17)*(1-su((d-.15)/.24));if(u>0)p=mezcla(p,gesto(PATEA,d),u);}
    if(z.k==='vuela'&&d>-.12){const E={...PO.estira,rl:80*z.s,cu:9};if(z.s<0)Object.assign(E,{pd:[-3,-4,4],pi:[-9,5,17],xd:55,xi:45,md:[9,-3,106],mi:[8,5,104]});const im={...PO.ataja,c:33,a:28};p=d<0?mezcla(p,im,su((d+.12)/.12)):mezcla(im,E,su(d/(z.du||.34)));al=(z.alto||.7)*4*cl(d/.5)*(1-cl(d/.5));}
    if(z.k==='festeja'&&d>0)p=brazos(p,PO.festeja,su(d/.3));
    if(z.k==='lamenta'&&d>0)p=q.v<1.500?mezcla(p,PO.lamenta,su(d/.45)):p;}
  return{p,al};
}
/* un cuadro: devuelve el svg de los futbolistas y la pelota, de lejos a cerca */
function cuadro(J,P,t){
  const x=cl(t,0,J.dura)*HZ,n=Math.min(J.N-2,Math.floor(x)),u=x-n,b0=J.B[n],b1=J.B[n+1],b={x:mz(b0.x,b1.x,u),y:mz(b0.y,b1.y,u),z:mz(b0.z,b1.z,u),g:mz(b0.g,b1.g,u)};
  const L=J.A.map(a=>{const q0=a.T[n],q1=a.T[n+1],q={x:mz(q0.x,q1.x,u),y:mz(q0.y,q1.y,u),v:mz(q0.v,q1.v,u),di:mz(q0.di,q1.di,u),ya:q0.ya+dan(q1.ya-q0.ya)*u},{p,al}=pose(a,q,t);return{e:P(q.x,q.y)[2],h:()=>mj3d.pone(P,{...a.base,x:q.x,y:q.y,ya:q.ya/rad,m:null,mi:[b.x,b.y],po:p,al})};});
  const s0=P(b.x,b.y),s1=P(b.x+(b1.mv[0]||.001)*3,b.y+b1.mv[1]*3),pe=mj3d.pelota(P,b.x,b.y,b.z,1,b.g,Math.atan2(s1[1]-s0[1],s1[0]-s0[0]));
  const den=b.x>.12;if(!den)L.push({e:s0[2],h:()=>pe});
  return{gente:L.sort((a,c)=>a.e-c.e).map(l=>l.h()).join(''),red:den?pe:'',b};
}
window.mjMueve={arma,cuadro,corre,pie,su,cl};
})()
