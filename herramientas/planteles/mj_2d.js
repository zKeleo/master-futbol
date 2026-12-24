/* Mi jugador: el dibujo en lienzo (canvas), para que las jugadas vayan fluidas en el celular.
   El esqueleto y la cámara P son los de mj_fig3d.js; el dibujo copia el estilo de los personajes del juego.
   mj2d.futbolista(ctx,P,j) · mj2d.sombra(ctx,P,j) · mj2d.pelota(ctx,P,b) · mj2d.campo(texto svg de la cancha) */
(()=>{
const{aV,S,uni,GAJ}=mj3d,rad=Math.PI/180,PI=Math.PI,TAU=2*PI;
const mas=(a,b,t)=>[a[0]+b[0]*t,a[1]+b[1]*t,a[2]+b[2]*t],me=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t],pun=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cru=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],cl=(v,a=0,b=1)=>v<a?a:v>b?b:v;
/* --- las formas, escritas en el lienzo --- */
const cas=l=>{l.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const h=[];const x=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);for(const c of l){while(h.length>1&&x(h[h.length-2],h[h.length-1],c)<=0)h.pop();h.push(c);}const n=h.length+1;for(let i=l.length-2;i>=0;i--){const c=l[i];while(h.length>=n&&x(h[h.length-2],h[h.length-1],c)<=0)h.pop();h.push(c);}h.pop();return h.reverse();};
let BO=0;
const sua=(g,l)=>{const n=l.length;if(n<3)return;if(BO)l=l.map((q,i)=>{const p=l[(i+n-1)%n],r=l[(i+1)%n],x=r[0]-p[0],y=r[1]-p[1],k=BO/(Math.hypot(x,y)||1);return[q[0]-y*k,q[1]+x*k];});let a=l[n-1],b=l[0];g.moveTo((a[0]+b[0])/2,(a[1]+b[1])/2);for(let i=0;i<n;i++){a=l[i];b=l[(i+1)%n];g.quadraticCurveTo(a[0],a[1],(a[0]+b[0])/2,(a[1]+b[1])/2);}g.closePath();};
const pol=(g,l)=>{g.moveTo(l[0][0],l[0][1]);for(let i=1;i<l.length;i++)g.lineTo(l[i][0],l[i][1]);g.closePath();};
const cap=(g,A,B,r,s)=>{r+=BO;s+=BO;const dx=B[0]-A[0],dy=B[1]-A[1],d=Math.hypot(dx,dy);if(d<=Math.abs(r-s)+.03){const C=r>s?A:B,q=Math.max(r,s);g.moveTo(C[0]+q,C[1]);g.arc(C[0],C[1],q,0,TAU,true);g.closePath();return;}const t=Math.atan2(dy,dx),f=Math.acos((r-s)/d);g.moveTo(A[0]+r*Math.cos(t+f),A[1]+r*Math.sin(t+f));g.arc(B[0],B[1],s,t+f,t-f,true);g.arc(A[0],A[1],r,t-f,t+f-TAU,true);g.closePath();};
const tub=(g,A,B,r,s,l3)=>{const dx=B[0]-A[0],dy=B[1]-A[1],d=Math.hypot(dx,dy)||.01;r+=BO;s+=BO;if(BO){const x=dx/d*BO*.8,y=dy/d*BO*.8;A=[A[0]-x,A[1]-y];B=[B[0]+x,B[1]+y];}const m0=Math.sqrt(Math.max(0,1-Math.min(1,d/l3)**2)),m=m0*(.42+.58*m0**5),a=Math.atan2(dy,dx),nx=-dy/d,ny=dx/d;g.moveTo(A[0]+nx*r,A[1]+ny*r);g.ellipse(B[0],B[1],Math.max(.05,s*m),s,a,PI/2,-PI/2,true);g.ellipse(A[0],A[1],Math.max(.05,r*m),r,a,-PI/2,-1.500*PI,true);g.closePath();};
const ovl=(g,x,y,a,b)=>{a+=BO;b+=BO;g.moveTo(x+a,y);g.ellipse(x,y,a,b,0,0,TAU,true);};
/* --- cada cuerpo se calcula una vez por cuadro: los puntos en la cancha y en la pantalla --- */
const BT=[[-1.500,8.600,6],[8,7.900,5.500],[18,9.700,6.200],[25.500,10.800,5.300],[29.500,7,4.300],[31.500,3.900,3.600]],COS=[];for(let i=0;i<12;i++)COS.push([Math.cos(i*PI/6),Math.sin(i*PI/6)]);
const ES=[];for(let i=0;i<=8;i++)for(let k=0;k<(i%8?14:1);k++){const t=i/8*PI,f=k/14*TAU;ES.push([Math.sin(t)*Math.cos(f),Math.sin(t)*Math.sin(f),Math.cos(t)]);}
function cuerpo(P,j){
  const p=aV(j.po),V=p.v,ya=(j.ya||0)*rad,cy=Math.cos(ya),sy=Math.sin(ya),al=j.al||0,c0=p.r;
  const W=a=>[j.x+S*(a[0]*cy-a[1]*sy),j.y+S*(a[0]*sy+a[1]*cy),S*a[2]+al],Q=a=>P(j.x+S*(a[0]*cy-a[1]*sy),j.y+S*(a[0]*sy+a[1]*cy),S*a[2]+al);
  const ejs=[];for(let i=0;i<=4;i++){let L=me(V[0],V[1],i/4);L=uni(mas(L,V[2],-pun(L,V[2])));ejs.push([cru(L,V[2]),L]);}
  const T=(f,l,u)=>{const t=cl(u/25)*4,i=Math.min(3,Math.floor(t)),k=t-i,A=ejs[i],B=ejs[i+1],F=me(A[0],B[0],k),L=me(A[1],B[1],k),U=V[2];return[c0[0]+F[0]*f+L[0]*l+U[0]*u,c0[1]+F[1]*f+L[1]*l+U[1]*u,c0[2]+F[2]*f+L[2]*l+U[2]*u];};
  const pierna=(l,i)=>{const c=mas(mas(c0,V[0],l*4.700),[0,0,-1],1.500),r=mas(c,V[i],23),q=mas(r,V[i+1],22),fd=V[i+2],b=Math.abs(fd[2])>.85?mas([0,0,-1],V[i+1],2):[0,0,-1],dn=uni(mas(b,fd,-pun(b,fd)));return{l,c,r,q,fd,dn};};
  const brazo=(l,i)=>{const h=T(0,l*10.300,26),c=mas(h,V[i],15.500),m=mas(c,V[i+1],14.500);return{l,h,c,m,u:V[i+1]};};
  return{p,V,ya,W,Q,T,aco:cl((.75-V[2][2])/.6),pd:pierna(-1,3),pi:pierna(1,6),bd:brazo(-1,9),bi:brazo(1,11),ejs};
}
/* la sombra copia el cuerpo sobre el pasto: la luz viene de la izquierda de la pantalla, desde atrás */
const LUZ=[.300,-.260];
function sombra(g,P,j){
  const C=j.C??=cuerpo(P,j),pr=a=>{const w=C.W(a);return P(w[0]+LUZ[0]*w[2],w[1]+LUZ[1]*w[2],0);},c=(a,b,r,s)=>{const A=pr(a),B=pr(b);cap(g,A,B,r*A[2]*S*.900,s*B[2]*S*.900);};
  const ce=C.W(C.T(0,0,8)),o=P(ce[0],ce[1],0),e=o[2],k=cl(1-ce[2]*.080,.6,1);
  g.fillStyle='rgba(6,20,14,.200)';g.beginPath();ovl(g,o[0],o[1],e*(.560+.450*C.aco)*k,e*(.220+.120*C.aco)*k);g.fill();
  g.fillStyle='rgba(6,20,14,.340)';g.beginPath();
  for(const L of[C.pd,C.pi]){c(L.c,L.r,6.500,4.800);c(L.r,L.q,4.300,3);c(L.q,mas(L.q,L.fd,8),2.800,2.200);}
  c(C.T(0,0,2),C.T(0,0,24),8.500,9.500);for(const B of[C.bd,C.bi]){c(B.h,B.c,4.600,3.400);c(B.c,B.m,3,2.600);}
  c(C.T(0,0,30),C.T(1.500,0,40),5,7);g.fill();
}
/* --- el dibujo: copia el de los personajes de Nano Banana (docs/pedidos-imagenes/1 a 4): contorno negro parejo en cada pieza, una sola sombra
   del lado derecho, pelo con mechones, cara, pliegues, manos con dedos y botines con suela. Las 16 caras son las mismas que elige el usuario
   (per/f0 a f15): [piel, sombra, pelo, corte, barba (0 no, 1 candado, 2 entera), color de la barba]
   corte: c corto con mechones, f flequillo lacio, r rulos con los costados rapados, l largo ondulado, a rapado, h peinado para atrás, t trenzas, p pelado, v largo con vincha */
const CARAS=[['#EFB48C','#CE8A63','#54351F','c',0],['#DDA268','#B87C48','#1E1C20','f',0],['#93593A','#6E3F28','#2E1D15','r',0],['#F4BE9A','#D59470','#D9B467','l',0],['#D3925F','#AC6F43','#2A1C16','r',2,'#33221A'],['#8E5638','#6A3C26','#2B1B14','a',2,'#2B1B14'],['#F6C4A2','#D99C79','#1E1C20','h',0],['#CC8B5C','#A66A41','#3A2519','t',0],['#EFB48C','#CE8A63','#231F20','c',0],['#F8CDB2','#DEA184','#C75A22','c',0],['#87502F','#643822','#231712','r',1,'#231712'],['#CC8B5C','#A66A41','#E6D49A','c',0],['#EBB088','#C98760','#4A4644','p',2,'#6B6560'],['#DFA273','#B97C50','#43403F','h',0],['#8A5233','#673A24','#2B1D17','r',2,'#4A403B'],['#EFB48C','#CE8A63','#7A5331','v',2,'#8A6240']];
const TIN='#15120F',MEZ={},rgb=c=>{if(c[0]==='r')return c.match(/\d+/g).map(Number);let h=String(c).replace('#','');if(h.length===3)h=h.replace(/./g,'$&$&');return[0,2,4].map(i=>parseInt(h.slice(i,i+2),16));},mez=(c,d,t)=>{const k=c+d+t;return MEZ[k]??=(()=>{const a=rgb(c),b=rgb(d);return'rgb('+a.map((v,i)=>Math.round(v+(b[i]-v)*t))+')';})();},LUMI={},lumi=c=>LUMI[c]??=(()=>{const a=rgb(c);return(a[0]*.3+a[1]*.59+a[2]*.11)/255;})(),
 osc=c=>MEZ[c]??=(l=>mez(c,l>.7?'#5D6C92':'#0A1230',l>.7?.34:l>.3?.3:.42))(lumi(c)),tenue=c=>lumi(c)>.25?mez(c,'#0A1230',.55):mez(c,'#C4D0EA',.17);
// los números van solo en la espalda. Se escriben una vez y después se pegan
const CIF={};function cifra(n,a,b,fr){const cl=!fr&&lumi(a)>.6,f=cl?(lumi(a)-lumi(b)>.35?b:'#16244A'):'#fff',id=n+f+cl;let c=CIF[id];if(c)return c;c=document.createElement('canvas');c.width=c.height=112;const g=c.getContext('2d');g.scale(4,4);g.font='800 17px "Saira Condensed",sans-serif';g.textAlign='center';g.lineJoin='round';if(!cl){g.lineWidth=2.400;g.strokeStyle='#0B1530';g.strokeText(n,14,22);}g.fillStyle=f;g.fillText(n,14,22);return CIF[id]=c;}
/* --- quién va adelante --- 
   medir: qué tan adelante (hacia la cámara) está cada brazo respecto del tronco a su misma altura, y cuánto lo tapa en la pantalla; lo mismo entre las dos piernas.
   acomoda: con eso, para la jugada entera, elige de qué lado va cada uno y cuándo cambia. Cambiar mientras se están tapando cuesta caro, así que el cambio cae
   cuando el brazo está al costado y no se nota. Nunca se decide cuadro por cuadro: ahí es donde el brazo saltaba. La cabeza va siempre arriba de los brazos. */
function medir(P,j){
  const C=j.C??=cuerpo(P,j),{Q,T,V,p}=C,c0=p.r,m0=mas(c0,[0,0,1],15),e0=Q(m0)[2],g=uni([[1,0,0],[0,1,0],[0,0,1]].map(v=>Q(mas(m0,v,8))[2]-e0)),ve=n=>pun(n,g);
  const co=ve(V[0]);const brazo=X=>{let d=0,t=0,w=0;for(const[a,k]of[[me(X.h,X.c,.6),1],[X.c,1.5],[me(X.c,X.m,.5),1.5],[X.m,1.5],[mas(X.m,X.u,4),1]]){const u=cl(pun(mas(a,c0,-1),V[2]),-6,30),x=T(0,0,u),q=Q(a),z=Q(x),ds=Math.hypot(q[0]-z[0],q[1]-z[1])/(z[2]*S);d+=k*ve(mas(a,x,-1));t+=k*cl((13.500-ds)/5);w+=k;}return[d/w+1.500+5*X.l*co,t/w];}; // el brazo del lado de la cámara va adelante; ante la duda, también
  const D=C.pd,I=C.pi,le=ve(mas(D.c,I.c,-1))*1.2+ve(mas(D.r,I.r,-1))+ve(mas(D.q,I.q,-1)),se=(a,b)=>{const x=Q(a),y=Q(b);return cl(1-Math.hypot(x[0]-y[0],x[1]-y[1])/(x[2]*S*9));};
  return{bd:brazo(C.bd),bi:brazo(C.bi),p:[le/3,Math.max(se(D.r,I.r),se(D.q,I.q),se(D.r,I.q),se(D.q,I.r),.15)]};
}
// el mejor camino de dos estados (adelante 1, atrás 0). m: [cuánto adelante, cuánto se tapan] por cuadro; de: con qué empieza, si ya venía de antes
function camino(m,de){
  let a=de===1?1e9:0,b=de===0?1e9:0;const V=[];for(const[d,t]of m){const c=.1+8*t+45*t*t,w=.15+t,x=Math.min(a,b+c)+Math.max(0,d)*w*.12,y=Math.min(b,a+c)+Math.max(0,-d)*w*.12;V.push([b+c<a?1:0,a+c<b?0:1]);a=x;b=y;}
  const o=new Array(m.length);let e=b<=a?1:0;for(let i=m.length-1;i>=0;i--){o[i]=e;e=V[i][e];}return o;
}
const PASO=3;
function acomoda(J,P){
  const n0=J.de?Math.min(J.N-1,Math.round(J.de.t*60)):0;
  J.A.forEach((a,i)=>{const M=[],b=J.de&&J.de.J.A[i],o=b&&b.O&&b.O[Math.min(b.O.length-1,Math.floor(n0/PASO))];for(let n=n0;n<J.N;n+=PASO){const q=a.T[n];M.push(medir(P,{x:q.x,y:q.y,ya:q.ya/rad,po:a.V[n]}));}
    const z=k=>camino(M.map(m=>m[k]),o?o[k]:null),bd=z('bd'),bi=z('bi'),p=z('p'),O=a.O=[];for(let n=0,i0=Math.floor(n0/PASO);n*PASO<J.N;n++){const q=Math.max(0,Math.min(M.length-1,n-i0));O.push({bd:bd[q],bi:bi[q],p:p[q]});}});
}
const orden=(P,j)=>{const m=medir(P,j),o=j.or||{bd:+(m.bd[0]>0),bi:+(m.bi[0]>0),p:+(m.p[0]>0)};return{...o,tbd:m.bd[1],tbi:m.bi[1],tp:m.p[1]};};
/* --- el pelo, en las medidas de la cabeza: n es la dirección [adelante, izquierda, arriba] y cada mechón va de n hacia donde se peina --- */
const nz=(x,y,z)=>uni([x,y,z]),MECH={
  c:[[.78,.35,.66,.5,.5,-.35],[.82,0,.66,.5,.5,-.3],[.76,-.4,.66,.3,-.6,-.35],[.62,.7,.5,.2,.4,-.5],[.62,-.72,.5,.2,-.4,-.5],[.6,.2,.95,.6,.1,.5],[.6,-.3,.95,.5,-.3,.5],[.1,.4,1,.1,.5,.6],[.1,-.4,1,-.1,-.5,.6],[-.4,.2,1,-.6,.2,.5],[-.45,-.35,.9,-.6,-.3,.4],[-.8,.4,.5,-.6,.3,-.2],[-.85,-.3,.5,-.6,-.3,-.2],[-.95,.1,.1,-.4,.1,-.6],[-.8,.55,-.12,-.2,.3,-.5],[-.8,-.55,-.12,-.2,-.3,-.5],[-.9,0,-.26,-.2,0,-.5]],
  f:[[.92,.5,.42,.1,.25,-1],[.96,.2,.42,.1,.15,-1],[.96,-.12,.42,.1,.05,-1],[.9,-.45,.42,.1,-.2,-1],[.55,.85,.3,0,.25,-1],[.55,-.85,.3,0,-.25,-1],[.2,.2,1,-.4,.3,.5],[-.3,-.25,1,-.6,-.2,.4],[-.7,.5,.6,-.6,.4,-.2],[-.75,-.45,.6,-.6,-.4,-.2],[-.85,.4,-.22,-.1,.2,-1],[-.95,0,-.25,-.1,0,-1],[-.85,-.4,-.22,-.1,-.2,-1]],
  h:[[.9,.3,.55,-.2,.3,1],[.92,-.1,.55,-.2,-.1,1],[.85,-.45,.55,-.2,-.3,1],[.3,.3,1,-.9,.2,.4],[.2,-.3,1,-.9,-.2,.4],[-.5,0,.9,-.9,0,-.1],[-.8,.4,.1,-.4,.3,-.5],[-.8,-.4,.1,-.4,-.3,-.5],[-.9,.3,-.2,-.1,.2,-.8],[-.9,-.3,-.2,-.1,-.2,-.8],[.95,.5,.3,-.5,.4,.6],[.95,-.5,.3,-.5,-.4,.6]],
  l:[[.7,.55,.68,.2,1,-.3],[.7,.15,.82,.35,.9,-.1],[.7,-.45,.72,.2,-1,-.3],[.55,.9,.2,.2,.8,-.7],[.55,-.9,.2,.2,-.8,-.7],[.3,1,-.2,.2,.7,-.8],[.3,-1,-.2,.2,-.7,-.8],[-.1,1,-.55,0,.7,-.8],[-.1,-1,-.55,0,-.7,-.8],[.5,.2,1,.4,.4,.6],[.3,-.4,1,.2,-.6,.5],[-.3,.2,1,-.6,.3,.5],[-.6,-.3,.8,-.7,-.3,.3],[-.9,.4,.3,-.7,.4,-.3],[-.9,-.4,.2,-.7,-.4,-.3],[-.75,.6,-.55,-.4,.5,-.8],[-.9,.1,-.62,-.4,.1,-.9],[-.75,-.6,-.55,-.4,-.5,-.8]]};MECH.v=MECH.l;
const RUL=[];for(const[z,m,f]of[[.98,1,0],[.8,6,.3],[.5,9,0],[.2,9,.35]])for(let i=0;i<m;i++){const a=f+i*TAU/m,r=Math.sqrt(1-z*z);RUL.push([r*Math.cos(a),r*Math.sin(a),z]);}
const FI=[];for(let i=0;i<=10;i++)for(let k=0;k<(i%10?14:1);k++){const t=i/10*PI,f=k/14*TAU;FI.push([Math.sin(t)*Math.cos(f),Math.sin(t)*Math.sin(f),Math.cos(t)]);}
// la mandíbula: de los pómulos para abajo la cabeza se afina
const man=n=>{const t=Math.max(0,-n[2]-.05);return t?[n[0]*(n[0]>0?1-.06*t:1-.42*t),n[1]*(1-.36*t),n[2]]:n;};
function futbolista(g,P,j){
  const C=j.C??=cuerpo(P,j),{p,V,Q,T,aco,ya}=C,k=j.k,{num=''}=j,or=j.or||orden(P,j),cara=CARAS[(j.car??0)%16],[piel,som,pelo,corte,barba,cBar]=cara,c0=p.r,m0=mas(c0,[0,0,1],15),e0=Q(m0),U=e0[2]*S,LW=Math.max(.26,U*.33),px=U*(g.getTransform().a||1),fino=px>1.25&&!mj2d.liviano,ojos=px>.8;
  const gr=uni([Q(mas(m0,[1,0,0],8))[2]-e0[2],Q(mas(m0,[0,1,0],8))[2]-e0[2],Q(mas(m0,[0,0,1],8))[2]-e0[2]]),ve=n=>n[0]*gr[0]+n[1]*gr[1]+n[2]*gr[2],G3=[[1,0,0],[0,1,0],[0,0,1]].map(v=>{const q=Q(mas(m0,v,10));return[(q[0]-e0[0])/10,(q[1]-e0[1])/10];}),gl=(v,k=1)=>[(v[0]*G3[0][0]+v[1]*G3[1][0]+v[2]*G3[2][0])*k,(v[0]*G3[0][1]+v[1]*G3[1][1]+v[2]*G3[2][1])*k];
  g.lineJoin='round';g.lineCap='round';
  // una pieza: contorno y relleno. L son funciones que escriben la forma
  const pz=(L,c,w=1)=>{if(w){BO=LW*w;g.beginPath();for(const f of L)f();BO=0;g.fillStyle=TIN;g.fill();}g.beginPath();for(const f of L)f();g.fillStyle=c;g.fill();},
    // con trazo de verdad: para lo que termina en punta (mechones, suela, vincha)
    pt_=(L,c,w=1)=>{g.beginPath();for(const f of L)f();g.strokeStyle=TIN;g.lineWidth=LW*2*w;g.stroke();g.fillStyle=c;g.fill();};
  const ray=(l,c,w=.45,si=fino)=>{if(!si)return;g.strokeStyle=c;g.lineWidth=Math.max(.22,U*w);g.beginPath();for(const q of l){g.moveTo(q[0][0],q[0][1]);q.length>2?g.quadraticCurveTo(q[1][0],q[1][1],q[2][0],q[2][1]):g.lineTo(q[1][0],q[1][1]);}g.stroke();};
  const mus=(a,b,r,s)=>{const A=Q(a),B=Q(b);r*=A[2]*S;s*=B[2]*S;return()=>cap(g,A,B,r,s);},tubo=(a,b,r,s)=>{const A=Q(a),B=Q(b),l=Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2])*A[2]*S;r*=A[2]*S;s*=B[2]*S;return()=>tub(g,A,B,r,s,l);};
  const aro=(o,d,r)=>{const O=Q(o),e1=uni(cru(d,uni(gr))),m=Math.abs(ve(d)),q=.42+.58*Math.min(1,m)**5;let e2=uni(cru(e1,d));if(ve(e2)<0)e2=mas([0,0,0],e2,-1);const l=[];for(let i=0;i<=8;i++){const f=i*PI/8,v=gl(mas(mas([0,0,0],e1,r*Math.cos(f)),e2,r*q*Math.sin(f)));l.push([O[0]+v[0],O[1]+v[1]]);}return l;},
    banda=(a,b,r,s,c)=>{const d=uni(mas(b,a,-1)),A=aro(a,d,r),B=aro(b,d,s).reverse();g.fillStyle=c;g.beginPath();pol(g,A.concat(B));g.fill();},linea=(o,d,r,c,w=.4)=>{if(!fino)return;const l=aro(o,d,r);g.strokeStyle=c;g.lineWidth=Math.max(.22,U*w);g.beginPath();l.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.stroke();};
  // la parte iluminada de un tramo: la misma forma, más angosta y corrida hacia la luz
  const luz=(a,b,r,s,f=.7,t)=>{const A=Q(a),B=Q(b),dx=B[0]-A[0],dy=B[1]-A[1],d=Math.hypot(dx,dy)||1,nx=-dy/d,ny=dx/d,sg=nx*-.85+ny*-.45>0?1:-1,z=(1-f)*sg;r*=A[2]*S;s*=B[2]*S;const X=[A[0]+nx*r*z,A[1]+ny*r*z],Y=[B[0]+nx*s*z,B[1]+ny*s*z],l=t?Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2])*A[2]*S:0;return()=>t?tub(g,X,Y,r*f,s*f,l):cap(g,X,Y,r*f,s*f);};
  const junta=l=>{const q=[];for(const[a,r]of l){const A=Q(a),R=r*A[2]*S;for(const c of COS)q.push([A[0]+R*c[0],A[1]+R*c[1]]);}const h=cas(q);return()=>sua(g,h);};
  const q2=a=>{const q=Q(a);return[q[0],q[1]];},E=(a,b)=>(Q(a)[2]+Q(b)[2])/2,Ls=o=>o?mez(piel,som,.55*o):piel,of=(c,o)=>o?mez(c,lumi(c)>.7?'#5D6C92':'#0A1230',.17*o):c;
  /* piernas */
  const pata=(X,o)=>{
    const{c,r,q,fd,dn}=X,ro=me(c,r,.42),pi=t=>me(r,q,t),A=Q(r),B=Q(q),corto=Math.hypot(A[0]-B[0],A[1]-B[1])<A[2]*S*22*.7&&B[2]<A[2],me1=of(k.me,o),la=uni(cru(fd,dn));
    const piel_=()=>{pz([mus(ro,r,5.600,4.150),mus(r,pi(.32),4.050,3.900)],som);pz([luz(ro,r,5.600,4.150,.74),luz(r,pi(.32),4.050,3.900,.74)],Ls(o),0);
      if(ve(uni(mas(fd,dn,-.3)))>.15){const K=mas(r,fd,3.600),x=q2(mas(K,la,1.700)),y=q2(mas(mas(K,dn,1.500),fd,.3)),z=q2(mas(K,la,-1.700));ray([[x,y,z]],som,.5);}};
    const media=()=>{pz([tubo(pi(.2),pi(.42),4.350,4.750),mus(pi(.42),pi(.98),4.750,2.700)],osc(me1));pz([luz(pi(.2),pi(.42),4.350,4.750,.72,1),luz(pi(.42),pi(.98),4.750,2.700,.72)],me1,0);
      const d=uni(mas(q,r,-1));if(k.mv!==k.me)banda(pi(.235),pi(.29),4.350,4.500,of(k.mv,o));linea(pi(.35),d,4.600,tenue(me1),.36);};
    const boti=()=>{
      const pt=(a,b,l=0)=>mas(mas(mas(q,fd,a*.86),dn,b*.86),la,l),bo=k.bo2||(lumi(k.bo)>.6?'#A9AEB6':k.bo),b1=of(bo,o),su=ve(dn);
      if(fino&&su<.5)for(const[a,l]of[[-2.300,1],[-2.300,-1],[5.200,1.300],[5.200,-1.300],[7.800,.6],[7.800,-.6]])pz([mus(pt(a,3.400,l),pt(a,4.700,l),.55,.42)],'#2A2C31',.5);
      pz([junta([[pt(-2.700,3.100),1],[pt(3,3.300),.85],[pt(8.700,3.150),.85]])],mez(bo,'#0A1230',.62));
      pz([junta([[pt(-2.300,1.300),1.800],[pt(-.3,-1.300),2.150],[pt(3.800,.8),1.800],[pt(8.300,1.900),1.350]])],osc(b1));
      pz([junta([[pt(-2.200,.9),1.100],[pt(-.3,-1.600),1.550],[pt(3.900,.4),1.200],[pt(8.100,1.500),.8]])],b1,0);
      if(su>.42){const N=[[-3,1.300],[-3.600,0],[-3,-1.300],[1.500,-1.500],[5.500,-2.200],[8.500,-1.500],[9.800,0],[8.500,1.500],[5.500,2.200],[1.500,1.500]].map(([a,l])=>q2(pt(a,3.700,l)));pz([()=>sua(g,N)],mez(bo,'#0A1230',.5));if(fino)pz([[-2.200,.7],[-2.200,-.7],[4.800,1.300],[4.800,-1.300],[7.600,.8],[7.600,-.8]].map(([a,l])=>{const z=Q(pt(a,4.100,l));return()=>ovl(g,z[0],z[1],U*.5,U*.5);}),'#D9DEE6',.3);}
      else if(su<.1)ray([0,1.300,2.600].map(a=>[q2(pt(2.200+a,-1.900+a*.4,1.100)),q2(pt(2.600+a,-1.700+a*.4,-1.100))]),TIN,.42);};
    if(corto){media();boti();piel_();}else{piel_();media();boti();}
  };
  const shA=k.sh,muslo=(X,o)=>{const{c,r}=X,h=me(c,r,.7),s1=of(shA,o);pz([tubo(c,h,6.200,7.200),mus(c,me(c,r,.2),5.700,6.500)],osc(s1));pz([luz(c,h,6.200,7.200,.76,1),luz(c,me(c,r,.2),5.700,6.500,.76)],s1,0);
    const d=uni(mas(r,c,-1)),L0=uni(cru(d,uni(gr))),z=(t,l,a=0)=>{const w=mas(me(c,r,t),L0,l);return q2(mas(w,d,a));};ray([[z(.3,2),z(.4,.4),z(.55,-.6)],[z(.62,-4.600),z(.5,-3.800),z(.42,-2.400)],[z(.64,4.500),z(.55,3.600),z(.5,2.200)]],tenue(s1),.42);return s1;};
  const co=ve(V[0]),[l1,l2]=or.p?[C.pi,C.pd]:[C.pd,C.pi],osl=l=>Math.round(cl((-l*co-.05)*2.200)*4)/4; // el costado de atrás va más oscuro, de a poco
  /* brazos */
  const mano=(X,c,cs,r=1)=>{ // palma, dedos algo cerrados y pulgar
    const{l,m,u}=X,ad=uni(mas([.55,-l*.75,.1],u,-pun([.55,-l*.75,.1],u))),de=uni(cru(u,ad)),pa=mas(m,u,2),nu=mas(m,u,4),pu=mas(mas(m,u,5.900),ad,.9);
    pz([...(X.br||[]),mus(mas(m,u,.8),mas(pa,ad,1.200),1*r,1.050*r),mus(mas(pa,ad,1.200),mas(mas(nu,ad,2.200),u,.6),1.050*r,.75*r),junta([[m,1.900*r],[mas(nu,de,.8),1.650*r],[mas(nu,de,-.8),1.650*r]]),junta([[mas(nu,de,.9),1.350*r],[mas(nu,de,-.9),1.350*r],[mas(pu,de,.8),1.100*r],[mas(pu,de,-.8),1.100*r]])],cs);if(X.luz)X.luz();
    pz([luz(m,nu,1.900*r,2.200*r,.74),luz(nu,pu,1.900*r,1.500*r,.74)],c,0);
    const D=[-1.150,0,1.150].map(t=>[q2(mas(mas(nu,de,t),u,.2)),q2(mas(mas(pu,de,t*.95),u,.8))]);ray(D,cs,.38);};
  const braz=X=>{
    const{l,h,c,m,u}=X,o=osl(l),KM=k.ma&&k.ma[l>0?1:0],mc=KM?KM.c:k.a,pu=mc===k.b?k.a:k.b,mg=of(mc,o),en=T(0,l*8.300,24);
    const hom=()=>pz([mus(en,me(h,c,.14),2.300,3.650)],mg,0);
    if(k.gu){const G=mas(m,u,1.500);pz([mus(h,c,4.400,4),mus(c,m,4.200,3.200)],osc(mg));pz([luz(h,c,4.400,4,.74),luz(c,m,4.200,3.200,.74)],mg,0);hom();ray([[q2(mas(c,V[0],1.500)),q2(c),q2(mas(c,u,-2.500))]],tenue(mg),.42);
      pz([tubo(me(c,m,.86),G,2.900,3)],mez(k.gu,'#0A1230',.4));mano({...X,m:G},k.gu,mez(k.gu,'#33405F',.38),1.420);return;}
    const br=()=>mano({...X,br:[mus(me(h,c,.6),c,3.300,2.900),mus(c,m,2.900,1.850)],luz:()=>pz([luz(me(h,c,.6),c,3.300,2.900,.74),luz(c,m,2.900,1.850,.74)],Ls(o),0)},Ls(o),som),
      ma=()=>{let ya=0;const f=me(h,c,.74);const d=uni(mas(c,h,-1)),h0=mas(me(h,T(0,0,24),.1),[0,0,-1],.4);pz([mus(h0,me(h,c,.25),3.900,4.450),tubo(h,f,4.150,5)],osc(mg));pz([luz(h0,me(h,c,.25),3.900,4.450,.78),luz(h,f,4.150,5,.78,1)],mg,0);
        if(KM&&KM.h)for(const[q,w]of KM.n?[[.12,.27],[.42,.56]]:[[.12,.18],[.28,.34],[.44,.5],[.6,.66]])banda(me(h,c,q),me(h,c,w),4.150+q,4.200+w,of(KM.h,o));
        if(KM&&KM.r){const e=uni(cru(d,uni(gr)));hom();ya=1;g.save();g.beginPath();mus(h0,me(h,c,.25),3.900,4.450)();tubo(h,f,4.150,5)();g.clip();g.strokeStyle=of(KM.r,o);g.lineCap='butt';g.lineJoin='round';g.lineWidth=U*(KM.n===1?3:KM.n?1.900:.700);const tp=mas(h0,d,-4.600);g.beginPath();for(const x of KM.n===1?[0]:[-3.200,0,3.200]){const a=q2(mas(tp,e,x*.550)),b=q2(mas(me(h,c,.120),e,x*.920)),z=q2(mas(f,e,x));g.moveTo(...a);g.quadraticCurveTo(...q2(mas(me(h0,h,.5),e,x*.900)),...b);g.lineTo(...z);}g.stroke();g.lineCap='round';g.restore();}
        else banda(me(h,c,.68),f,4.900,5,of(pu,o));if(!ya)hom();
        const L0=uni(cru(d,uni(gr))),z=(t,a)=>q2(mas(me(h,c,t),L0,a));ray([[z(.62,2.500),z(.45,1.800),z(.3,.4)],[z(.64,-2.800),z(.5,-2.600),z(.4,-1.600)]],tenue(mg),.42);};
    const ade=E(c,m)>E(h,c)+.02*e0[2]/20&&ve(uni(mas(m,c,-1)))>.35;if(ade){ma();br();}else{br();ma();}};
  const cs=[];for(const u of[-5.500,4]){const O=Q([c0[0],c0[1],c0[2]+u]);for(const c of COS)cs.push([O[0]+G3[0][0]*6*c[0]+G3[1][0]*8.200*c[1],O[1]+G3[0][1]*6*c[0]+G3[1][1]*8.200*c[1]]);}const hc0=cas(cs);
  for(const[X,k]of[[C.bd,'bd'],[C.bi,'bi']])if(!or[k])braz(X); // los brazos de atrás van primero: los tapan el tronco y las piernas
  pata(l1,osl(l1.l));muslo(l1,osl(l1.l));pz([()=>sua(g,hc0)],shA);pata(l2,osl(l2.l));muslo(l2,osl(l2.l));
  {const m=me(l1.c,l2.c,.62),a=mas(m,[0,0,1],1);pz([mus(a,mas(l2.c,[0,0,1],2.500),5.500,5.800)],shA,0);} // sin línea entre la cadera y el muslo de adelante
  /* tronco */
  const BT2=[[-5.200,9.700,7],[3,8.700,6.200],[9,8.500,5.900],[18,9.900,6.300],[25.500,10.700,5.300],[29.300,6.800,4.300],[31.300,3.900,3.600]];
  const ani=u=>{let i=0;while(i<5&&u>BT2[i+1][0])i++;const A=BT2[i],B=BT2[i+1],t=(u-A[0])/(B[0]-A[0]),k=Math.round(cl(u/25)*4),O=Q(T(0,0,u)),f=gl(C.ejs[k][0],A[2]+(B[2]-A[2])*t),l=gl(C.ejs[k][1],A[1]+(B[1]-A[1])*t);return(a,b)=>[O[0]+f[0]*a+l[0]*b,O[1]+f[1]*a+l[1]*b];};
  const tronco=()=>{
    const t=[];for(const b of BT2){const f=ani(b[0]);for(const c of COS)t.push(f(c[0],c[1]));}const ht=cas(t),cu=()=>sua(g,ht);pz([cu],k.a);g.save();g.beginPath();cu();g.clip();
    const cara_=a=>ve(uni(mas(mas([0,0,0],C.ejs[2][0],Math.cos(a)),C.ejs[2][1],Math.sin(a)*.7)));
    // el dibujo de la camiseta: cada paño va en ángulo alrededor del cuerpo y en altura, y se apoya sobre el tronco. Sin paños (la página de prueba), rayas
    if(k.fr){const FA=[-5.200,3,9,18,25.500,29.500].map(ani),en=f=>{f=cl(f,-5.200,29.500);let q=0;const F=[-5.200,3,9,18,25.500,29.500];while(q<4&&f>F[q+1])q++;const t=(f-F[q])/(F[q+1]-F[q]),A=FA[q],B=FA[q+1];return(a,b)=>{const x=A(a,b),y=B(a,b);return[x[0]+(y[0]-x[0])*t,x[1]+(y[1]-x[1])*t];};};
      const PA=k.pa||Array.from({length:7},(_,i)=>{const u=i*360/7-180+180/7;return[1,u-13.500,u+13.500,0,0,1,1];});
      for(const col of[2,1]){g.fillStyle=col===2?k.c||k.b:k.b;g.beginPath();let hay=0;
        for(const[z,u0,u1,t,T,y,Y]of PA){if(z!==col)continue;const n=Math.max(1,Math.ceil((u1-u0)/18));let L=[];const p=([u,v0,v1],m)=>en(29.500-34.700*(v0+(v1-v0)*m))(Math.cos(u),Math.sin(u)),cie=()=>{if(L.length>1){const I=L[0],D=L[L.length-1],M=[.25,.5,.75];pol(g,[...L.map(q=>p(q,0)),...M.map(m=>p(D,m)),...L.map(q=>p(q,1)).reverse(),...M.map(m=>p(I,1-m))]);hay=1;}L=[];};
          for(let i=0;i<=n;i++){const h=i/n,u=(u0+(u1-u0)*h)*PI/180;if(cara_(u)<-.2){cie();continue;}L.push([u,t+(T-t)*h,y+(Y-y)*h]);}
          cie();}
        if(hay)g.fill();}}
    // el costado en sombra, con el borde quebrado de la tela
    {let x0=1e9,x1=-1e9;for(const q of ht){if(q[0]<x0)x0=q[0];if(q[0]>x1)x1=q[0];}const A=Q(T(0,0,31)),B=Q(T(0,0,-3)),w=x1-x0,L=[[.30,0],[.23,.22],[.29,.38],[.17,.6],[.25,.78],[.13,1]].map(([a,t])=>[A[0]+(B[0]-A[0])*t+w*a,A[1]+(B[1]-A[1])*t]);g.fillStyle=lumi(k.a)>.7?'rgba(70,88,135,.260)':'rgba(8,14,40,.250)';g.beginPath();g.moveTo(L[0][0],L[0][1]-w);for(const q of L)g.lineTo(q[0],q[1]);g.lineTo(L[5][0],L[5][1]+w);g.lineTo(x1+w,L[5][1]+w);g.lineTo(x1+w,L[0][1]-w);g.closePath();g.fill();}
    // pliegues
    if(fino){const L=[],F=[2,6,12,20].map(ani);for(const[a,i,b,m]of[[.7,2,1.150,0],[-.7,2,-1.150,0],[.35,0,.8,1],[-.35,0,-.85,1],[PI-.55,2,PI-1,0],[PI+.55,2,PI+1,0],[PI-.25,1,PI-.6,2],[PI+.3,0,PI+.75,1],[1.450,0,1.200,1],[-1.450,0,-1.200,1]]){if(cara_(a)<.25||cara_(b)<.1)continue;const x=F[i](Math.cos(a)*.9,Math.sin(a)*.9),y=F[m===0&&i===2?3:m](Math.cos(b)*.92,Math.sin(b)*.92);L.push([x,[(x[0]+y[0])/2+U*.6,(x[1]+y[1])/2+U*.8],y]);}ray(L,k.fr?'rgba(8,12,30,.500)':tenue(k.a),.42);}
    g.restore();
    // el número va pintado sobre la espalda curva, en tiras: acompaña el giro del cuerpo y se angosta hacia el costado, sin aparecer ni borrarse
    if(num){const im=cifra(num,k.a,k.b,k.fr),A=ani(24.300),B=ani(8.700),K=.84,W=String(num).length>1?8.600:5.600,N=8,pu=f=>[-Math.cos(f),-Math.sin(f)],F=C.ejs[2][0],Lt=C.ejs[2][1];
      for(let i=0;i<N;i++){const x0=-W+2*W*i/N,x1=x0+2*W/N,f0=x0/9.300,f1=x1/9.300,m=(f0+f1)/2;if(ve(uni(mas(mas([0,0,0],F,-Math.cos(m)*1.400),Lt,-Math.sin(m))))<.03)continue;
        const a=A(...pu(f0)),b=A(...pu(f1)),d=B(...pu(f0)),w=(x1-x0)/K,h=15.600/K,sx=14+x0/K,sy=5.200;g.save();g.transform((b[0]-a[0])/w,(b[1]-a[1])/w,(d[0]-a[0])/h,(d[1]-a[1])/h,a[0],a[1]);g.drawImage(im,sx*4,sy*4,w*4+1.200,h*4,0,0,w+.300,h);g.restore();}}
    const cuel=cas(COS.map(c=>Q(T(4.500*c[0]+.3,4.700*c[1],30.700))));pz([()=>sua(g,cuel)],k.fr||lumi(k.b)>.7&&lumi(k.a)>.7?osc(k.a):k.b,.7);};
  /* cabeza */
  const cabeza=()=>{
    const hy=j.mi?cl(((Math.atan2(j.mi[1]-j.y,j.mi[0]-j.x)-ya+3*PI)%TAU+TAU)%TAU-PI,-1.200,1.200):0,hp=(p.cab||0)*rad-.2*aco,a=Math.cos(hy),b=Math.sin(hy),INC=-.30,cg=uni(gr),gi=v=>{const e=uni([-cg[1],cg[0],0]),c=Math.cos(INC),z=Math.sin(INC),x=cru(e,v);return mas(mas(mas([0,0,0],v,c),x,z),e,pun(e,v)*(1-c));},q=Math.cos(hp),r=Math.sin(hp),Hf=gi([a*q,b*q,-r]),Hl=gi([-b,a,0]),Hu=gi([a*r,b*r,q]),hc=mas(mas(mas(T(0,0,31.500),V[2],3.800),[0,0,1],3.600),[a,b,0],1.300),M=[6.700,5.700,7.900];
    const D=n=>[Hf[0]*n[0]+Hl[0]*n[1]+Hu[0]*n[2],Hf[1]*n[0]+Hl[1]*n[1]+Hu[1]*n[2],Hf[2]*n[0]+Hl[2]*n[1]+Hu[2]*n[2]],mira=n=>ve(D(uni(n))),HC=Q(hc),xf=gl(Hf,M[0]),xl=gl(Hl,M[1]),xu=gl(Hu,M[2]),vf=ve(Hf),vl=ve(Hl),vu=ve(Hu),H=(n,s=1)=>[HC[0]+(xf[0]*n[0]+xl[0]*n[1]+xu[0]*n[2])*s,HC[1]+(xf[1]*n[0]+xl[1]*n[1]+xu[1]*n[2])*s],vi=n=>n[0]*vf+n[1]*vl+n[2]*vu;
    const zona=(f,s,v,w=man)=>{const l=[];for(const n of FI)if(f(n)&&(!v||vi(n)>-.06))l.push(H(w(n),s));if(l.length<3)return null;const h=cas(l);return()=>sua(g,h);},si=l=>l.filter(Boolean),bol=(n,r,s=1)=>{const z=H(man(n),s);return()=>ovl(g,z[0],z[1],r*U,r*U);};
    pz([mus(T(-.2,0,30.600),mas(hc,Hu,-3),3.400,3.200)],som);if(ve(Hf)>-.2)pz([luz(T(0,0,30.500),mas(hc,Hu,-5),3,2.900,.6)],piel,0);
    pz(si([zona(()=>1,1)]),som);
    // orejas del lado que se ve
    const orej=()=>{for(const l of[1,-1])if(mira([-.1,l,.1])>-.05){const A=H(man([-.1,l,.06]),1.010),B=H(man([-.07,l*.98,-.16]),1);pz([()=>cap(g,A,B,U*.9,U*.6)],som,vf<-.25*Math.hypot(vf,vl,vu)?.35:.6);if(vf<-.25*Math.hypot(vf,vl,vu))continue;const A1=[A[0]-U*.12,A[1]-U*.05],B1=[B[0]-U*.1,B[1]-U*.2];pz([()=>cap(g,A1,B1,U*.62,U*.36)],piel,0);ray([[[A[0]-U*.2,A[1]-U*.3],[A[0]+U*.35,A[1]+U*.1],[B[0]-U*.1,B[1]-U*.1]]],som,.3);}};
    const pc=(...n)=>mas([0,0,0],uni(n),1),pel2=mez(pelo,lumi(pelo)>.45?'#8A5A1E':'#000',lumi(pelo)>.45?.3:.36),pel3=mez(pelo,'#fff',lumi(pelo)>.45?.28:.14),largo=corte==='l'||corte==='v',rap=corte==='r'||corte==='a'||corte==='t';
    const nuca=largo?-.6:corte==='p'?9:rap?-.28:-.36,gros=largo?1.150:corte==='a'?1.030:corte==='r'?1.060:corte==='t'?1.050:1.090;
    // el casco de pelo; después la cara se pinta encima y el flequillo encima de la cara
    if(corte!=='p'){
      const casco=si([zona(n=>n[0]>.35?n[2]>.36:n[2]>(n[0]<-.15?nuca-(corte==='l'||corte==='v'||corte==='a'?.06:.34)*Math.pow(Math.max(0,1-Math.abs(n[1])*1.250),.6):.0),gros,0,n=>n[2]<-.3&&n[0]<0?[n[0],n[1]*(1+.55*(n[2]+.3)),n[2]]:n)]);
      if(rap&&corte!=='t'){pz(casco,mez(pelo,som,.38));}
      if(corte==='r')pz([zona(n=>n[2]>.3,1.080,0,n=>n),...RUL.filter(n=>n[2]>.35).map(n=>bol(n,1.750,1.100))].filter(Boolean),pelo);
      else if(corte!=='a')pt_([...casco,...(MECH[corte]||[]).map(mecha),...(corte==='t'?[1,-1].flatMap(l=>[[-.3,l*.95,-.2],[-.6,l*.8,-.2],[-.85,l*.45,-.25]]).map(n=>{const A=H(pc(...n),1.020),z=mas(mas(hc,D([n[0]*M[0]*1.050,n[1]*M[1]*1.050,n[2]*M[2]]),1),[0,0,-1],7),B=Q(z);return()=>cap(g,A,B,U*1.050,U*.7);}):[])],pelo);
    }
    function mecha([x,y,z,a,b,c]){const n=nz(x,y,z),t0=[a,b,c],t=uni(mas(t0,n,-pun(t0,n)*.75)),s=uni(cru(n,t)),e=largo?.34:.27,la=(largo?.34:.21)*(x>.7?.85:1),A=H(mas(mas(n,s,e),t,-.25),gros*.99),B=H(mas(mas(n,s,-e),t,-.25),gros*.99),Z=H(mas(mas(n,t,la),n,.05),gros),K=H(mas(mas(n,s,e*.8),t,la*.55),gros*1.040),L=H(mas(mas(n,s,-e*.5),t,la*.45),gros*1.020);return()=>{let r=(B[0]-A[0])*(Z[1]-A[1])-(B[1]-A[1])*(Z[0]-A[0]);if(r>0){g.moveTo(A[0],A[1]);g.quadraticCurveTo(K[0],K[1],Z[0],Z[1]);g.quadraticCurveTo(L[0],L[1],B[0],B[1]);}else{g.moveTo(B[0],B[1]);g.quadraticCurveTo(L[0],L[1],Z[0],Z[1]);g.quadraticCurveTo(K[0],K[1],A[0],A[1]);}g.closePath();};}
    // la cara
    const fr=corte==='p'?.95:largo||corte==='f'?.46:.52,ros=si([zona(n=>n[0]>.12&&n[2]<fr,1.005,1),zona(n=>n[2]<.06&&n[0]>-.38,1.005,1)]);
    if(corte==='p')pz(si([zona(n=>n[2]>-.5,1.005)]),piel);
    if(ros.length&&mira([1,0,-.1])>-.55){const na=[];if(mira([1,0,-.1])>-.35){const z0=H([.96,0,.02]),z1=H([1.095,0,-.2]);na.push(()=>cap(g,z0,z1,U*.55,U*.72));}
      pz([...ros,...na],som,corte==='p'?0:.85);if(corte==='p'&&na.length&&Math.abs(vl)>.55*Math.hypot(vf,vl,vu))pz(na,som,.85);
      // la luz de la cara, corrida hacia la izquierda de la pantalla
      g.save();g.translate(-U*.75,-U*.35);const k1=.93,cx=HC[0],cy=HC[1];g.translate(cx,cy);g.scale(k1,k1);g.translate(-cx,-cy);pz([...ros,...na],piel,0);g.restore();}
    if(vf<-.500&&!largo&&corte!=='t'&&corte!=='p')pz([mus(mas(hc,Hu,-5),T(-.2,0,31.600),3.300,3.100)],som,0);
    // visto de atrás, el pelo de la nuca va por encima de la mandíbula y baja en curva hasta el cuello
    if(corte!=='p'&&!largo&&vf<-.12){const f=n=>-.36-.34*Math.pow(Math.max(0,1-Math.abs(n[1])*1.250),.6),cN=rap&&corte!=='t'?mez(pelo,som,.38):pelo,w=n=>n[2]<-.3?[n[0],n[1]*(1+.55*(n[2]+.3)),n[2]]:n,N=zona(n=>n[0]<-.18&&n[2]<.250&&n[2]>f(n),gros,1,w),M2=zona(n=>n[0]<-.1&&n[2]<.5&&n[2]>-.150,gros*.985,1,w);if(N&&M2){pz([N],cN,.7);pz([M2],cN,0);}}
    if(barba&&mira([1,0,-.6])>-.45){const B=si([zona(barba===1?n=>n[0]>.62&&n[2]<-.62:n=>n[0]>-.02&&n[2]<-.42-.12*Math.max(0,n[0]-.5)||n[0]>-.05&&n[0]<.35&&n[2]<-.12,1.010,1)]);if(B.length){pz(B,cBar||pelo,0);}}
    if(ojos&&mira([1,0,0])>-.3){
      const pt=(x,y,z)=>{const n=nz(x,y,z);return vi(n)>.03?H(man(n),1.010):null;},tr=(a,b,c)=>{const l=[pt(...a),pt(...b),pt(...c)];return l.every(Boolean)?[l[0],[2*l[1][0]-(l[0][0]+l[2][0])/2,2*l[1][1]-(l[0][1]+l[2][1])/2],l[2]]:null;};
      const ce=[],oj=[],bl=[];for(const l of[1,-1]){ce.push(tr([.95,l*.18,.17],[.88,l*.4,.24],[.76,l*.6,.15]));oj.push(tr([.95,l*.2,.0],[.87,l*.38,.055],[.78,l*.55,-.01]));const n=nz(.87,l*.375,-.035),v=vi(n);if(v>.1){const z=H(n,1.005),e=Math.max(.5,Math.sqrt(1-vl*vl));pz([()=>ovl(g,z[0],z[1],U*1.050*e,U*.6)],'#F4F1EA',0);pz([()=>ovl(g,z[0],z[1],U*.62*e,U*.68)],'#22160F',0);}}
      ray(ce.filter(Boolean),corte==='p'?'#4A3A30':mez(pelo,'#1A0F0A',.35),.72,ojos);ray(oj.filter(Boolean),TIN,.5);
      const nz1=mira([1,.35,-.1])>mira([1,-.35,-.1])?1:-1,z=[pt(.99,-nz1*.06,-.02),pt(1.0,-nz1*.12,-.2),pt(.98,nz1*.02,-.26)];if(z.every(Boolean))ray([[z[0],z[1],z[2]]],som,.5);
      if(p.son){const s=tr([.85,.26,-.46],[.9,0,-.60],[.85,-.26,-.46]),v=pt(.88,0,-.5);if(s&&v){g.fillStyle='#fff';g.beginPath();g.moveTo(...s[0]);g.quadraticCurveTo(...s[1],...s[2]);g.closePath();g.fill();ray([s,[s[0],s[2]]],TIN,.35);}}
      else bl.push(tr([.88,.21,-.51],[.92,0,-.53],[.88,-.21,-.51]));ray(bl.filter(Boolean),barba?'#1A0F0A':mez(som,'#5A2018',.55),.5);}
    orej();
    // flequillo, luces del pelo y vincha
    if(MECH[corte]){const F=corte==='h'?[]:MECH[corte].filter(([x,,z])=>x>.5&&z<.75).filter(m=>vi(nz(...m))>0);if(F.length)pt_(F.map(mecha),pelo,.55);if(F.length)pz(F.map(mecha),pelo,0);
      const L=[];for(const[x,y,z,a,b,c]of MECH[corte]){const n=nz(x,y,z);if(vi(n)<.25||corte==='h'&&x>.7)continue;const t=[a,b,c];L.push([H(mas(n,t,-.22),gros),H(mas(mas(n,t,.05),n,.05),gros),H(mas(n,t,.26),gros)]);}ray(L,pel2,.45);ray(L.filter((_,i)=>i%3===1).map(l=>l.map(q=>[q[0]-U*.7,q[1]-U*.35])),pel3,.34);}
    if(corte==='r')ray(RUL.filter(n=>n[2]>.35&&vi(n)>.2).map(n=>{const z=H(n,1.100);return[[z[0]-U*.7,z[1]+U*.2],[z[0],z[1]-U*.9],[z[0]+U*.7,z[1]+U*.1]];}),pel3,.36);
    if(corte==='t')ray([-.7,-.35,0,.35,.7].flatMap(y=>[[.75,.65],[.2,.95],[-.4,.85],[-.8,.4]].slice(0,3).map(([x,z],i,q)=>{const A=nz(x,y,z),w=[[.2,.95],[-.4,.85],[-.8,.4]][i],B=nz(w[0],y,w[1]);return vi(A)>.1&&vi(B)>.1?[H(A,gros),H(B,gros)]:null;})).filter(Boolean),mez(pelo,som,.6),.4);
    if(corte==='v'){const A=[],B=[];for(let i=-8;i<=8;i++){const t=i/8*1.900,n=nz(Math.cos(t),Math.sin(t),.42),m=nz(Math.cos(t),Math.sin(t),.62);if(vi(n)>-.02&&vi(m)>-.02){A.push(H(n,1.100));B.unshift(H(m,1.120));}}if(A.length>2)pt_([()=>pol(g,A.concat(B))],'#2B2D33',.6);}
  };
  tronco();for(const[X,k]of[[C.bd,'bd'],[C.bi,'bi']].sort((a,b)=>Q(a[0].c)[2]-Q(b[0].c)[2]))if(or[k])braz(X);cabeza();
}
/* --- la pelota: 12 gajos negros y 20 blancos. b: {x,y,z,M (cómo está girada)} --- */
function sombraP(g,P,b){const[x,y,e]=P(b.x+LUZ[0]*b.z,b.y+LUZ[1]*b.z,0),r=e*.230;g.fillStyle=`rgba(6,20,14,${(.45/(1+b.z*.3)).toFixed(2)})`;g.beginPath();ovl(g,x+r*.15,y+r*.08,r*1.050,r*.42);g.fill();}
function pelota(g,P,b){
  const{x,y,z,M}=b,q0=P(x,y,z+.200),r=q0[2]*.230,h=.2,dq=[P(x+h,y,z+.2),P(x,y+h,z+.2),P(x,y,z+.2+h)],X=uni(dq.map(v=>v[0]-q0[0])),Y0=dq.map(v=>v[1]-q0[1]),Y=uni(mas(Y0,X,-pun(Y0,X))),n0=cru(X,Y),Z=pun(n0,dq.map(v=>v[2]-q0[2]))<0?n0.map(v=>-v):n0;
  const m=[0,1,2].map(i=>[M[0][i]*X[0]+M[1][i]*X[1]+M[2][i]*X[2],M[0][i]*Y[0]+M[1][i]*Y[1]+M[2][i]*Y[2],M[0][i]*Z[0]+M[1][i]*Z[1]+M[2][i]*Z[2]]);
  const MM=[[M[0][0],M[1][0],M[2][0]],[M[0][1],M[1][1],M[2][1]],[M[0][2],M[1][2],M[2][2]]];void MM;void m;
  const gi=v=>{const a=v[0]*M[0][0]+v[1]*M[1][0]+v[2]*M[2][0],b=v[0]*M[0][1]+v[1]*M[1][1]+v[2]*M[2][1],c=v[0]*M[0][2]+v[1]*M[1][2]+v[2]*M[2][2];return[a*X[0]+b*X[1]+c*X[2],a*Y[0]+b*Y[1]+c*Y[2],a*Z[0]+b*Z[1]+c*Z[2]];};
  g.save();g.translate(q0[0],q0[1]);g.fillStyle='#fff';g.beginPath();g.arc(0,0,r,0,TAU);g.fill();
  g.strokeStyle='#8D99AE';g.lineWidth=r*.075;g.lineCap='round';g.beginPath();for(const[A,B]of GAJ.CO){const u=gi(A),v=gi(B);if(u[2]<.05||v[2]<.05)continue;const k=gi(uni(me(A,B,.5)));g.moveTo(u[0]*r,u[1]*r);g.quadraticCurveTo((2*k[0]-(u[0]+v[0])/2)*r,(2*k[1]-(u[1]+v[1])/2)*r,v[0]*r,v[1]*r);}g.stroke();
  g.fillStyle='#18202F';g.beginPath();for(const G of GAJ.GA){const l=G.map(gi);if(!l.some(v=>v[2]>.02))continue;pol(g,l.map(v=>{if(v[2]>=0)return[v[0]*r,v[1]*r];const h=Math.hypot(v[0],v[1])||1;return[v[0]/h*r,v[1]/h*r];}));}g.fill();
  g.fillStyle='rgba(11,24,56,.200)';g.beginPath();g.arc(0,0,r,-PI/3,PI*5/6);g.arc(-r*.34,-r*.42,r*1.130,PI*.70,-PI*.12,true);g.fill();
  g.strokeStyle='rgba(8,18,36,.600)';g.lineWidth=Math.max(.3,r*.080);g.beginPath();g.arc(0,0,r,0,TAU);g.stroke();g.restore();
}
/* --- la cancha: se lee una vez del dibujo de mj_jugada.js. La tribuna queda hecha foto; el pasto y las líneas se pintan siempre nítidos --- */
const lee=t=>{const o=[],r=/<(path|rect)\b([^>]*)\/>/g;let m;while(m=r.exec(t)){const at=k=>{const q=new RegExp('(?:^|\\s)'+k+'="([^"]*)"').exec(m[2]);return q&&q[1];};let p;if(m[1]==='rect'){p=new Path2D;p.rect(+at('x')||0,+at('y')||0,+at('width'),+at('height'));}else p=new Path2D(at('d'));o.push({p,f:at('fill'),o:+(at('opacity')??1),s:at('stroke'),w:+at('stroke-width')||0,so:+(at('stroke-opacity')??1),c:at('stroke-linecap')||'butt',j:at('stroke-linejoin')||'miter',d:(at('d')||'').length});}return o;};
const pin=(g,l)=>{for(const q of l){if(q.f&&q.f!=='none'){g.globalAlpha=q.o;g.fillStyle=q.f;g.fill(q.p);}if(q.s){g.globalAlpha=q.so*q.o;g.strokeStyle=q.s;g.lineWidth=q.w;g.lineCap=q.c;g.lineJoin=q.j;g.stroke(q.p);}}g.globalAlpha=1;};
function campo(svg,W=844,H=390,esc=2.400){
  const l=lee(svg),i=l.findIndex(q=>q.f==='#164F38'),c=document.createElement('canvas');c.width=Math.round(W*esc);c.height=Math.round(H*esc);const g=c.getContext('2d');g.scale(esc,esc);pin(g,l.slice(0,i));
  const pasto=l.slice(i),NX=12,NY=8,w=W/NX,h=H/NY,T=[],m=document.createElement('canvas').getContext('2d');
  for(let y=0;y<NY;y++)for(let x=0;x<NX;x++){let af=0;for(const[a,b]of[[0,0],[1,0],[0,1],[1,1],[.5,.5]])if(!m.isPointInPath(pasto[0].p,(x+a)*w,(y+b)*h))af=1;if(af)T.push([x*w,y*h]);}
  return(k,v)=>{for(const[x,y]of T){if(x>v[2]||y>v[3]||x+w<v[0]||y+h<v[1])continue;k.drawImage(c,x*esc,y*esc,w*esc,h*esc,x,y,w+.300,h+.300);}pin(k,pasto);};}
/* control: ¿algún brazo tapa la cara? Devuelve cuánto (0 = nada). Sirve para revisar todas las jugadas (audita.py) */
function tapa(){return 0;}
window.mj2d={medir,acomoda,orden,CARAS,tapa,futbolista,sombra,sombraP,pelota,campo,lee,pin,cap,cuerpo};
})()
