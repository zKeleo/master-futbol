/* Mi jugador: los futbolistas en 3D. Cada uno es un esqueleto parado en la cancha, mirando hacia un punto, y lo dibuja la misma cámara que las líneas (P).
   Así la perspectiva decide qué brazo queda adelante, si se ve la cara o la espalda y cuánto se acorta cada cosa.
   Medidas en el cuerpo: [adelante, izquierda, arriba], con 100 de alto. Las poses salen de medir fotos reales; codos y rodillas los calcula 'dobla'. */
(()=>{
const R=n=>Math.round(n*10)/10,ALTO=2.5,S=ALTO/100,rad=Math.PI/180;
const mas=(a,b,t=1)=>[a[0]+b[0]*t,a[1]+b[1]*t,a[2]+b[2]*t],men=(a,b)=>mas(a,b,-1),pun=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],lar=a=>Math.hypot(...a)||1e-6,uni=a=>{const l=lar(a);return a.map(v=>v/l);},me=(a,b,t)=>mas(a,men(b,a),t);
/* c: alto de la cadera, a: inclinación del tronco, g: giro de los hombros (+ hacia la izquierda), pd/pi: tobillo derecho e izquierdo, xd/xi: cuánto apunta el pie hacia abajo,
   md/mi: manos, ro: cuánto se abren las rodillas, ar: codos hacia afuera y arriba (brazos en alto), cu: alto de la cadera si está acostado, cab: cuánto baja la mirada */
const PO={
  corre:{c:49,a:17,g:-20,pd:[11,-3.500,9],xd:28,pi:[-36,3.500,21],xi:70,mi:[27,6,67],md:[-19,-17,60]},
  lleva:{c:46.500,a:20,g:-18,pd:[13,-4,8],xd:18,pi:[-31,4,12],xi:62,mi:[25,12,60],md:[-17,-21,60],cab:16},
  trota:{c:49.500,a:8,g:-12,pd:[7,-3.500,5],xd:6,pi:[-21,3.500,20],xi:58,mi:[17,8,65],md:[-13,-15,57]},
  marca:{c:44.500,a:24,g:14,pd:[13,-10,4],xd:0,pi:[-6,11,4.500],xi:8,mi:[2,31,52],md:[24,-28,52],ro:.5,cab:6},
  parado:{c:48.500,a:3,g:0,pd:[1,-7,4],xd:0,pi:[-1,7,4],xi:0,mi:[5,15,48],md:[5,-15,48],ro:.2},
  ataja:{c:39,a:25,g:0,pd:[3,-18,4],xd:0,pi:[3,18,4],xi:0,mi:[20,29,42],md:[20,-29,42],ro:.8,cab:0},
  festeja:{c:49,a:-4,g:0,pd:[1,-6,4],xd:0,pi:[-13,5,18],xi:50,mi:[4,23,105],md:[4,-23,105],ar:1,son:1},
  lamenta:{c:48.500,a:-3,g:0,pd:[1,-7,4],xd:0,pi:[-1,7,4],xi:0,mi:[2,6,96],md:[2,-6,96],ar:1,cab:-10,mal:1},
  llega:{c:49,a:12,g:0,pd:[11,-3.500,8],xd:24,pi:[-33,3.500,20],xi:68,mi:[25,15,75],md:[25,-15,75],son:1},
  agarra:{c:48,a:10,g:0,pd:[1,-7,4],xd:0,pi:[-1,7,4],xi:0,mi:[17,4,63],md:[17,-4,63],cab:12},
  estira:{c:48,a:3,g:0,pi:[-3,4,4],xi:55,pd:[-9,-5,17],xd:45,mi:[9,3,106],md:[8,-5,104],ar:.4,cu:9,ro:.1}};
for(const[n,o]of[['corre2','corre'],['trota2','trota'],['marca2','marca']]){const p=PO[o],q=([a,b,c])=>[a,-b,c];PO[n]={...p,g:-p.g,pd:q(p.pi),pi:q(p.pd),xd:p.xi,xi:p.xd,md:q(p.mi),mi:q(p.md)};}
const dobla=(a,b,l1,l2,polo)=>{let v=men(b,a),d=lar(v);const mx=(l1+l2)*.99;if(d>mx){v=v.map(x=>x*mx/d);d=mx;}const u=uni(v),t=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-t*t)),w=uni(mas(polo,u,-pun(polo,u)));return[mas(mas(a,u,t),w,h),mas(a,v)];};
const cas=l=>{const p=l.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]),x=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]),m=q=>{const h=[];for(const c of q){while(h.length>1&&x(h[h.length-2],h[h.length-1],c)<=0)h.pop();h.push(c);}h.pop();return h;};return m(p).concat(m(p.reverse()));};
const pol=l=>l.length<3?'':'M'+l.map(q=>R(q[0])+' '+R(q[1])).join('L')+'Z';
// el contorno pasa suave por los puntos
const sua=l=>{if(l.length<4)return pol(l);const m=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2],f=q=>R(q[0])+' '+R(q[1]);let d='M'+f(m(l[l.length-1],l[0]));l.forEach((q,i)=>{d+='Q'+f(q)+' '+f(m(q,l[(i+1)%l.length]));});return d+'Z';};
// la cabeza: con más puntos de cerca que de lejos
const esf=(a,b)=>{const l=[];for(let i=0;i<=a;i++)for(let k=0;k<(i%a?b:1);k++){const t=i/a*Math.PI,f=k/b*2*Math.PI;l.push([Math.sin(t)*Math.cos(f),Math.sin(t)*Math.sin(f),Math.cos(t)]);}return l;},ESG=esf(12,20),ESC=esf(8,13);let ES=ESG;
const BT=[[-1.500,8.600,6],[8,7.900,5.500],[18,9.700,6.200],[25.500,10.800,5.300],[29.500,7,4.300],[31.500,3.900,3.600]]; // el tronco: [alto, medio ancho, medio fondo]
let id=0;
/* La pose que se dibuja es una lista de direcciones, una por hueso (así se mezclan bien y se pueden usar movimientos grabados de personas):
   v: [cadera der→izq, hombros der→izq, espalda, muslo, pierna y pie derechos, los tres izquierdos, brazo y antebrazo derechos, los dos izquierdos], r: dónde está la cadera.
   aV pasa una pose de PO (escrita a mano) a esa lista. */
const cru=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],memo=new Map();
function aV(p){
  if(typeof p==='string'){if(!memo.has(p))memo.set(p,aV(PO[p]));return memo.get(p);}if(p.v)return p;
  const c0=[0,0,p.c],T=(f,l,u)=>{const t=p.g*rad*Math.max(0,Math.min(1,u/25)),a=p.a*rad,f1=f*Math.cos(t)-l*Math.sin(t),l1=f*Math.sin(t)+l*Math.cos(t);return[f1*Math.cos(a)+u*Math.sin(a),l1,p.c+u*Math.cos(a)-f1*Math.sin(a)];};
  const di=(a,b)=>uni(men(b,a)),v=[[0,1,0],di(T(0,-1,26),T(0,1,26)),di(T(0,0,0),T(0,0,26))];
  for(const[t,l,x]of[[p.pd,-1,p.xd],[p.pi,1,p.xi]]){const c=mas(c0,[0,l*4.700,-1.500]),[r,q]=dobla(c,t,23,22,[1,l*(p.ro||.06),0]),g=x*rad,yo=l*(.08+.27*Math.min(1,(p.ro||0)/.1));v.push(di(c,r),di(r,q),[Math.cos(g)*Math.cos(yo),Math.cos(g)*Math.sin(yo),-Math.sin(g)]);}
  for(const[t,l]of[[p.md,-1],[p.mi,1]]){const h=T(0,l*10.300,26),ar=Math.min(1,p.ar||0),[c,m]=dobla(h,t,15.500,14.500,[-.75+.6*ar,l*(.75+.25*ar),-.35+.45*(p.ar||0)]);v.push(di(h,c),di(c,m));}
  let z=p.c;if(p.cu!=null){const a=(p.rl??80)*rad;z=p.cu;v.forEach((d,i)=>{v[i]=[d[0],d[1]*Math.cos(a)+d[2]*Math.sin(a),d[2]*Math.cos(a)-d[1]*Math.sin(a)];});}
  return{v,r:[0,0,z],cab:p.cab,son:p.son,mal:p.mal,ro:p.ro};
}
function fig(P,j){
  const k=j.k,p=aV(j.po),V=p.v,aco=Math.max(0,Math.min(1,(.75-V[2][2])/.6)),{piel='#D9A27C',som='#B98160',pelo='#2A1C16',cor=0,num=''}=j,al=j.al||0;
  const ya=j.m?Math.atan2(j.m[1]-j.y,j.m[0]-j.x):(j.ya||0)*rad,cy=Math.cos(ya),sy=Math.sin(ya);
  const W=([f,l,u])=>[j.x+S*(f*cy-l*sy),j.y+S*(f*sy+l*cy),S*u+al];
  const Q=a=>P(...W(a)); // del cuerpo a la pantalla: x, y, y cuántos píxeles mide un metro ahí (más grande, más cerca)
  const c0=p.r,e0=Q(mas(c0,[0,0,15])),gr=uni([[8,0,0],[0,8,0],[0,0,8]].map(v=>Q(mas(mas(c0,[0,0,15]),v))[2]-e0[2])),ve=n=>pun(n,gr); // ve>0: esa cara mira a la cámara
  const es=q=>q[2]*S;ES=e0[2]<30?ESC:ESG;const cu=e0[2]<30?10:18;
  const ej=u=>{const t=Math.max(0,Math.min(1,u/25));let L=me(V[0],V[1],t);L=uni(mas(L,V[2],-pun(L,V[2])));return[cru(L,V[2]),L];},T=(f,l,u)=>{const[F,L]=ej(u);return mas(mas(mas(c0,F,f),L,l),V[2],u);};
  const dT=(f,l,u)=>men(T(f*10,l*10,20+u*10),T(0,0,20)).map(v=>v/10);
  const pieza=(d,c,e,o)=>({e,h:`<path d="${d}" fill="${c}"/>${o?`<path d="${d}" fill="#071022" opacity="${o}"/>`:''}`});
  // músculo entre dos puntos, y tubo de tela con las bocas redondas según se miren
  const mus=(a,b,r,s)=>{const A=Q(a),B=Q(b);r*=es(A);s*=es(B);const d=Math.hypot(B[0]-A[0],B[1]-A[1]);if(d<=Math.abs(r-s)+.05){const[C,q]=r>s?[A,r]:[B,s];return`M${R(C[0]-q)} ${R(C[1])}a${R(q)} ${R(q)} 0 1 0 ${R(2*q)} 0a${R(q)} ${R(q)} 0 1 0 ${R(-2*q)} 0Z`;}
    const t=Math.atan2(B[1]-A[1],B[0]-A[0]),f=Math.acos((r-s)/d),z=(C,q,o)=>`${R(C[0]+q*Math.cos(o))} ${R(C[1]+q*Math.sin(o))}`,rr=R(r),ss=R(s);return`M${z(A,r,t+f)}L${z(B,s,t+f)}A${ss} ${ss} 0 ${s>r?1:0} 0 ${z(B,s,t-f)}L${z(A,r,t-f)}A${rr} ${rr} 0 ${r>=s?1:0} 0 ${z(A,r,t+f)}Z`;};
  const tubo=(a,b,r,s)=>{const A=Q(a),B=Q(b),l3=lar(men(b,a))*es(A),dx=B[0]-A[0],dy=B[1]-A[1],d=Math.hypot(dx,dy)||.01,m=Math.sqrt(Math.max(0,1-Math.min(1,d/l3)**2)),an=R(Math.atan2(dy,dx)/rad),n=[-dy/d,dx/d];r*=es(A);s*=es(B);const z=(C,q)=>`${R(C[0]+n[0]*q)} ${R(C[1]+n[1]*q)}`;
    return`M${z(A,r)}L${z(B,s)}A${R(Math.max(.1,s*m))} ${R(s)} ${an} 0 0 ${z(B,-s)}L${z(A,-r)}A${R(Math.max(.1,r*m))} ${R(r)} ${an} 0 0 ${z(A,r)}Z`;};
  const bola=(a,r)=>{const A=Q(a);r*=es(A);return Array.from({length:12},(_,i)=>[A[0]+r*Math.cos(i*Math.PI/6),A[1]+r*Math.sin(i*Math.PI/6)]);};
  const junta=(...l)=>sua(cas([].concat(...l.map(([a,r])=>bola(a,r))))),E=(...l)=>l.reduce((s,a)=>s+Q(a)[2],0)/l.length;
  const po=l=>l.sort((a,b)=>a.e-b.e).map(q=>q.h).join('');
  /* piernas */
  const pierna=(l,i)=>{const c=mas(mas(c0,V[0],l*4.700),[0,0,-1.500]),r=mas(c,V[i],23),q=mas(r,V[i+1],22),fd=V[i+2],b=Math.abs(fd[2])>.85?mas([0,0,-1],V[i+1],2):[0,0,-1],dn=uni(mas(b,fd,-pun(b,fd))),pt=(a,b)=>mas(mas(q,fd,a),dn,b);return{c,r,q,pt,e:E(c,r,q)};};
  const dib=(L,o)=>{const{c,r,q,pt}=L,pl=o?som:piel,k2=me(r,q,.21);return po([
    pieza(tubo(c,me(c,r,.66),7,6.700),k.sh,E(c,me(c,r,.66)),o?.24:0),pieza(mus(me(c,r,.45),r,5.300,4),pl,E(me(c,r,.6),r)),
    {e:E(r,q),h:pieza(mus(r,me(r,q,.34),3.950,4.100),pl,0).h+pieza(tubo(k2,me(r,q,.4),4.250,4.450),k.mv,0,o?.2:0).h+pieza(tubo(me(r,q,.31),me(r,q,.42),4.350,4.500)+mus(me(r,q,.42),q,4.450,2.600),k.me,0,o?.2:0).h},
    pieza(junta([pt(-2.400,1.700),2.300],[pt(.4,-.8),2.700],[pt(4.800,2.200),2.150],[pt(8.600,2.500),1.700]),k.bo,E(q,pt(8,2))+(ve([1,0,0])>0?.01:-.01),o?.16:0)]);};
  const pd=pierna(-1,3),pi=pierna(1,6),cos=ve(V[0]),deC=Math.abs(cos)>.2&&aco<.3,[l1,l2]=(deC?cos>0:pd.e<pi.e)?[pd,pi]:[pi,pd];
  /* tronco */
  const an=(u,a)=>{let i=0;while(i<BT.length-2&&u>BT[i+1][0])i++;const[A,B]=[BT[i],BT[i+1]],t=(u-A[0])/(B[0]-A[0]),w=A[1]+(B[1]-A[1])*t,f=A[2]+(B[2]-A[2])*t;return T(f*Math.cos(a),w*Math.sin(a),u);};
  const con=(us,c=1)=>cas([].concat(...us.map(u=>Array.from({length:cu},(_,i)=>Q(an(u,i*2*Math.PI/cu)))))),CO=sua(con([-1.500,8,18,25.500,29.500,31.500])),ci='jg3'+(++id);
  let tr=`<path d="${sua(con([-1.500]).concat([]).length?cas([].concat(...[-6,2].map(u=>Array.from({length:16},(_,i)=>{const a=i*Math.PI/8;return Q(mas(c0,[6*Math.cos(a),8.500*Math.sin(a),u]));})))):[])}" fill="${k.sh}"/><path d="${CO}" fill="${k.a}"/><clipPath id="${ci}"><path d="${CO}"/></clipPath><g clip-path="url(#${ci})">`;
  if(k.fr)for(let i=0;i<10;i++){const a=(i+.5)*Math.PI/5,no=dT(Math.cos(a),Math.sin(a)*.7,0);if(ve(uni(no))<-.12)continue;const us=[-3,8,18,25.500,30],d=.17;tr+=`<path d="${pol(us.map(u=>Q(an(u,a-d))).concat(us.slice().reverse().map(u=>Q(an(u,a+d)))))}" fill="${k.b}"/>`;}
  // la sombra del costado que queda más lejos de la luz (la luz viene de la izquierda de la pantalla)
  {const v=con([-1.500,18,25.500]),x0=Math.min(...v.map(q=>q[0])),x1=Math.max(...v.map(q=>q[0])),A=Q(T(0,0,31)),B=Q(T(0,0,0)),w=(x1-x0);tr+=`<path d="M${R(A[0]+w*.2)} ${R(A[1]-9)}L${R(B[0]+w*.16)} ${R(B[1]+9)}H${R(x1+20)}V${R(A[1]-9)}Z" fill="#071022" opacity=".13"/>`;}
  // el número, pintado sobre la espalda o el pecho: se deforma con ellos
  if(num){for(const s of[-1,1]){const no=uni(dT(s,0,0));if(ve(no)<.42)continue;const u=s<0?16:18,O=Q(T(s*6,0,u)),X=Q(T(s*6,1,u)),Y=Q(T(s*6,0,u-1));let x=[X[0]-O[0],X[1]-O[1]];const y=[Y[0]-O[0],Y[1]-O[1]];if(x[0]*y[1]-x[1]*y[0]<0)x=[-x[0],-x[1]];tr+=`<g transform="matrix(${[...x,...y].map(v=>Math.round(v*1000)/1000).join(' ')} ${R(O[0])} ${R(O[1])})"><text class="jg-nu" y="6" text-anchor="middle" font-size="${s<0?17:13}" font-weight="800" fill="#fff" stroke="#0B1530" stroke-width="2.800" stroke-linejoin="round" paint-order="stroke">${num}</text></g>`;}}
  tr+='</g>';
  const ne=T(0,0,30.500),eT=E(T(0,0,16));
  tr+=`<path d="${sua(cas(Array.from({length:14},(_,i)=>Q(T(4*Math.cos(i*Math.PI/7)+.3,4.200*Math.sin(i*Math.PI/7),31)))))}" fill="${k.fr?k.a:k.b}"/>`;
  /* brazos */
  const brazo=(l,i)=>{const h=T(0,l*10.300,26),c=mas(h,V[i],15.500),m=mas(c,V[i+1],14.500);return{l,h,c,m,al:m[2]>h[2]+6&&aco<.3,e:E(h,c,m)};};
  const A=[brazo(-1,9),brazo(1,11)],osc=(deC?cos>0:A[0].e<A[1].e)?-1:1;
  const dibB=({l,h,c,m})=>{const o=l===osc&&(deC||Math.abs(A[0].e-A[1].e)>.12),pl=o?som:piel,u=uni(men(m,c)),z=o?.2:0;
    if(k.gu){const g=mas(m,u,3.500);return po([pieza(mus(h,c,5,3.900),k.a,E(h,c),z),{e:E(c,m,g),h:pieza(mus(c,m,3.900,3),k.a,0,z).h+pieza(tubo(me(c,m,.84),m,3.350,3.300),k.b,0,z).h+pieza(junta([m,2.900],[g,4],[mas(g,u,3.400),3.300],[mas(g,[.6,-l*1,.5],3.300),1.700]),k.gu,0,o?.14:0).h}]);}
    return po([{e:E(h,c),h:pieza(mus(me(h,c,.5),c,3.500,3),pl,0).h+pieza(tubo(me(h,c,.55),me(h,c,.8),4.950,5.050),k.b,0,z).h+pieza(mus(h,me(h,c,.25),4.900,4.900)+tubo(h,me(h,c,.69),4.900,5.050),k.a,0,z).h},pieza(mus(c,m,3,2.100)+mus(m,mas(m,u,2.200),2.300,2.600),pl,E(c,m))]);};
  /* cabeza: el pelo es toda la bola y la cara es la parte de adelante; se ve lo que mira a la cámara */
  const hy=j.mi?Math.max(-1.200,Math.min(1.200,((Math.atan2(j.mi[1]-j.y,j.mi[0]-j.x)-ya+3*Math.PI)%(2*Math.PI))-Math.PI)):0,hp=(p.cab||0)*rad+(-.2*aco);
  const Hf=[Math.cos(hy)*Math.cos(hp),Math.sin(hy)*Math.cos(hp),-Math.sin(hp)],Hl=[-Math.sin(hy),Math.cos(hy),0],Hu=[Math.cos(hy)*Math.sin(hp),Math.sin(hy)*Math.sin(hp),Math.cos(hp)];
  const hc=mas(mas(T(0,0,31.500),dT(0,0,1),3.800),mas([0,0,3.600],Hf,1.600/1)),D=([a,b,c])=>mas(mas(mas([0,0,0],Hf,a),Hl,b),Hu,c),H=(n,s=1)=>mas(hc,D([n[0]*7.400*s,n[1]*6.700*s,n[2]*8.800*s]));
  const zona=(eje,g,s)=>{const x=uni(eje),c=Math.cos(g*rad),l=[];for(const n of ES)if(pun(n,x)>=c-.02&&ve(uni(D(n)))>-.06)l.push(Q(H(n,s)));return l.length>2?sua(cas(l)):'';};
  const piel2=(f,s=1)=>{const l=[];for(const n of ES)if(f(n)&&ve(uni(D(n)))>-.08)l.push(Q(H(n,s)));return l.length>2?sua(cas(l)):'';};
  const mira=n=>ve(uni(D(n))),disco=(n,r,c,q=1)=>{const v=mira(n);if(v<.12)return'';const C=Q(H(n)),r2=r*es(C),h=Q(H([n[0],n[1]+.08*Math.sign(n[1]||1),n[2]])),a=Math.atan2(h[1]-C[1],h[0]-C[0])/rad;return`<ellipse cx="${R(C[0])}" cy="${R(C[1])}" rx="${R(Math.max(.3,r2*Math.max(.4,q<1?mira([1,0,0]):v)))}" ry="${R(r2*q)}" fill="${c}"/>`;};
  const oreja=l=>{if(mira([0,l,0])<-.1)return'';const C=Q(H([-.05,l*.98,-.08]));return`<ellipse cx="${R(C[0])}" cy="${R(C[1])}" rx="${R(1.500*es(C))}" ry="${R(2.200*es(C))}" fill="${som}"/>`;};
  const pelos=sua(cas(ES.filter(n=>n[2]>-.55).map(n=>Q(H([n[0],n[1],n[2]],1.090))))),nuca=sua(cas(ES.filter(n=>n[2]<.1).map(n=>Q(H(n,.96)))));
  const nariz=mira([1,0,-.1])>-.35?`<path d="${mus(H([.88,0,.02]),H([1.030,0,-.16]),1.100,1.250)}" fill="${piel}"/>`:'';
  const cabeza=`<path d="${mus(T(0,0,29),mas(hc,[0,0,-4]),3.700,3.500)}" fill="${som}"/><path d="${nuca}" fill="${som}"/><path d="${pelos}" fill="${pelo}"/><path d="${piel2(n=>n[2]<.02&&n[0]>-.5)}" fill="${piel}"/><path d="${piel2(n=>n[0]>.12&&n[2]<.56)}" fill="${piel}"/>${nariz}${cor===1?`<path d="${zona([.8,0,-.62],46,1.020)}" fill="${pelo}" opacity=".85"/>`:''}${oreja(1)}${oreja(-1)}${disco([.93,.36,.03],1.050,'#1B1512',1.150)}${disco([.93,-.36,.03],1.050,'#1B1512',1.150)}${p.son?disco([.82,0,-.56],2.100,'#fff',.5):cor===1?'':disco([.82,0,-.56],1.700,som,.28)}`;
  const arr=[{e:eT,h:tr},{e:Math.max(eT+.001,E(hc)),h:cabeza},...A.map(a=>{const d=(ve(uni(men(a.m,T(0,0,24))))+ve(uni(men(a.c,T(0,0,24)))))/2;const eH=E(hc),del=(a.al?E(a.c,a.m):E(a.h,a.c))>eH,ad=a.al?d>0:d>-.08;return{e:!ad?eT-1:del?1e6+d:Math.max(eT+.001,eH)-1e-6,h:dibB(a)};})];
  // con los brazos en alto, la cabeza queda entre los dos
  return`<g>${dib(l1,1)}${dib(l2,0)}${po(arr)}</g>`;
}
// los gajos de la pelota salen de un icosaedro: un pentágono en cada punta y las costuras en el medio de cada arista
const R2=n=>Math.round(n*100)/100,pol2=l=>'M'+l.map(q=>R2(q[0])+' '+R2(q[1])).join('L')+'Z',FI=(1+Math.sqrt(5))/2;
const giro0=([x,y,z])=>{const a=.42,b=.62,c=.2,y1=y*Math.cos(a)-z*Math.sin(a),z1=y*Math.sin(a)+z*Math.cos(a),x2=x*Math.cos(b)+z1*Math.sin(b),z2=-x*Math.sin(b)+z1*Math.cos(b);return[x2*Math.cos(c)-y1*Math.sin(c),x2*Math.sin(c)+y1*Math.cos(c),z2];};
const IC=[];for(const a of[-1,1])for(const b of[-FI,FI])IC.push([0,a,b],[a,b,0],[b,0,a]);const IV=IC.map(v=>uni(giro0(v))),GA=[],CO=[];
IV.forEach((v,i)=>{const ne=IV.filter((w,k)=>k!==i&&pun(v,w)>.4),e1=uni(men(ne[0],mas([0,0,0],v,pun(ne[0],v)))),e2=[v[1]*e1[2]-v[2]*e1[1],v[2]*e1[0]-v[0]*e1[2],v[0]*e1[1]-v[1]*e1[0]],an=w=>Math.atan2(pun(w,e2),pun(w,e1)),pv=ne.sort((a,b)=>an(a)-an(b)).map(w=>uni(me(v,w,.35))),l=[];pv.forEach((q,k)=>{const w=pv[(k+1)%5];for(let t=0;t<4;t++)l.push(uni(me(q,w,t/4)));});GA.push(l);IV.forEach((w,k)=>{if(k>i&&pun(v,w)>.4)CO.push([uni(me(v,w,.35)),uni(me(v,w,.65))]);});});
window.mj3d={GAJ:{GA,CO},fig,PO,ALTO,aV,S,uni,
  /* la pelota: 12 gajos negros y 20 blancos, como una de verdad. g: cuánto rodó (radianes), d: hacia qué lado de la pantalla rueda */
  pelota(P,x,y,z=0,s=1,g=0,d=0,sombra=1){
    const[a,b,e]=P(x,y,z+.17),r=e*.23*s,[c,q]=P(x,y,0),cg=Math.cos(g),sg=Math.sin(g),cd=Math.cos(d),sd=Math.sin(d);
    const pt=v=>[v[0]*r,v[1]*r];let gi;if(Array.isArray(g)){ // g es cómo está girada en la cancha: se pasa a los ejes de la pantalla
      const h=.200,q0=P(x,y,z+.17),dq=[[h,0,0],[0,h,0],[0,0,h]].map(v=>P(x+v[0],y+v[1],z+.17+v[2])),X=uni(dq.map(v=>v[0]-q0[0])),Y0=dq.map(v=>v[1]-q0[1]),Y=uni(mas(Y0,X,-pun(Y0,X))),n0=[X[1]*Y[2]-X[2]*Y[1],X[2]*Y[0]-X[0]*Y[2],X[0]*Y[1]-X[1]*Y[0]],Z=pun(n0,dq.map(v=>v[2]-q0[2]))<0?n0.map(v=>-v):n0;
      gi=v=>{const m=[0,1,2].map(i=>v[0]*g[0][i]+v[1]*g[1][i]+v[2]*g[2][i]);return[pun(m,X),pun(m,Y),pun(m,Z)];};}
    else gi=([X,Y,Z])=>{const u=X*cd+Y*sd,w=-X*sd+Y*cd,u2=u*cg+Z*sg,z2=-u*sg+Z*cg;return[u2*cd-w*sd,u2*sd+w*cd,z2];};
    let gj='',co='';
    for(const G of GA){const l=G.map(gi);if(Math.max(...l.map(v=>v[2]))<.02)continue;const m=l.map(v=>{if(v[2]>=0)return pt(v);const h=Math.hypot(v[0],v[1])||1;return pt([v[0]/h,v[1]/h]);});gj+=pol2(m);}
    for(const[A,B]of CO){const u=gi(A),v=gi(B);if(u[2]<.05||v[2]<.05)continue;const m=gi(uni(me(A,B,.5))),k=pt(m),U=pt(u),V=pt(v);co+=`M${R2(U[0])} ${R2(U[1])}Q${R2(2*k[0]-(U[0]+V[0])/2)} ${R2(2*k[1]-(U[1]+V[1])/2)} ${R2(V[0])} ${R2(V[1])}`;}
    const n=R2(r),w=R2(r*.62);
    return`${sombra?`<ellipse cx="${R(c+r*.2)}" cy="${R(q+r*.1)}" rx="${R(r*1.05)}" ry="${R(r*.42)}" fill="#06140E" opacity="${R2(.42/(1+z*.35))}"/>`:''}<g transform="translate(${R2(a)} ${R2(b)})"><circle r="${n}" fill="#fff"/><path d="${co}" stroke="#8D99AE" stroke-width="${R2(r*.075)}" fill="none" stroke-linecap="round"/><path d="${gj}" fill="#18202F" stroke="#18202F" stroke-width="${R2(r*.05)}" stroke-linejoin="round"/><path d="M${R2(n*.5)} ${R2(-n*.866)}A${n} ${n} 0 1 1 ${R2(-n*.866)} ${R2(n*.5)}A${R2(r*1.25)} ${R2(r*1.25)} 0 0 0 ${R2(n*.5)} ${R2(-n*.866)}Z" fill="#0B1838" opacity=".2"/><circle r="${n}" fill="none" stroke="#0B1530" stroke-opacity=".45" stroke-width="${R2(Math.max(.35,r*.07))}"/></g>`;},
  pone(P,j){const p=aV(j.po),d=p.v[2],aco=Math.max(0,Math.min(1,(.75-d[2])/.6)),ya=j.m?Math.atan2(j.m[1]-j.y,j.m[0]-j.x):(j.ya||0)*rad,f=(p.r[0]+d[0]*12)*S,l=(p.r[1]+d[1]*12)*S,[x,y,e]=P(j.x+f*Math.cos(ya)-l*Math.sin(ya),j.y+f*Math.sin(ya)+l*Math.cos(ya)),u=1-Math.min(.35,(j.al||0)*.3);return`<ellipse cx="${R(x+e*.1)}" cy="${R(y)}" rx="${R(e*u*(.72+.530*aco+(p.ro>.7?.130:0)))}" ry="${R(e*u*(.27+.130*aco))}" fill="#06140E" opacity=".38"/>${fig(P,j)}`;}};
})()
