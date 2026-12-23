/* Mi jugador: el dibujo en lienzo (canvas), para que las jugadas vayan fluidas en el celular.
   Son los mismos futbolistas de mj_fig3d.js (mismas medidas y misma cámara P), pero pintados directo, sin armar dibujos web en cada cuadro.
   mj2d.futbolista(ctx,P,j) · mj2d.sombra(ctx,P,j) · mj2d.pelota(ctx,P,b) · mj2d.campo(texto svg de la cancha) */
(()=>{
const{aV,S,uni,GAJ}=mj3d,rad=Math.PI/180,PI=Math.PI,TAU=2*PI;
const mas=(a,b,t)=>[a[0]+b[0]*t,a[1]+b[1]*t,a[2]+b[2]*t],me=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t],pun=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cru=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],cl=(v,a=0,b=1)=>v<a?a:v>b?b:v;
/* --- las formas, escritas en el lienzo --- */
const cas=l=>{l.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const h=[];const x=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);for(const c of l){while(h.length>1&&x(h[h.length-2],h[h.length-1],c)<=0)h.pop();h.push(c);}const n=h.length+1;for(let i=l.length-2;i>=0;i--){const c=l[i];while(h.length>=n&&x(h[h.length-2],h[h.length-1],c)<=0)h.pop();h.push(c);}h.pop();return h;};
let BO=0;
const sua=(g,l)=>{const n=l.length;if(n<3)return;if(BO){let x=0,y=0;for(const q of l){x+=q[0]/n;y+=q[1]/n;}l=l.map(q=>{const a=q[0]-x,b=q[1]-y,d=Math.hypot(a,b)||1,k=1+BO/d;return[x+a*k,y+b*k];});}let a=l[n-1],b=l[0];g.moveTo((a[0]+b[0])/2,(a[1]+b[1])/2);for(let i=0;i<n;i++){a=l[i];b=l[(i+1)%n];g.quadraticCurveTo(a[0],a[1],(a[0]+b[0])/2,(a[1]+b[1])/2);}g.closePath();};
const pol=(g,l)=>{g.moveTo(l[0][0],l[0][1]);for(let i=1;i<l.length;i++)g.lineTo(l[i][0],l[i][1]);g.closePath();};
const cap=(g,A,B,r,s)=>{r+=BO;s+=BO;const dx=B[0]-A[0],dy=B[1]-A[1],d=Math.hypot(dx,dy);if(d<=Math.abs(r-s)+.03){const C=r>s?A:B,q=Math.max(r,s);g.moveTo(C[0]+q,C[1]);g.arc(C[0],C[1],q,0,TAU,true);g.closePath();return;}const t=Math.atan2(dy,dx),f=Math.acos((r-s)/d);g.moveTo(A[0]+r*Math.cos(t+f),A[1]+r*Math.sin(t+f));g.arc(B[0],B[1],s,t+f,t-f,true);g.arc(A[0],A[1],r,t-f,t+f-TAU,true);g.closePath();};
const tub=(g,A,B,r,s,l3)=>{const dx=B[0]-A[0],dy=B[1]-A[1],d=Math.hypot(dx,dy)||.01;r+=BO;s+=BO;const m=Math.sqrt(Math.max(0,1-Math.min(1,d/l3)**2)),a=Math.atan2(dy,dx),nx=-dy/d,ny=dx/d;g.moveTo(A[0]+nx*r,A[1]+ny*r);g.ellipse(B[0],B[1],Math.max(.05,s*m),s,a,PI/2,-PI/2,true);g.ellipse(A[0],A[1],Math.max(.05,r*m),r,a,-PI/2,-1.500*PI,true);g.closePath();};
const ovl=(g,x,y,a,b)=>{g.moveTo(x+a,y);g.ellipse(x,y,a,b,0,0,TAU);};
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
// los números de las camisetas se escriben una sola vez y después se pegan
const CIF={};function cifra(n){let c=CIF[n];if(c)return c;c=document.createElement('canvas');c.width=c.height=112;const g=c.getContext('2d');g.scale(4,4);g.font='800 17px "Saira Condensed",sans-serif';g.textAlign='center';g.lineJoin='round';g.lineWidth=2.800;g.strokeStyle='#0B1530';g.strokeText(n,14,22);g.fillStyle='#fff';g.fillText(n,14,22);return CIF[n]=c;}
function capas(C,Q,ve,ce){
  const{T,V}=C,hc=mas(mas(T(0,0,31.500),V[2],3.800),[0,0,1],3.600),eH=Q(hc)[2],at=[],me2=[],ad=[];
  for(const X of[C.bd,C.bi]){const d=(ve(uni(mas(X.m,ce,-1)))+ve(uni(mas(X.c,ce,-1))))/2,arr=X.m[2]>X.h[2]+6&&C.aco<.3,e=arr?(Q(X.c)[2]+Q(X.m)[2])/2:(Q(X.h)[2]+Q(X.c)[2])/2;(arr?d>0:d>-.08)?(e>eH?ad:me2).push([d,X]):at.push([d,X]);}
  const o=l=>l.sort((a,b)=>a[0]-b[0]).map(q=>q[1]);return[...o(at),0,...o(me2),1,...o(ad)];
}
function futbolista(g,P,j){
  const C=j.C??=cuerpo(P,j),{p,V,Q,T,aco,ya}=C,k=j.k,{piel='#D9A27C',som='#B98160',pelo='#2A1C16',cor=0,num=''}=j,c0=p.r,m0=mas(c0,[0,0,1],15),e0=Q(m0);
  const gr=uni([Q(mas(m0,[1,0,0],8))[2]-e0[2],Q(mas(m0,[0,1,0],8))[2]-e0[2],Q(mas(m0,[0,0,1],8))[2]-e0[2]]),ve=n=>n[0]*gr[0]+n[1]*gr[1]+n[2]*gr[2],G3=[[1,0,0],[0,1,0],[0,0,1]].map(v=>{const q=Q(mas(m0,v,10));return[(q[0]-e0[0])/10,(q[1]-e0[1])/10];}),gl=(v,k=1)=>[(v[0]*G3[0][0]+v[1]*G3[1][0]+v[2]*G3[2][0])*k,(v[0]*G3[0][1]+v[1]*G3[1][1]+v[2]*G3[2][1])*k],OS='rgba(7,16,34,';
  // las piezas quedan en una lista (de lejos a cerca): primero el borde oscuro de todas, después el relleno
  const L=[];const pz=(f,c,o)=>L.push([f,c,o||0]);
  const mus=(a,b,r,s)=>{const A=Q(a),B=Q(b);r*=A[2]*S;s*=B[2]*S;return()=>cap(g,A,B,r,s);},tubo=(a,b,r,s)=>{const A=Q(a),B=Q(b),l=Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2])*A[2]*S;r*=A[2]*S;s*=B[2]*S;return()=>tub(g,A,B,r,s,l);},dos=(a,b)=>()=>{a();b();};
  const junta=l=>{const q=[];for(const[a,r]of l){const A=Q(a),R=r*A[2]*S;for(const c of COS)q.push([A[0]+R*c[0],A[1]+R*c[1]]);}const h=cas(q);return()=>sua(g,h);};
  const E=(a,b)=>(Q(a)[2]+Q(b)[2])/2,orden=l=>{l.sort((a,b)=>a[0]-b[0]);for(const q of l)q[1]();};
  const mir=ve([1,0,0])>0?.01:-.01;
  const pier=(X,o)=>{const{c,r,q,fd,dn}=X,pl=o?som:piel,pt=(a,b)=>mas(mas(q,fd,a),dn,b);orden([
    [E(c,me(c,r,.66)),()=>pz(tubo(c,me(c,r,.66),7,6.700),k.sh,o?.24:0)],[E(me(c,r,.6),r),()=>pz(mus(me(c,r,.45),r,5.300,4),pl)],
    [E(r,q),()=>{pz(mus(r,me(r,q,.34),3.950,4.100),pl);pz(tubo(me(r,q,.21),me(r,q,.4),4.250,4.450),k.mv,o?.2:0);pz(dos(tubo(me(r,q,.31),me(r,q,.42),4.350,4.500),mus(me(r,q,.42),q,4.450,2.600)),k.me,o?.2:0);}],
    [E(q,pt(8,2))+mir,()=>pz(junta([[pt(-2.400,1.700),2.300],[pt(.4,-.8),2.700],[pt(4.800,2.200),2.150],[pt(8.600,2.500),1.700]]),k.bo,o?.16:0)]]);};
  const co=ve(V[0]),deC=Math.abs(co)>.2&&aco<.3,ep=X=>Q(X.c)[2]+Q(X.r)[2]+Q(X.q)[2],[l1,l2]=(deC?co>0:ep(C.pd)<ep(C.pi))?[C.pd,C.pi]:[C.pi,C.pd];
  pier(l1,1);pier(l2,0);
  /* tronco */
  const ani=u=>{let i=0;while(i<4&&u>BT[i+1][0])i++;const A=BT[i],B=BT[i+1],t=(u-A[0])/(B[0]-A[0]),k=Math.round(cl(u/25)*4),O=Q(T(0,0,u)),f=gl(C.ejs[k][0],A[2]+(B[2]-A[2])*t),l=gl(C.ejs[k][1],A[1]+(B[1]-A[1])*t);return(a,b)=>[O[0]+f[0]*a+l[0]*b,O[1]+f[1]*a+l[1]*b];};
  const tronco=()=>{
    const cs=[];for(const u of[-6,2]){const O=Q([c0[0],c0[1],c0[2]+u]);for(const c of COS)cs.push([O[0]+G3[0][0]*6*c[0]+G3[1][0]*8.500*c[1],O[1]+G3[0][1]*6*c[0]+G3[1][1]*8.500*c[1]]);}const hc=cas(cs);pz(()=>sua(g,hc),k.sh);
    const t=[];for(const b of BT){const f=ani(b[0]);for(const c of COS)t.push(f(c[0],c[1]));}const ht=cas(t);const cu=()=>sua(g,ht);pz(cu,k.a);
    L.push([null,()=>{ // lo que va pintado sobre la camiseta
      if(k.fr){const FA=[-1,8,18,25.500,29.300].map(ani);g.fillStyle=k.b;g.beginPath();for(let i=0;i<7;i++){const a=(i+.5)*TAU/7,n0=mas(mas([0,0,0],C.ejs[2][0],Math.cos(a)),C.ejs[2][1],Math.sin(a)*.7);if(ve(uni(n0))<-.12)continue;const d=.235,q=[],z=[];for(const f of FA){q.push(f(Math.cos(a-d)*.965,Math.sin(a-d)*.965));z.unshift(f(Math.cos(a+d)*.965,Math.sin(a+d)*.965));}pol(g,q.concat(z));}g.fill();}
      // el costado en sombra: la parte del tronco que queda a la derecha de una línea
      {let x0=1e9,x1=-1e9;for(const q of ht){if(q[0]<x0)x0=q[0];if(q[0]>x1)x1=q[0];}const A=Q(T(0,0,31)),B=Q(T(0,0,0)),w=x1-x0,ax=A[0]+w*.2,ay=A[1],dx=B[0]+w*.16-ax,dy=B[1]-ay,sg=dy>=0?1:-1,la=q=>((q[0]-ax)*dy-(q[1]-ay)*dx)*sg,o=[];
        for(let i=0;i<ht.length;i++){const a=ht[i],b=ht[(i+1)%ht.length],p=la(a),q=la(b);if(p>=0)o.push(a);if(p*q<0){const t=p/(p-q);o.push([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t]);}}if(o.length>2){const mx=(x0+x1)/2,my=(A[1]+B[1])/2;g.fillStyle=OS+'.150)';g.beginPath();pol(g,o.map(q=>[mx+(q[0]-mx)*.970,my+(q[1]-my)*.970]));g.fill();}}
      if(num)for(const s of[-1,1]){const F=C.ejs[3][0];if(ve(F)*s<.42)continue;const u=s<0?16:18,O=Q(T(s*6,0,u)),X=Q(T(s*6,1,u)),Y=Q(T(s*6,0,u-1));let x=[X[0]-O[0],X[1]-O[1]];const y=[Y[0]-O[0],Y[1]-O[1]];if(x[0]*y[1]-x[1]*y[0]<0)x=[-x[0],-x[1]];g.save();g.transform(x[0],x[1],y[0],y[1],O[0],O[1]);const z=s<0?1:.765;g.drawImage(cifra(num),-14*z,6-22*z,28*z,28*z);g.restore();break;}}]);
    const cuel=cas(COS.map(c=>Q(T(4*c[0]+.3,4.200*c[1],31))));pz(()=>sua(g,cuel),k.fr?k.a:k.b);};
  /* brazos */
  const eB=X=>Q(X.h)[2]+Q(X.c)[2]+Q(X.m)[2],e1=eB(C.bd),e2=eB(C.bi),osc=(deC?co>0:e1<e2)?-1:1;
  const braz=X=>{const{l,h,c,m,u}=X,o=l===osc&&(deC||Math.abs(e1-e2)>.36),pl=o?som:piel,z=o?.2:0;
    if(k.gu){const G=mas(m,u,3.500);orden([[E(h,c),()=>pz(mus(h,c,5,3.900),k.a,z)],[E(c,G),()=>{pz(mus(c,m,3.900,3),k.a,z);pz(tubo(me(c,m,.84),m,3.350,3.300),k.b,z);pz(junta([[m,2.900],[G,4],[mas(G,u,3.400),3.300],[mas(G,[.6,-l,.5],3.300),1.700]]),k.gu,o?.14:0);}]]);}
    else orden([[E(h,c),()=>{pz(mus(me(h,c,.5),c,3.500,3),pl);pz(tubo(me(h,c,.55),me(h,c,.8),4.950,5.050),k.b,z);pz(dos(mus(h,me(h,c,.25),4.900,4.900),tubo(h,me(h,c,.69),4.900,5.050)),k.a,z);}],[E(c,m),()=>pz(dos(mus(c,m,3,2.100),mus(m,mas(m,u,2.200),2.300,2.600)),pl)]]);};
  /* cabeza */
  const cabeza=()=>{
    const hy=j.mi?cl(((Math.atan2(j.mi[1]-j.y,j.mi[0]-j.x)-ya+3*PI)%TAU+TAU)%TAU-PI,-1.200,1.200):0,hp=(p.cab||0)*rad-.2*aco,a=Math.cos(hy),b=Math.sin(hy),q=Math.cos(hp),r=Math.sin(hp),Hf=[a*q,b*q,-r],Hl=[-b,a,0],Hu=[a*r,b*r,q],hc=mas(mas(mas(T(0,0,31.500),V[2],3.800),[0,0,1],3.600),Hf,1.600);
    const D=n=>[Hf[0]*n[0]+Hl[0]*n[1]+Hu[0]*n[2],Hf[1]*n[0]+Hl[1]*n[1]+Hu[1]*n[2],Hf[2]*n[0]+Hl[2]*n[1]+Hu[2]*n[2]],H=(n,s=1)=>{const x=n[0]*7.400*s,y=n[1]*6.700*s,z=n[2]*8.800*s;return[hc[0]+Hf[0]*x+Hl[0]*y+Hu[0]*z,hc[1]+Hf[1]*x+Hl[1]*y+Hu[1]*z,hc[2]+Hf[2]*x+Hl[2]*y+Hu[2]*z];},mira=n=>ve(D(uni(n)));
    const HC=Q(hc),xf=gl(Hf,7.400),xl=gl(Hl,6.700),xu=gl(Hu,8.800),vf=ve(Hf),vl=ve(Hl),vu=ve(Hu),cap3=(f,s,v)=>{const l=[];for(const n of ES)if(f(n)&&(!v||n[0]*vf+n[1]*vl+n[2]*vu>-.08))l.push([HC[0]+(xf[0]*n[0]+xl[0]*n[1]+xu[0]*n[2])*s,HC[1]+(xf[1]*n[0]+xl[1]*n[1]+xu[1]*n[2])*s]);if(l.length<3)return()=>{};const h=cas(l);return()=>sua(g,h);};
    pz(mus(T(0,0,29),mas(hc,[0,0,-1],4),3.700,3.500),som);pz(cap3(n=>n[2]<.1,.960),som);pz(cap3(n=>n[2]>-.55,1.090),pelo);pz(cap3(n=>n[2]<.02&&n[0]>-.5,1,1),piel);pz(cap3(n=>n[0]>.12&&n[2]<.56,1,1),piel);
    if(mira([1,0,-.1])>-.35)pz(mus(H([.88,0,.02]),H([1.030,0,-.16]),1.100,1.250),piel);
    L.push([null,()=>{
      if(cor===1){const x=uni([.8,0,-.62]),c=Math.cos(46*rad),f=cap3(n=>pun(n,x)>c-.02,1.020,1);g.globalAlpha=.85;g.fillStyle=pelo;g.beginPath();f();g.fill();g.globalAlpha=1;}
      for(const l of[1,-1])if(mira([0,l,0])>-.1){const c=Q(H([-.05,l*.98,-.08])),e=c[2]*S;g.fillStyle=som;g.beginPath();ovl(g,c[0],c[1],1.500*e,2.200*e);g.fill();}
      const di=(n,r,c,q,fr)=>{const v=mira(n);if(v<.12)return;const C=Q(H(n)),e=r*C[2]*S;g.fillStyle=c;g.beginPath();ovl(g,C[0],C[1],Math.max(.2,e*Math.max(.4,fr?mira([1,0,0]):v)),e*q);g.fill();};
      di([.93,.36,.03],1.050,'#1B1512',1.150);di([.93,-.36,.03],1.050,'#1B1512',1.150);if(p.son)di([.82,0,-.56],2.100,'#fff',.5,1);else if(cor!==1)di([.82,0,-.56],1.700,som,.28,1);}]);
    return hc;};
  /* orden: brazos de atrás, tronco, brazos de adelante que quedan detrás de la cabeza, cabeza, y recién ahí los que están de verdad más cerca que la cabeza */
  const ce=T(0,0,24);for(const f of capas(C,Q,ve,ce).map(q=>q===0?tronco:q===1?cabeza:()=>braz(q)))f();
  g.fillStyle='rgba(5,18,20,.600)';BO=e0[2]*.026;g.beginPath();for(const q of L)if(q[0]&&!q[3])q[0]();g.fill();BO=0;
  for(const[f,c,o]of L){if(!f){c();continue;}g.fillStyle=c;g.beginPath();f();g.fill();if(o){g.fillStyle=OS+o+')';g.fill();}}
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
function tapa(P,j){const C=cuerpo(P,j),{Q,T,V}=C,m0=mas(C.p.r,[0,0,1],15),e0=Q(m0)[2],gr=uni([[1,0,0],[0,1,0],[0,0,1]].map(v=>Q(mas(m0,v,8))[2]-e0)),ve=n=>pun(n,gr),l=capas(C,Q,ve,T(0,0,24)),hc=mas(mas(T(0,0,31.500),V[2],3.800),[0,0,1],3.600),h=Q(hc),R=7.600*h[2]*S;let p=0;for(const X of l.slice(l.indexOf(1)+1)){for(const[a,b,r]of[[X.h,X.c,4.800],[X.c,X.m,3]])for(let i=0;i<=6;i++){const q=Q(me(a,b,i/6)),d=Math.hypot(q[0]-h[0],q[1]-h[1]);p=Math.max(p,(R+r*q[2]*S-d)/R);}}return p;}
window.mj2d={tapa,futbolista,sombra,sombraP,pelota,campo,lee,pin,cap,cuerpo};
})()
