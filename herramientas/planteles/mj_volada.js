/* La volada del golero. No hay grabaciones libres de esto: está armada con las fases y los tiempos medidos en goleros de verdad
   (Ibrahim y otros 2019 y 2020, Frontiers in Sports and Active Living; sensores inerciales, Sensors 2022, 22, 7519): paso al costado, carga, empuja la pierna de atrás,
   después la de adelante, despega en diagonal, llega a la pelota estirado, cae de costado con las piernas en alto y resbala.
   Se dan los lugares de la cadera, los pies y las manos en cada momento; las rodillas y los codos salen solos. Todo hacia la izquierda del golero; la otra es en espejo.
   mjVolada({D,Z,queda}) -> {de,X(d),P(d)}. D: metros al costado; Z: altura; queda: 1 si se la queda, 2 si la saca, 0 si no llega. d=0 es cuando las manos llegan a la pelota */
window.mjVolada=(()=>{
const{S,uni}=mj3d,rad=Math.PI/180,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mz=(a,b,t)=>a+(b-a)*t;
const mas=(a,...r)=>{const o=a.slice();for(const[v,k]of r)for(let i=0;i<3;i++)o[i]+=v[i]*k;return o;},cru=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
// curva que pasa por todos los puntos sin pasarse nunca (así un pie apoyado queda quieto)
function curva(T,Y){const n=T.length,h=[],m=[],g=[];for(let i=0;i<n-1;i++){h.push(T[i+1]-T[i]);m.push((Y[i+1]-Y[i])/h[i]);}g.push(0);for(let i=1;i<n-1;i++){if(m[i-1]*m[i]<=0)g.push(0);else{const a=2*h[i]+h[i-1],b=h[i]+2*h[i-1];g.push((a+b)/(a/m[i-1]+b/m[i]));}}g.push(0);
  return t=>{if(t<=T[0])return Y[0];if(t>=T[n-1])return Y[n-1];let i=0;while(t>T[i+1])i++;const u=(t-T[i])/h[i],v=u*u,w=v*u;return(2*w-3*v+1)*Y[i]+(w-2*v+u)*h[i]*g[i]+(3*v-2*w)*Y[i+1]+(w-v)*h[i]*g[i+1];};}
// dos huesos que llegan de a hasta b doblando hacia po
const dob=(a,b,l1,l2,po)=>{let v=b.map((x,i)=>x-a[i]),d=Math.hypot(...v)||1e-6;const mx=(l1+l2)*.995;if(d>mx){v=v.map(x=>x*mx/d);d=mx;}const u=v.map(x=>x/d),t=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-t*t)),k=po[0]*u[0]+po[1]*u[1]+po[2]*u[2],w=uni(po.map((x,i)=>x-u[i]*k)),r=u.map((x,i)=>x*t+w[i]*h);return[uni(r),uni(v.map((x,i)=>x-r[i]))];};
const marco=(a,f,r)=>{const A=a*rad,B=f*rad,Q=r*rad,U=[Math.sin(B),Math.cos(B)*Math.sin(A),Math.cos(B)*Math.cos(A)],L0=[0,Math.cos(A),-Math.sin(A)],F0=cru(L0,U);return{U,L:uni(mas([0,0,0],[L0,Math.cos(Q)],[F0,-Math.sin(Q)])),F:uni(mas([0,0,0],[F0,Math.cos(Q)],[L0,Math.sin(Q)]))};};
return function({D=2.300,Z=.600,queda=0}){
  const u=(Z+.200)/S,l=Math.max(34,D/S),k=cl((u-16)/64),Hc=mz(15,44,k),ac=Math.acos(cl((u-Hc)/58,-.080,.980))/rad,Xc=Math.max(16,l-58*Math.sin(ac*rad)),Xd=Xc-mz(7,9,k),cae=.140+.200*k,B=[7,l,u];
  const xi=Math.max(11,Xd-27),T=[-.950,-.640,-.480,-.310,-.130,0,cae,cae+.300,cae+.750];
  const x=[0,-1.500,Math.min(xi*.550,Xd*.220),Xd*.560,Xd,Xc,Xc+8+8*k,Xc+15+8*k,Xc+16+8*k],h=[41,37.500,34,33.500,mz(27,42,k),Hc,11.500,10,10],
    a=[0,-3,10,31,mz(66,46,k),ac,91,91,88],f=[27,32,30,24,13,5,0,0,2],r=[0,0,3,9,16,20,24,30,22];
  const M=T.map((_,i)=>({...marco(a[i],f[i],r[i]),H:[0,x[i],h[i]]})),de=(i,U,L,F)=>mas(M[i].H,[M[i].U,U],[M[i].L,L],[M[i].F,F]),pl=(q,y,z=3.500)=>[q,y,z],pis=(p,z)=>[p[0],p[1],Math.max(z,p[2])];
  // el pie de atrás (el derecho): queda clavado hasta que termina de empujar, y después acompaña doblado y por arriba
  const PC=[pl(0,-13),pl(0,-13),pl(0,-13),pl(-1,-12.500,4.500),de(4,-37,-14,-14),de(5,-36,-15,-17),de(6,-37,-23,-7),de(7,-38,-12,1),pis(de(8,-34,-1,9),4)];
  // el de adelante: da el paso, recibe el peso y es el último en despegar
  const PI=[pl(0,13),pl(3,14,7.500),pl(5,xi),pl(5,xi),pl(3.500,xi+.5,4.500),de(5,-44.500,0,-3),de(6,-39,-7,-9),pis(de(7,-37,-1,-3),4.500),pis(de(8,-33,1,5),4)];
  const mn=(i,U,L,F,s)=>de(i,U,L*s,F),lej=(i,s)=>pis(mas(de(i,57,0,4),[M[i].L,4.500*s]),3.500),aca=(i,s)=>pis(mas(de(i,34,0,13),[M[i].L,4.800*s]),4);
  const MA=s=>{const b=mas(B,[M[5].L,4.700*s]),q=queda===1;return[mn(0,17,23,17,s),mn(1,9,25,14,s),mn(2,7,22,15,s),mas(mn(3,25,11,24,s),[[0,1,0],6]),mas(mn(4,51,5.500,11,s),[[0,1,0],1]),b,q?mas(de(6,46,0,9),[M[6].L,4.700*s]):lej(6,s),q?aca(7,s):lej(7,s),q?aca(8,s):pis(mas(de(8,54,0,5),[M[8].L,5.500*s]),3.500)];};
  const cv=L=>[0,1,2].map(q=>curva(T,L.map(p=>p[q]))),c={x:curva(T,x),h:curva(T,h),a:curva(T,a),f:curva(T,f),r:curva(T,r),pc:cv(PC),pi:cv(PI),md:cv(MA(-1)),mi:cv(MA(1))},en=(q,d)=>q.map(g=>g(d));
  function P(d){
    const X=c.x(d),H=c.h(d),{U,L,F}=marco(c.a(d),c.f(d),c.r(d)),C=marco(c.a(d)*.930,c.f(d)*.300,c.r(d)*.700).L,hip=[0,X,H],v=[C,L,U],vu=cl((d+.330)/.300);
    [[-1,c.pc],[1,c.pi]].forEach(([s,q],n)=>{const j=mas(hip,[C,s*4.700],[[0,0,1],-1.500]),p=en(q,d),ro=mas(F,[C,s*.550*(1-vu)],[[0,0,1],.150*vu]),[m,t]=dob(j,p,23,22,ro);
      // el pie: apoyado, plano y apuntando adelante; en el aire, en punta siguiendo la pierna
      const ap=cl((7.500-p[2])/4)*(d<.050?1:0),pu=uni(mas(t,[F,.350])),pf=uni([.930,s*.360,0]);v.push(m,t,uni(pu.map((z,i)=>mz(z,pf[i],ap))));});
    [[-1,c.md],[1,c.mi]].forEach(([s,q])=>{const j=mas(hip,[U,26],[uni(mas(L,[U,-(L[0]*U[0]+L[1]*U[1]+L[2]*U[2])])),s*10.300]);v.push(...dob(j,en(q,d),15.500,14.500,mas([0,0,0],[F,-.300],[L,s*.900],[U,-.500])));});
    return{v,r:[0,0,H],cab:mz(4,-12,vu),son:0,sue:1};}
  return{de:T[0],X:d=>c.x(d)*S,P,fin:T[8]};
};
})()
