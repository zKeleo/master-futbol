/* Mi jugador: las decisiones. De la foto en que se congela una jugada real salen tres opciones, con su dificultad, y para cada una cómo sigue si sale y si no sale.
   Lo que sigue se inventa acá: a los que hacen algo se les marca a dónde van y cuándo; los demás acompañan, marcan o vuelven, sin pisarse.
   mjDecide.mira(guion,o) -> la foto con sus opciones; mjDecide.sigue(foto,i,sale) -> {g: guion entero, r: lo que pasó} */
(()=>{
const hy=Math.hypot,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mz=(a,b,t)=>a+(b-a)*t,su=v=>{v=cl(v);return v*v*(3-2*v);},sig=x=>1/(1+Math.exp(-x)),dis=(a,b)=>hy(a[0]-b[0],a[1]-b[1]),uni=(a,b)=>{const d=dis(a,b)||1e-6;return[(b[0]-a[0])/d,(b[1]-a[1])/d];},mas=(a,u,k)=>[a[0]+u[0]*k,a[1]+u[1]*k],med=(a,b,t)=>[mz(a[0],b[0],t),mz(a[1],b[1],t)];
const dado=n=>{let a=n>>>0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};};
// el recorrido real, con curva
const enR=(r,t)=>{if(t<=r[0][0])return r[0].slice(1,3);for(let i=0;i<r.length-1;i++)if(t<=r[i+1][0]){const a=r[Math.max(0,i-1)],b=r[i],c=r[i+1],d=r[Math.min(r.length-1,i+2)],h=c[0]-b[0],u=(t-b[0])/h,u2=u*u,u3=u2*u;return[1,2].map(k=>{const va=i===0?(c[k]-b[k])/h:(c[k]-a[k])/(c[0]-a[0]),vb=i+2>=r.length?0:(d[k]-b[k])/(d[0]-b[0]);return(2*u3-3*u2+1)*b[k]+(u3-2*u2+u)*h*va+(-2*u3+3*u2)*c[k]+(u3-u2)*h*vb;});}return r[r.length-1].slice(1,3);};
const veR=(r,t)=>{const a=enR(r,Math.max(0,t-.120)),b=enR(r,t+.120),h=Math.min(.240,t+.120);return[(b[0]-a[0])/h,(b[1]-a[1])/h];};
const angulo=p=>{const x=Math.max(.3,-p[0]),a=Math.atan2(p[1]+3.660,x),b=Math.atan2(p[1]-3.660,x);return Math.abs(a-b);};
// cuánto entra un remate promedio desde ahí
const xg=p=>cl(sig(-3.300+5.100*angulo(p)),.010,.750);
// cuánto corre una persona en h segundos hacia un punto, y cuánto tarda en llegar
const corrido=(a,q,h)=>{const u=uni(a.p,q),v0=cl(a.v[0]*u[0]+a.v[1]*u[1],-3,6.600),tr=(6.600-v0)/5,k=h<tr?v0*h+2.500*h*h:v0*tr+2.500*tr*tr+6.600*(h-tr);return Math.max(.050,k*.900);};
const alc=(a,q,h)=>{const d=dis(a.p,q),c=corrido(a,q,h);return d<=c?[q[0],q[1]]:mas(a.p,uni(a.p,q),c);};
const tarda=(a,q)=>{const d=dis(a.p,q);let h=.200;while(corrido(a,q,h)<d&&h<6)h+=.050;return h;};
const nomDif=p=>p>=.620?'Fácil':p>=.430?'Parejo':p>=.220?'Difícil':'Muy difícil';

function mira(g,o={}){
  const R=dado(o.semilla??Math.floor(Math.random()*1e9)),T=g.t0||1,A=g.act.map((a,i)=>({i,eq:a.eq,arq:!!a.arq,r:a.r,p:enR(a.r,T),v:veR(a.r,T)})),yo=g.act.findIndex(a=>a.yo),q=(o.yo&&o.yo.q)||{},Q=k=>q[k]??60,dif=o.dif||0,can=(cl(o.piernas??1)-.850)*1.300;
  const F={g,o,R,T,A,yo,Q,ata:g.puesto==='delantero'||g.puesto==='volante',arq:g.puesto==='golero'};
  F.gk=A.findIndex(a=>a.arq);F.mios=A.filter(a=>a.eq==='n'&&!a.arq&&a.i!==yo);F.riv=A.filter(a=>a.eq==='r'&&!a.arq);
  // los nombres: los de adelante para los que están más arriba
  const pon=(L,N,k)=>{const l=L.slice().sort((a,b)=>b.p[0]*k-a.p[0]*k),n=(N||[]).slice();l.forEach((a,i)=>{const c=n.length?n.splice(Math.min(n.length-1,Math.floor(i*n.length/l.length*.500)),1)[0]:null;a.nom=c?c.nom:'';a.num=c?c.num:null;});};
  pon(F.mios,(o.comp||[]).filter(c=>c.pos!=='ARQ').sort((a,b)=>LIN(b.pos)-LIN(a.pos)),F.ata?1:-1);pon(F.riv,(o.rivs||[]).filter(c=>c.pos!=='ARQ').sort((a,b)=>LIN(b.pos)-LIN(a.pos)),F.ata?-1:1);
  if(A[F.gk]&&F.gk!==yo){const c=((A[F.gk].eq==='n'?o.comp:o.rivs)||[]).find(c=>c.pos==='ARQ');A[F.gk].nom=c?c.nom:'';}if(yo>=0){A[yo].nom=(o.yo&&o.yo.nom)||'Vos';A[yo].num=o.yo&&o.yo.num;}
  if(g.noms)A.forEach((a,i)=>{[a.nom,a.num]=g.noms[i];});F.et=g.et||0;
  const nv=L=>L&&L.length?L.reduce((s,c)=>s+(c.nv||60),0)/L.length:62;F.nr=nv(o.rivs);
  F.pro=(k,ba,x)=>cl(sig(ba+(Q(k)-F.nr+(x||0))*.048+dif*.012+can),.050,.930);
  F.op=F.ata?opAta(F):F.arq?opArq(F):opDef(F);F.op.forEach(x=>{if(F.arq)x.gc=F.cen?.420:.550;x.dif=nomDif(x.p);x.v=Math.round(Q(x.q));});return F;
}
const LIN=p=>({ARQ:0,LD:2,LI:2,DFC:1,MCD:3,MC:4,MCO:5,ED:6,EI:6,DC:7})[p]??4;
const QN={vel:'velocidad',gam:'gambeta',rem:'remate',fis:'físico',pas:'pase',def:'defensa',ref:'reflejos',sal:'salida',jue:'juego con los pies'};
const op=(k,t,q,p,ex)=>({k,t,q,qn:ex&&ex.qn||QN[q],p,g:0,...ex});
/* --- quién la tiene al congelarse y cuándo la tiene el que decide --- */
function posee(F,i){const P=F.g.pel;for(let n=0;n<P.length;n++){const s=P[n];if(s.t1<=F.T+.010)continue;if(s.lleva===i)return{t:Math.max(s.t0,F.T),n,prim:false};if(s.lleva==null&&P[n+1]&&(P[n+1].lleva===i||P[n+1].pie===i))return{t:s.t1,n:n+1,prim:P[n+1].pie===i,z:s.a?s.a[2]||0:0};if(s.pie===i&&s.t0>=F.T-.050)return{t:s.t0,n,prim:true,z:0};}return{t:F.T,n:0,prim:false};}
const dueno=F=>{for(const s of F.g.pel){if(s.t1<=F.T+.010)continue;const i=s.lleva??s.pie;if(i!=null)return i;const n=F.g.pel[F.g.pel.indexOf(s)+1];if(n)return n.lleva??n.pie;}return null;};
const tapan=(F,a,b,L,ti=.100)=>{let m=9;for(const q of L){const d=dis(a,b),u=uni(a,b),k=cl((q.p[0]-a[0])*u[0]+(q.p[1]-a[1])*u[1],.8,d),c=mas(a,u,k),e=Math.max(0,dis(q.p,c)-k/16*3-ti);m=Math.min(m,e);}return m;};

/* ===== con la pelota ===== */
function opAta(F){
  const{A,yo,Q,T}=F,Y=A[yo],po=posee(F,yo),p=enR(Y.r,Math.max(T,po.t)),D=hy(p[0],p[1]),cab=po.prim&&po.z>1.300,L=[],gk=A[F.gk];F.po=po;F.py=p;F.cab=cab;
  const pres=Math.min(...F.riv.map(r=>dis(enR(r.r,T+.2),p))),tapado=tapan(F,p,[0,0],F.riv.filter(r=>r.p[0]>p[0]))<.700,x=xg(p)*(tapado?.750:1)*(cab?.800:1);
  // quedaste solo contra el arquero
  if(F.et&&!cab&&D<19&&angulo(p)>.300&&Math.min(...F.riv.map(r=>dis(r.p,p)))>1.300&&!tapado){const y=cl(x*.900,.030,.700),b=Math.log(y/(1-y))+.120,a=[0,p[1]>0?-2.400:2.400],w=F.mios.map(m=>({m,R:recibe(F,p,m,'pase')})).map(q=>({...q,w:xg(q.R),d:dis(p,q.m.p)})).filter(q=>q.d>4&&q.d<22&&q.w>x*1.150&&q.w>.180&&tapan(F,p,q.R,F.riv)>.600).sort((a,b)=>b.w-a.w)[0];
    L.push(op('tiro','Definir a un palo','rem',F.pro('rem',b),{ic:'tiro',c:'#FF8A80',g:1,a}),w?op('pase',w.m.nom?'Dársela a '+w.m.nom:'Dársela al compañero','pas',F.pro('pas',1),{ic:'pase',c:'#F7D259',m:w.m.i,R:w.R,g:.480}):op('tiro','Picarla por arriba','gam',F.pro('gam',b-.350),{ic:'picar',c:'#F7D259',g:1,a:[0,0],pica:1}),op('arq','Gambetear al arquero','gam',F.pro('gam',b*.500-.150),{ic:'encara',c:'#7CCBF7',r:F.gk,g:.930}));return L;}
  if(D<31){const y=x*.780,b=Math.log(y/(1-y))+(F.et?.250:.100);L.push(op('tiro',cab?'Cabecear al arco':po.prim?'Pegarle de primera':D>20?'Pegarle de afuera':Math.abs(p[1])>9?'Pegarle cruzado':'Pegarle al arco','rem',F.pro('rem',b),{ic:D>20?'afuera':'tiro',c:'#FF8A80',g:1,qn:cab?'cabezazo':'remate',a:[0,p[1]>0?-2.400:2.400]}));}
  // los compañeros
  const M=F.mios.map(m=>{const d=dis(p,m.p),ad=m.p[0]-p[0],area=m.p[0]>-15&&Math.abs(m.p[1])<14,tp=tapan(F,p,m.p,F.riv),lej=Math.abs(m.p[1]-p[1]);
    const tipo=Math.abs(p[1])>12&&p[0]>-24&&area&&d>9?'centro':lej>22&&d>26?'cambio':ad>5&&hy(...m.v)>2.200&&m.p[0]>-42?'filtra':'pase',R=recibe(F,p,m,tipo),w=xg(R)*(tipo==='centro'?.750:1);
    const ba={centro:.350,cambio:.700,filtra:.450,pase:1.450}[tipo]-Math.max(0,d-14)*.028-(tp<.700&&tipo!=='centro'&&tipo!=='cambio'?.650:0)-(po.prim?.350:0);
    return{m,tipo,d,R,w,p:F.pro('pas',ba)};}).filter(m=>m.d>4.500&&m.d<40&&Math.abs(m.m.p[1]-p[1])<33&&!(m.m.p[1]<-15&&p[1]>m.m.p[1]+14));
  const N=(m,t)=>m.nom?t+' '+m.nom:({centro:'Tirar el centro',cambio:'Cambiar de frente',filtra:'Filtrar el pase',pase:'Dársela al compañero'})[t==='Centro para'?'centro':t==='Cambiarla para'?'cambio':t==='Filtrarla para'?'filtra':'pase'];
  const oP=q=>op(q.tipo,N(q.m,{centro:'Centro para',cambio:'Cambiarla para',filtra:'Filtrarla para',pase:'Pase a'}[q.tipo]),'pas',q.p,{ic:{centro:'banda',cambio:'banda',filtra:'filtrar',pase:'pase'}[q.tipo],c:'#F7D259',m:q.m.i,R:q.R,g:q.tipo==='centro'?.300:q.w>.110?(q.tipo==='filtra'?.340:.290):0});
  const mejor=M.slice().sort((a,b)=>(b.w*1.600+b.p*.350)-(a.w*1.600+a.p*.350))[0];if(mejor)L.push(oP(mejor));
  // encarar al que tiene más cerca, adelante
  const de=F.riv.map(r=>({r,d:dis(r.p,p),ad:(r.p[0]-p[0])})).filter(q=>q.ad>-1.500&&q.d<11&&!(F.g.pas||[]).includes(q.r.i)).sort((a,b)=>a.d-b.d)[0];
  if(D<9.500&&!cab)L.push(op('tiro','Picarla por arriba','gam',F.pro('gam',Math.log(x/(1-x))-.350),{ic:'picar',c:'#7CCBF7',g:1,a:[0,0],pica:1}));
  else if(!po.prim)L.push(op(de?'encara':'pica',de?(de.r.nom?'Encarar a '+de.r.nom:'Encarar'):'Irte con la pelota',de?'gam':'vel',F.pro(de?'gam':'vel',de?.150-F.riv.filter(r=>dis(r.p,p)<7).length*.180:.900),{ic:'encara',c:'#7CCBF7',r:de?de.r.i:null,g:D<30?.300:0}));
  else if(M.length)L.push(op('para','Pararla y encarar','gam',F.pro('gam',-.050),{ic:'encara',c:'#7CCBF7',r:de?de.r.i:null,g:.290}));
  if(L.length<3){const o=M.filter(q=>q!==mejor).sort((a,b)=>b.p-a.p)[0];if(o){const k=oP(o);k.c=L.some(x=>x.c==='#FF8A80')?'#F7D259':'#FF8A80';L.push(k);}}
  if(L.length<3)L.push(op('aguanta','Aguantarla y esperar','fis',F.pro('fis',.900),{ic:'linea',c:'#FF8A80',g:0}));
  return L.slice(0,3);
}
// a dónde se le tira a un compañero: hacia el arco, donde no haya nadie encima
function recibe(F,p,m,tipo){
  const go=[-6,m.p[1]*.350],u=uni(m.p,go),L=tipo==='filtra'?7.500:tipo==='centro'?0:tipo==='cambio'?4:2.400;let mej=null;
  if(tipo==='centro'){const c=[cl(m.p[0]+2,-10.500,-5.500),cl(m.p[1]*.700,-5.500,5.500)];return[c[0],c[1],2.250];}
  for(const k of[0,-.450,.450,-.850,.850])for(const l of[L,L*.650]){const c=Math.cos(k),s=Math.sin(k),q=[cl(m.p[0]+(u[0]*c-u[1]*s)*l,-52,-3.500),cl(m.p[1]+(u[0]*s+u[1]*c)*l,-32,32)],d=Math.min(...F.riv.map(r=>dis(r.p,q))),t=tapan(F,p,q,F.riv),v=Math.min(d,4)*.500+Math.min(t,1.500)*1.200-Math.abs(k)*.500+(q[0]-m.p[0])*.080;if(!mej||v>mej[0])mej=[v,q];}
  return[...mej[1],0];
}

/* cuando dos se cruzan, el que no tiene la pelota se abre un poco: nadie atraviesa a nadie */
function aparta(F,plan,X,dt){
  const T=F.T,nT=X[0].length,cal=(i,n)=>{const t=T+(n+1)*dt;if(F.A[i].arq)return 3;for(const s of plan.pel){if(s.lleva===i&&t>s.t0-.150&&t<s.t1+.100)return 2;if(s.pie===i&&Math.abs(t-s.t0)<.300)return t<s.t0+.050?2:1;}for(const e of plan.extra||[])if(e.i===i&&t>e.t-.300&&t<e.t+2.500)return 2;return 0;},patea=(a,b,t)=>plan.pel.some(s=>(s.pie===a||s.pie===b)&&t>s.t0-.500&&t<s.t0+.700),bar=(plan.extra||[]).filter(e=>e.k==='barre'||e.k==='cae');
  for(let vu=0;vu<60;vu++){let m=null;for(let a=0;a<X.length;a++)for(let b=a+1;b<X.length;b++)for(let n=1;n<nT;n++){const t=T+(n+1)*dt,c=bar.length&&bar.some(e=>(e.i===a||e.i===b)&&t>e.t-.200&&t<e.t+1.200),mi=c?((bar.some(e=>e.i===a)||a===plan.vic)&&(bar.some(e=>e.i===b)||b===plan.vic)?.700:1.900):patea(a,b,t)?1.750:1.050,d=dis(X[a][n],X[b][n]);if(d<mi-.050&&(!m||mi-d>m.f)){const ca=cal(a,n),cb=cal(b,n);if(ca===cb&&ca)continue;m={f:mi-d,a,b,n,d,ca,cb};}}
    if(!m)return;const{a,b,n}=m,pa=X[a][n],pb=X[b][n],n1=Math.min(nT-1,n+1),n0=Math.max(0,n-1),w=[(X[b][n1][0]-X[b][n0][0])-(X[a][n1][0]-X[a][n0][0]),(X[b][n1][1]-X[b][n0][1])-(X[a][n1][1]-X[a][n0][1])],vw=hy(...w)/(2*dt);let u=m.d>.150?uni(pa,pb):null;if(!u||vw>1.500){const q=vw>.300?[-w[1]/hy(...w),w[0]/hy(...w)]:[0,1];const s=(pb[0]-pa[0])*q[0]+(pb[1]-pa[1])*q[1]>=0?1:-1;u=[q[0]*s,q[1]*s];}
    const an=vw>1.500?.450:.900,mu=(i,s)=>{for(let k=0;k<nT;k++){const e=(k-n)*dt/an,h=(k+1)*dt,g=Math.exp(-e*e)*Math.min(1,h/.500);if(g>.010)X[i][k]=mas(X[i][k],u,s*m.f*1.080*g);}};if(m.ca>m.cb)mu(b,1);else if(m.cb>m.ca)mu(a,-1);else{mu(a,-.500);mu(b,.500);}}
}
/* ===== el motor de lo que sigue ===== */
function corre(F,plan){
  const{A,T,g}=F,dt=.100,N=Math.ceil((plan.dura-T)/dt)+4,wp=plan.wp||{},S=A.map(a=>({p:a.p.slice(),v:a.v.slice(),k:0,seg:null})),r=A.map(a=>{const l=a.r.filter(q=>q[0]<T-.120).map(q=>q.slice());l.push([T,...a.p]);return l;});
  const X=A.map(()=>[]),pel=plan.pel,te=plan.ev??1e9,bola=t=>{const s=pel.find(s=>t<s.t1)||pel[pel.length-1];if(s.lleva!=null)return S[s.lleva].p;const n=pel.indexOf(s),b=pel[n-1],de=s.de||(s.pie!=null?S[s.pie].p:b&&b.a)||s.a;return med(de,s.a,cl((t-s.t0)/(s.t1-s.t0)));};
  const tiene=t=>{const s=pel.find(s=>t<s.t1)||pel[pel.length-1];return s.lleva??s.pie??null;};
  for(let n=1;n<=N;n++){const t=T+n*dt,b=bola(t),due=tiene(t),des=[];
    const eqA=F.ata?'n':'r',qui=A.filter(a=>a.eq!==(due!=null?A[due].eq:eqA)&&!a.arq&&!(wp[a.i]&&S[a.i].k<wp[a.i].length)).sort((x,y)=>dis(S[x.i].p,b)-dis(S[y.i].p,b))[0];
    A.forEach((a,i)=>{const s=S[i],W=wp[i];
      while(W&&s.k<W.length&&t>W[s.k][0]+1e-6){s.k++;s.seg=null;}
      if(W&&s.k<W.length){const w=W[s.k];if(!s.seg){const sg=W[s.k+1],ho=w[0]-(t-dt),pv=w[3]||(sg?[(sg[1]-s.p[0])/(sg[0]-t+dt),(sg[2]-s.p[1])/(sg[0]-t+dt)]:[(w[1]-s.p[0])/ho*.500,(w[2]-s.p[1])/ho*.500]);s.seg={t:t-dt,p:s.p.slice(),v:s.v.slice(),q:[w[1],w[2]],w:pv,T:ho};}
        const h=s.seg,u=cl((t-h.t)/h.T),u2=u*u,u3=u2*u,q=[0,1].map(k=>(2*u3-3*u2+1)*h.p[k]+(u3-2*u2+u)*h.T*h.v[k]+(3*u2-2*u3)*h.q[k]+(u3-u2)*h.T*h.w[k]);des[i]={fijo:q};return;}
      let d;const rv=veR(a.r,t),ca=1-su((t-te-.200)/1.300);
      if(a.arq){const o=[0,0],u=uni(o,b),D=dis(o,b),q=mas(o,u,cl(D*.085+.500,.900,3));q[0]=Math.min(q[0],-.600);d=[(q[0]-s.p[0])*1.800,(q[1]-s.p[1])*1.800];const m=hy(...d);if(m>3)d=d.map(x=>x*3/m);}
      else if(a.eq===eqA){d=[rv[0]*.850*ca,rv[1]*.850*ca];}
      else{const lej=dis(s.p,b);if(qui&&qui.i===i&&lej>(F.ata||t>te?2.200:5)&&t<te){const u=uni(s.p,mas(b,uni(b,[0,0]),1.500));const m=Math.min(6.300,1.500+lej*.700);d=[u[0]*m,u[1]*m];}else d=[rv[0]*.800*ca,rv[1]*.800*ca];if(s.p[0]>-3.500)d[0]=Math.min(d[0],-.300);}
      des[i]={v:d};});
    // que nadie se pise: se corre el que no está haciendo nada importante
    A.forEach((a,i)=>{const q=des[i];if(q.fijo)return;for(let k=0;k<A.length;k++){if(k===i)continue;const o=S[k].p,d=dis(S[i].p,o);if(d<2){const u=uni(o,S[i].p),f=(2-d)*3.600;q.v=[q.v[0]+u[0]*f,q.v[1]+u[1]*f];}}});
    A.forEach((a,i)=>{const s=S[i],q=des[i];if(q.fijo){s.v=[(q.fijo[0]-s.p[0])/dt,(q.fijo[1]-s.p[1])/dt];s.p=q.fijo;}else{let dx=q.v[0]-s.v[0],dy=q.v[1]-s.v[1];const m=hy(dx,dy),mx=6.500*dt;if(m>mx){dx*=mx/m;dy*=mx/m;}s.v=[s.v[0]+dx,s.v[1]+dy];const v=hy(...s.v);if(v>7.800)s.v=s.v.map(x=>x*7.800/v);s.p=[s.p[0]+s.v[0]*dt,s.p[1]+s.v[1]*dt];}X[i].push(s.p.slice());});
  }
  aparta(F,plan,X,dt);X.forEach((l,i)=>l.forEach((p,n)=>{if((n+1)%2===0||n===l.length-1)r[i].push([T+(n+1)*dt,...p]);}));
  const act=g.act.map((a,i)=>({...a,r:r[i]}));return{...g,act,pel,dura:plan.dura,fin:plan.fin,golero:plan.golero||null,toques:plan.toques||[],estira:[...(g.estira||[]).filter(q=>q.t<T),...(plan.estira||[])],extra:[...(g.extra||[]).filter(q=>q.t<T),...(plan.extra||[])],aparta:T,ev:plan.ev};
}
// lo que ya pasó hasta que se congela, más el tramo que está en juego
function antes(F,i,tk){const P=F.g.pel,o=[];for(const s of P){if(s.t0>=tk-.010)break;const dueñ=s.lleva;if(s.t1<=F.T+.010){o.push({...s});continue;}if(dueñ!=null){o.push({...s,t1:tk});break;}o.push({...s});if(s.pie===i&&s.t0>=F.T-.050){o.pop();break;}const q=P[P.indexOf(s)+1];if(q&&q.lleva!=null&&s.t1<tk-.010){o.push({...q,t1:tk});break;}if(s.t1>=tk-.010)break;}const u=o[o.length-1];if(u)u.t1=tk;return o;}
/* --- un remate, de quien sea --- */
function remate(F,W,i,p,tk,que,cab,pica){
  const{R,A}=F,ro=F.riv.concat(F.mios),k=F.gk,D=hy(p[0],p[1]),vel=pica?11.500:cab?15:cl(20+D*.260,21,27),u=uni([0,0],p),gd=cl(D*.085+.500,.900,W.sale?6:3),G=W.gk||mas([0,0],u,gd),pel=[],o={};G[0]=Math.min(G[0],-.500);const tG=Math.max(F.T+.250,tk-.050);if(!W.gkFijo){const l=alc(A[k],G,tG-F.T);G[0]=l[0];G[1]=l[1];}
  const llega=a=>tk+Math.max(.200,dis(p,a)/vel),en=(y,x=G[0])=>[x,y];(W.wp[k]??=[]);if(!W.gkFijo)W.wp[k].push([tG,G[0],G[1],[0,0]]);
  if(que==='tapa'){const L=A.filter(a=>a.eq!==A[i].eq&&!a.arq&&!W.wp[a.i]),c=L.map(a=>{const d=cl(((a.p[0]-p[0])*-u[0]+(a.p[1]-p[1])*-u[1]),1.900,6),q=mas(p,u,-d);return{a,q,e:dis(a.p,q)/Math.max(.350,tk-F.T+.100)};}).sort((x,y)=>x.e-y.e)[0];if(c&&c.e<4.600){const q=c.q,t=tk+dis(p,q)/vel;W.wp[c.a.i]=[[t-.020,q[0]+u[0]*-.300,q[1]+u[1]*-.300,[0,0]],[t+.600,q[0],q[1]]];const s=R()<.500?1:-1,z=[q[0]-5*u[0]*-1*.600-u[1]*s*6,q[1]+3*u[1]*.600+u[0]*s*6,0];pel.push({t0:tk,t1:t,pie:i,a:[q[0],q[1],.350],alto:0,cab},{t0:t,t1:t+1.300,a:[Math.min(z[0],-2),z[1],0],alto:.500,fr:1.500});W.toques.push({t,i:c.a.i,que:'tapa'});return{pel,fin:'tapado',t,quien:c.a.i,golero:null};}que='ataja';}
  const lad=R()<.5?1:-1;if(que==='afuera'&&p[0]>-4&&Math.abs(p[1])<=3.500)que='ataja';
  if(que==='gol'){let y=pica?mz(-1.200,1.200,R()):[-1,1].map(s=>s*mz(2.200,3.100,R())).sort((a,b)=>Math.abs(b-G[1]*1)-Math.abs(a-G[1]*1))[0];const z=pica?.500:cab?mz(.300,1.600,R()):R()<.550?mz(.150,.600,R()):mz(1,1.950,R()),a=[1.700,y,z],t1=llega(a);const tg=tk+(t1-tk)*cl((G[0]-p[0])/(a[0]-p[0])),yg=mz(p[1],y,cl((G[0]-p[0])/(a[0]-p[0])));
    pel.push({t0:tk,t1,pie:i,a,alto:pica?1.230*(t1-tk)**2+1.300:cab?0:z>.9?.300:0,cab},{t0:t1,t1:t1+.260,a:[1.450,y*.960,0]},{t0:t1+.260,t1:t1+1.200,a:[.950,y*.880,0],fr:2});return{pel,fin:'gol',t:t1,golero:{i:k,t:tg,lado:yg<G[1]?'izq':'der',alto:cl(z/2),hace:Math.abs(yg-G[1])>.600?'vuela':'nada',saca:false}};}
  if(que==='ataja'){const par=R()<.340||D>24&&R()<.500,dy=par?mz(-.450,.450,R()):lad*mz(1.350,2.150,R());let y=cl(G[1]+dy,-3.300,3.300);const x=G[0]-.100,z=par?mz(.500,1.300,R()):mz(.200,1.500,R()),a=[x-(par?.800:0),y,z],t1=llega(a),ret=par||R()<.450;pel.push({t0:tk,t1,pie:i,a,alto:0,cab});if(ret)pel.push({t0:t1,t1:t1+2.400,lleva:k});else pel.push({t0:t1,t1:t1+1.300,a:[-4.500,Math.sign(y||lad)*10,0],alto:.500,fr:1.500});return{pel,fin:'atajado',t:t1,ret,golero:{i:k,t:t1,lado:Math.abs(y-G[1])<.700?'centro':y<G[1]?'izq':'der',alto:cl(z/2),hace:par?'ataja parado':'vuela',saca:true}};}
  const ce=cl((9+p[0])/7),fil=p[0]>-4.500&&Math.abs(p[1])>3,alt=!fil&&R()<.330,y=alt?mz(-2.800,2.800,R()):(fil?Math.sign(p[1]):lad)*(mz(4.300,6,R())+ce*1.800),zl=alt?mz(2.950,3.500,R())+ce*.900:mz(.200,1.900,R()),f=Math.min(1,3.800/Math.max(1,-p[0])),z0=cab?2.300:.250,a=fil?[1.300,Math.sign(p[1])*mz(5.200,6.200,R()),mz(.300,1.500,R())]:[-p[0]*f,y+(y-p[1])*f,Math.max(.150,zl+(zl-z0)*f)],t1=llega(a);pel.push({t0:tk,t1,pie:i,a,alto:0,cab},{t0:t1,t1:t1+1.100,a:[Math.max(a[0]+2.500,6.200),a[1]*1.080,0],fr:1.500});return{pel,fin:'afuera',t:t1,alt,golero:{i:k,t:t1-.100,lado:y<G[1]?'izq':'der',alto:.400,hace:!alt&&Math.abs(y)<5?'vuela':'nada',saca:false}};
}
// el que hizo el gol corre a festejar y los compañeros van con él
function festejo(F,W,i,p,t){W.wp[i]=(W.wp[i]||[]).filter(w=>w[0]<t+.100);const{A}=F,s=p[1]>=0?1:-1,v=uni(p,[-9,s*22]),q=mas(p,v,8.500);(W.wp[i]??=[]).push([t+.250,...mas(p,v,.700)],[t+2.200,q[0],q[1]]);let n=0;A.filter(a=>a.eq===A[i].eq&&!a.arq&&a.i!==i).forEach(a=>{const an=n++*2.100+.900,z=[q[0]-1.900+Math.cos(an)*1.500-1.200,q[1]-s*1.400+Math.sin(an)*1.700],W0=W.wp[a.i]||[],l=W0.length?W0[W0.length-1]:[F.T,...a.p],d=dis([l[1],l[2]],z),h=Math.max(.8,t+2.300-Math.max(l[0],t));const k=Math.min(1,6.200*h/d);(W.wp[a.i]??=[]).push([Math.max(l[0]+.300,t+2.350),...med([l[1],l[2]],z,k)]);});}
const ultimo=(l,f)=>{for(let i=l.length-1;i>=0;i--)if(f(l[i]))return i;return -1;};
const nuevo=()=>({wp:{},toques:[],estira:[],extra:[]});
const des=(F,W,t)=>W; // (lugar para ajustes)
// después de recibir o de quedar libre: control y remate, o sigue
function define(F,W,i,q,t,xw,pel,cont){
  const{R}=F,tk=t+(cont??.800),D=hy(q[0],q[1]),u=uni(q,[0,0]),p=mas(q,u,Math.min(3,D*.180));(W.wp[i]??=[]).push([tk,p[0],p[1],[u[0]*3.500,u[1]*3.500]],[tk+.500,...mas(p,u,1.100)]);pel.push({t0:t,t1:tk,lleva:i});
  const que=R()<xw?'gol':R()<.620?'ataja':R()<.700?'afuera':'tapa',m=remate(F,W,i,p,tk,que);pel.push(...m.pel);if(m.fin==='gol')festejo(F,W,i,p,m.t);return{...m,tk,p};
}
const patea=(F,W,i,tk,dir,v0=3.300)=>{const a=F.A[i],T=F.T,h=tk-T,u=uni(a.p,dir),v=hy(...a.v)>.5?a.v:[u[0]*2,u[1]*2],m=[v[0]*.450+u[0]*v0*.600,v[1]*.450+u[1]*v0*.600],p=[a.p[0]+m[0]*h,a.p[1]+m[1]*h];(W.wp[i]??=[]).push([tk,p[0],p[1],[u[0]*3.400,u[1]*3.400]],[tk+.450,...mas(p,u,1)]);return p;};
const N=a=>a&&a.nom?a.nom:'';
const cierre=(F,W,pel,o)=>corre(F,{...W,pel,...o});
const RES=(F,i,sale,x)=>({op:i,sale,gol:0,autor:null,asist:null,tarjeta:null,pier:-3,...x});

/* ===== lo que sigue, con la pelota ===== */
function sigueAta(F,i,sale){
  const o=F.op[i],{A,T,yo,R}=F,W=nuevo(),Y=A[yo],po=F.po,pr=po.prim,tk=pr?po.t:Math.max(T+.640,po.t+.580),pel=antes(F,yo,tk);let p;
  const fija=()=>{if(pr){p=F.py;const u=uni(p,o.a||[0,0]);W.wp[yo]=[[tk,p[0],p[1],[u[0]*2,u[1]*2]],[tk+.450,...mas(p,u,.700)]];}else p=patea(F,W,yo,tk,o.a||[0,0]);return p;};
  if(o.k==='tiro'){fija();const x=R(),que=sale?'gol':x<.520?'ataja':x<.830?'afuera':'tapa',m=remate(F,W,yo,p,tk,que,F.cab?1:0,o.pica);pel.push(...m.pel);if(sale)festejo(F,W,yo,p,m.t);
    const g=cierre(F,W,pel,{dura:m.t+(sale?2.600:1.900),ev:m.t,fin:m.fin,golero:m.golero}),k=N(A[F.gk]);
    return{g,r:RES(F,i,sale,sale?{gol:1,autor:'yo',tit:`¡Gol de ${Y.nom}!`,tx:o.pica?'La picaste por arriba del arquero':F.et?'Definiste como los grandes':F.cab?'De cabeza, imposible para el arquero':hy(...p)>20?'Un golazo de afuera del área':'Definiste como los grandes',ic:'gol',nota:1.400,tec:4,hin:7}:m.fin==='atajado'?{tit:k?'La sacó '+k:'La sacó el arquero',tx:m.ret?'Se la quedó en las manos':'Pegó bien, pero llegó',ic:'mal',nota:-.050,tec:0,hin:1}:m.fin==='tapado'?{tit:'Te la taparon',tx:`${N(A[m.quien])||'El defensa'} puso el cuerpo`,ic:'mal',nota:-.150,tec:-1,hin:-1}:{tit:m.alt?'Por arriba':'Se fue afuera',tx:m.alt?'La mandaste a la tribuna':'Pasó cerca del palo',ic:'afuera',nota:-.200,tec:-1,hin:-1})};}
  if(['pase','filtra','cambio','centro'].includes(o.k)){
    const M=A[o.m],Rr=o.R,air=o.k==='centro'||o.k==='cambio';o.a=[Rr[0],Rr[1]];fija();const d=dis(p,Rr),tp=tapan(F,p,Rr,F.riv),alza=air||tp<.700&&d>13,v=alza?cl(9.500+d*.270,12,19):cl(9.500+d*.300,10.500,19),t1=tk+Math.max(alza?.950:.350,d/v),h=alza?1.230*(t1-tk)**2:0,zc=o.k==='centro'?2.150:0;
    if(sale){const l=dis(M.p,Rr),q=alc(M,Rr,t1-T),u=uni(M.p,q);
      // te la devuelve: la pared
      if(F.enc&&o.k!=='centro'&&o.k!=='cambio'&&F.et<2&&hy(p[0],p[1])<42&&R()<.550){const t2=t1+.420,go=uni(p,[-7,p[1]*.300]);let S=null;for(const l of[9,7,5.500])for(const k of[0,-.500,.500]){const c=Math.cos(k),s=Math.sin(k),z=[Math.min(-6,p[0]+(go[0]*c-go[1]*s)*l),cl(p[1]+(go[0]*s+go[1]*c)*l,-31,31)],d3=dis(q,z),t3=Math.max(t2+Math.max(.450,d3/12.500),tk+.100+tarda({p,v:[u[0]*2.500,u[1]*2.500]},z)),li=Math.min(...F.riv.map(r=>dis(r.p,z))),v=Math.min(li,5)+Math.min(tapan(F,q,z,F.riv),1.500)*1.500+l*.150-Math.max(0,t3-t2-1.500)*3;if(d3>4&&(!S||v>S.v))S={z,t3,v};}
        if(S&&S.v>2.500){W.wp[o.m]=[[t1,q[0],q[1],[u[0]*2,u[1]*2]],[t2+.500,...mas(q,uni(q,S.z),1)]];W.wp[yo].splice(1);const w=uni(S.z,[-5,S.z[1]*.300]);W.wp[yo].push([S.t3,S.z[0],S.z[1],[w[0]*5,w[1]*5]],[S.t3+.550,...mas(S.z,w,2.700)],[S.t3+1.500,...mas(S.z,w,Math.min(6,hy(...S.z)*.450))]);
          pel.push({t0:tk,t1,pie:yo,a:[q[0],q[1],0],alto:h},{t0:t1,t1:t2,lleva:o.m},{t0:t2,t1:S.t3,pie:o.m,a:[S.z[0],S.z[1],0],alto:0},{t0:S.t3,t1:S.t3+1.600,lleva:yo});
          return{cad:{t:S.t3+.500,tx:`${N(M)||'Tu compañero'} te la devuelve`},g:cierre(F,W,pel,{dura:S.t3+1.500,fin:'sigue'}),r:RES(F,i,true,{tit:'La pared salió',tx:`${N(M)||'Tu compañero'} te la devolvió`,ic:'bien',nota:.300,tec:3,hin:2})};}}
W.wp[o.m]=[[t1,q[0],q[1],[u[0]*Math.min(5,l/(t1-T)),u[1]*Math.min(5,l/(t1-T))]]];
      if(o.k==='centro'){const ru=R(),que=ru<o.g?'gol':ru<.700?'ataja':'afuera';pel.push({t0:tk,t1,pie:yo,a:[q[0],q[1],zc],alto:h});W.wp[o.m].push([t1+.450,...mas(q,uni(q,[0,0]),.900)]);const m=remate(F,W,o.m,q,t1,que,1);pel.push(...m.pel);const go=m.fin==='gol';if(go)festejo(F,W,o.m,q,m.t);
        return{g:cierre(F,W,pel,{dura:m.t+(go?2.600:1.800),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,true,go?{gol:1,autor:o.m,asist:'yo',tit:'¡Qué centro!',tx:`Gol de ${N(M)||'tu compañero'}, de cabeza`,ic:'gol',nota:1,tec:5,hin:5}:{tit:'Gran centro',tx:m.fin==='atajado'?`${N(M)||'Tu compañero'} cabeceó y la sacó el arquero`:`${N(M)||'Tu compañero'} la cabeceó afuera`,ic:'bien',nota:.350,tec:3,hin:2})};}
      pel.push({t0:tk,t1,pie:yo,a:[q[0],q[1],0],alto:h});
      if(o.g>0){const m=define(F,W,o.m,q,t1,o.g,pel,.700),go=m.fin==='gol';return{g:cierre(F,W,pel,{dura:m.t+(go?2.600:1.800),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,true,go?{gol:1,autor:o.m,asist:'yo',tit:`¡Qué pase, ${Y.nom}!`,tx:`Gol de ${N(M)||'tu compañero'}`,ic:'gol',nota:1,tec:5,hin:5}:{tit:'Muy buen pase',tx:m.fin==='atajado'?`Le sacaron el gol a ${N(M)||'tu compañero'}`:`${N(M)||'Tu compañero'} no la pudo meter`,ic:'bien',nota:.350,tec:3,hin:2})};}
      const u2=uni(q,[-14,q[1]*.700]);W.wp[o.m].push([t1+1,...mas(q,u2,4.200)],[t1+2.100,...mas(q,u2,8.500)]);pel.push({t0:t1,t1:t1+2,lleva:o.m});return{g:cierre(F,W,pel,{dura:t1+1.900,fin:'sigue'}),r:RES(F,i,true,{tit:o.k==='cambio'?'Qué cambio de frente':'Bien jugada',tx:`${N(M)||'Tu compañero'} sigue la jugada`,ic:'bien',nota:.300,tec:3,hin:1})};}
    // la cortan
    if(o.k==='centro'){const c=F.riv.map(r=>({r,q:mas([Rr[0],Rr[1]],uni([Rr[0],Rr[1]],p),.900)})).sort((a,b)=>dis(a.r.p,a.q)-dis(b.r.p,b.q))[0],q=c.q,z=alc(c.r,q,t1-T);W.wp[c.r.i]=[[t1,z[0],z[1]],[t1+.700,...mas(z,uni([0,0],z),1.200)]];W.wp[o.m]=[[t1,...mas(z,uni(z,M.p),1.500)]];const s=p[1]>=0?1:-1,a2=[-24,-s*mz(4,15,R()),0];pel.push({t0:tk,t1,pie:yo,a:[z[0],z[1],zc],alto:h},{t0:t1,t1:t1+1.450,pie:c.r.i,cab:1,a:a2,alto:1.500},{t0:t1+1.450,t1:t1+2.300,a:[-31,-s*17,0],fr:1.500});
      return{g:cierre(F,W,pel,{dura:t1+2.100,ev:t1,fin:'despeje'}),r:RES(F,i,false,{tit:'La rechazaron',tx:`${N(c.r)||'El defensa'} ganó de arriba`,ic:'mal',nota:-.150,tec:-1,hin:-1})};}
    const c=F.riv.map(r=>{const u=uni(p,Rr),k=cl((r.p[0]-p[0])*u[0]+(r.p[1]-p[1])*u[1],Math.min(3.500,d*.450),d*.920),q=mas(p,u,k),t=tk+k/v;return{r,q,t,e:tarda(r,q)-(t-T)};}).sort((a,b)=>a.e-b.e)[0],q=c.e>.300?med(p,Rr,.880):c.q,tc=c.e>.300?t1:c.t,u=uni([0,0],q);
    const ti=Math.max(tc,T+tarda(c.r,q));W.wp[c.r.i]=[[ti,q[0],q[1],[u[0]*2,u[1]*2]],[ti+1,...mas(q,u,3.600)],[ti+2,...mas(q,u,8)]];pel.push({t0:tk,t1:ti,pie:yo,a:[q[0],q[1],0],alto:0},{t0:ti,t1:ti+2,lleva:c.r.i});
    return{g:cierre(F,W,pel,{dura:ti+1.800,ev:ti,fin:'quite'}),r:RES(F,i,false,{tit:'Te la cortaron',tx:`${N(c.r)||'El defensa'} leyó el pase`,ic:'mal',nota:-.250,tec:-2,hin:-1})};}
  // gambeta, pique, pararla o aguantarla
  const D0=o.r!=null?A[o.r]:null,t0=Math.max(T,po.t),ini=pr?F.py:Y.p,go=uni(ini,[-4,ini[1]*.350]);
  if(o.k==='arq'){const G0=alc(D0,mas(ini,uni(ini,[0,0]),Math.min(3.800,hy(...ini)*.450)),.800),s=[1,-1].map(s=>({s,q:mas(G0,[-go[1]*s,go[0]*s],2.100)})).sort((a,b)=>Math.abs(b.q[1])>Math.abs(a.q[1])?-1:1)[0],t1=T+cl(Math.max(dis(ini,s.q)/4.600,tarda(Y,s.q)),.850,2.200),P0=antes(F,yo,t1+.550);W.gkFijo=1;
    if(sale){const z=[Math.min(-1.800,s.q[0]+1.700),s.q[1]*.900],gol=R()<o.g;W.gk=mas(G0,uni(G0,ini),.300);W.wp[o.r]=[[t1-.100,G0[0],G0[1],[0,0]]];W.wp[yo]=[[t1,s.q[0],s.q[1],[go[0]*4.500,go[1]*4.500]],[t1+.550,z[0],z[1],[2,0]],[t1+1.100,Math.min(-1,z[0]+.700),z[1]]];
      const tk2=t1+.550,sy=Math.sign(z[1])||1,m=gol?remate(F,W,yo,z,tk2,'gol'):{fin:'afuera',t:tk2+.400,pel:[{t0:tk2,t1:tk2+.400,pie:yo,a:[1.600,sy*5.200,.300],alto:0},{t0:tk2+.400,t1:tk2+1.300,a:[5.500,sy*7.500,0],fr:1.500}]};W.extra.push({i:o.r,k:'barre',t:t1+.050,a:mas(G0,uni(G0,s.q),3)});P0.push(...m.pel);if(m.fin==='gol')festejo(F,W,yo,z,m.t);const ok=m.fin==='gol';
      return{g:cierre(F,W,P0,{dura:m.t+(ok?2.600:1.900),ev:m.t,fin:m.fin}),r:RES(F,i,true,ok?{gol:1,autor:'yo',tit:`¡Gol de ${Y.nom}!`,tx:'Dejaste al arquero tirado y la empujaste',ic:'gol',nota:1.600,tec:4,hin:9}:{tit:'¡No se puede creer!',tx:'Pasaste al arquero y la tiraste afuera',ic:'afuera',nota:-.200,tec:-2,hin:-2})};}
    const te=t1-.150,q=mas(G0,uni(G0,ini),1.300);W.wp[yo]=[[te,q[0],q[1],[go[0]*2,go[1]*2]],[te+.900,...mas(q,go,1)]];W.wp[o.r]=[[te,G0[0],G0[1],[0,0]]];const P1=antes(F,yo,te),b=mas(G0,uni(G0,q),.500);P1.push({t0:te,t1:te+2,lleva:o.r});W.extra.push({i:o.r,k:'manos',t:te,p:[b[0],b[1],.250]});
    return{g:cierre(F,W,P1,{dura:te+1.900,ev:te,fin:'atajado'}),r:RES(F,i,false,{tit:'Te la sacó el arquero',tx:`${N(D0)||'El arquero'} se te tiró a los pies`,ic:'mal',nota:-.200,tec:-1,hin:-1})};}
  if(o.k==='aguanta'){const u=uni([0,0],ini),q=mas(ini,u,2.500),M=F.mios.slice().sort((a,b)=>dis(a.p,ini)-dis(b.p,ini))[0],tp=T+1.300;W.wp[yo]=[[tp,q[0],q[1],[0,0]],[tp+.500,...mas(q,uni(q,M.p),.900)]];const P0=antes(F,yo,tp);if(sale){const z=mas(M.p,uni(M.p,ini),1.500),t1=tp+Math.max(.350,dis(q,z)/11);W.wp[M.i]=[[t1,z[0],z[1]],[t1+1.500,...mas(z,uni(z,[-20,0]),4)]];P0.push({t0:tp,t1,pie:yo,a:[z[0],z[1],0],alto:0},{t0:t1,t1:t1+1.600,lleva:M.i});return{g:cierre(F,W,P0,{dura:t1+1.500,fin:'sigue'}),r:RES(F,i,true,{tit:'La cuidaste bien',tx:'Tu equipo sigue con la pelota',ic:'bien',nota:.200,tec:3,hin:0})};}
    const c=F.riv.slice().sort((a,b)=>dis(a.p,q)-dis(b.p,q))[0];W.wp[c.i]=[[tp,...mas(q,uni(q,c.p),1)],[tp+1.500,...mas(q,uni([0,0],q),6)]];P0.push({t0:tp,t1:tp+.350,a:[...mas(q,uni([0,0],q),1.500),0],alto:0,fr:1.300},{t0:tp+.350,t1:tp+1.900,lleva:c.i});W.estira.push({i:c.i,t:tp,p:[...q,0]});return{g:cierre(F,W,P0,{dura:tp+1.800,ev:tp,fin:'quite'}),r:RES(F,i,false,{tit:'Te la sacaron',tx:`${N(c)||'El defensa'} te ganó la posición`,ic:'mal',nota:-.250,tec:-2,hin:-1})};}
  let pp;const tc=pr?po.t+.010:null;if(pr){pp=F.g.pel.filter(s=>s.t0<po.t-.010).map(s=>({...s}));pp[pp.length-1].t1=po.t;const a=pp[pp.length-1];a.a=[ini[0],ini[1],0];W.wp[yo]=[[po.t,ini[0],ini[1],[go[0]*2,go[1]*2]]];}
  // si venía para otro lado, sale por el costado por el que tiene que girar menos
  const vY=veR(Y.r,t0),cz=(a,b)=>a[0]*b[1]-a[1]*b[0],vuel=hy(...vY)>1&&(vY[0]*go[0]+vY[1]*go[1])<.300*hy(...vY)?Math.sign(cz(vY,go)):0;
  const de=D0?enR(D0.r,t0+.2):mas(ini,go,4),lad=[1,-1].map(s=>{const q=mas(mas(de,go,.3),[-go[1]*s,go[0]*s],1.900);return{s,q,v:Math.min(...F.riv.filter(r=>r!==D0).map(r=>dis(r.p,q)),6)-Math.abs(q[1])*.040-Math.max(0,q[0]+3)*3-(vuel&&cz(vY,[q[0]-ini[0],q[1]-ini[1]])*vuel<0?4*Math.abs(vuel):0)};}).sort((a,b)=>b.v-a.v)[0],pas=lad.q,t1=t0+cl(Math.max(dis(ini,pas)/4.800,tarda({p:ini,v:veR(Y.r,t0)},pas)),.600,2);
  if(D0){const l=alc(D0,mas(pas,uni(pas,D0.p),1.350),t1-T);W.wp[D0.i]=[[t1,l[0],l[1],[0,0]],[t1+.900,...mas(l,go,-.500)]];}
  const xy=mas(pas,uni(pas,[-5,pas[1]*.300]),sale?3.800:.300);
  if(sale){W.wp[yo]=(W.wp[yo]||[]).concat([[t1,pas[0],pas[1],[go[0]*4.800,go[1]*4.800]]]);if(D0)W.estira.push({i:D0.i,t:t1-.020,p:[...mas(pas,uni(pas,W.wp[D0.i][0].slice(1,3)),.500),0]});const P0=pr?pp:antes(F,yo,t1);
    if(F.enc&&F.et<2){const l=P0[P0.length-1],lj=hy(xy[0],xy[1])>25,u=uni(pas,[-7,pas[1]*.350]),t2=t1+(lj?.950:.620),z=mas(pas,u,lj?5.200:Math.min(3.800,Math.max(1.500,hy(...pas)-9)));W.wp[yo].push([t2,z[0],z[1],[u[0]*(lj?5:3.800),u[1]*(lj?5:3.800)]],[t2+1.100,...mas(z,u,Math.min(4.500,hy(...z)*.350))]);if(l&&l.lleva===yo)l.t1=t2+1.300;else P0.push({t0:P0.length?P0[P0.length-1].t1:0,t1:t2+1.300,lleva:yo});
      return{cad:{t:t2,pas:o.r},g:cierre(F,W,P0,{dura:t2+1.200,fin:'sigue'}),r:RES(F,i,true,{tit:D0?`Dejaste en el camino a ${N(D0)||'tu marcador'}`:'Te fuiste solo',tx:'Quedaste bien parado',ic:'bien',nota:.350,tec:1,hin:4})};}
    const lejos=hy(xy[0],xy[1])>25||!o.g;if(lejos){const t2=t1+1.900,u=uni(pas,[-8,pas[1]*.600]);W.wp[yo].push([t1+.900,...mas(pas,u,5)],[t2,...mas(pas,u,10.500)]);const l=P0[P0.length-1];if(l&&l.lleva===yo)l.t1=t2;else P0.push({t0:P0.length?P0[P0.length-1].t1:0,t1:t2,lleva:yo});return{g:cierre(F,W,P0,{dura:t2-.100,fin:'sigue'}),r:RES(F,i,true,{tit:D0?`Dejaste en el camino a ${N(D0)||'tu marcador'}`:'Te fuiste solo',tx:'Tu equipo queda muy bien parado',ic:'bien',nota:.450,tec:2,hin:4})};}
    const l=P0[P0.length-1];if(l&&l.lleva===yo)P0.pop();const t9=P0.length?P0[P0.length-1].t1:0;W.wp[yo].push([t1+.550,xy[0],xy[1]]);const m=define(F,W,yo,xy,t1+.550,o.g||.300,P0,.650);const ls=ultimo(P0,s=>s.lleva===yo);P0[ls].t0=t9;const go2=m.fin==='gol';
    return{g:cierre(F,W,P0,{dura:m.t+(go2?2.600:1.900),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,true,go2?{gol:1,autor:'yo',tit:`¡Gol de ${Y.nom}!`,tx:D0?`Dejaste atrás a ${N(D0)||'tu marcador'} y definiste`:'Te fuiste solo y definiste',ic:'gol',nota:1.500,tec:4,hin:8}:{tit:'Qué jugada',tx:m.fin==='atajado'?'Pasaste, pero la sacó el arquero':m.fin==='tapado'?'Pasaste y te la taparon al final':'Pasaste y la tiraste afuera',ic:'bien',nota:.350,tec:1,hin:4})};}
  const c=D0||F.riv.slice().sort((a,b)=>tarda(a,pas)-tarda(b,pas))[0];let te=t1-.080,q=mas(pas,uni(pas,ini),.900);for(let k=0;k<30&&tarda(c,mas(q,go,1.150))>te-T;k++){te+=.080;q=mas(q,go,.300);}const P0=pr?pp:antes(F,yo,te);W.wp[yo]=(W.wp[yo]||[]).concat([[te,q[0],q[1],[go[0]*2.500,go[1]*2.500]],[te+.900,...mas(q,go,1.300)]]);const u=uni([0,0],pas),cq=mas(q,go,1.150);if(cq[0]>-1.400)cq[0]=-1.400;W.wp[c.i]=[[te,cq[0],cq[1],[0,0]],[te+.500,...mas(cq,u,1)],[te+2,...mas(cq,u,7)]];
  if(pr)P0.push({t0:P0[P0.length-1].t1,t1:te,lleva:yo});P0.push({t0:te,t1:te+.420,a:[...mas(cq,u,2),0],alto:0,fr:1.300},{t0:te+.420,t1:te+2,lleva:c.i});W.estira.push({i:c.i,t:te,p:[...mas(q,go,.800),0]});
  return{g:cierre(F,W,P0,{dura:te+1.900,ev:te,fin:'quite'}),r:RES(F,i,false,{tit:'Te la sacó'+(N(c)?' '+N(c):' el defensa'),tx:'Quisiste pasar y no pudiste',ic:'mal',nota:-.250,tec:-2,hin:-1})};
}

/* ===== defendiendo ===== */
function opDef(F){
  const{A,yo}=F,c=dueno(F),C=A[c],Y=A[yo];F.c=c;const p=C.p,d=dis(Y.p,p),L=[],x=xg(p);F.xc=x;
  const X=F.riv.filter(r=>r.i!==c).map(m=>({m,v:xg(mas(m.p,uni(m.p,[-6,0]),4))*1.500-Math.max(0,dis(m.p,p)-24)*.020})).sort((a,b)=>b.v-a.v)[0];F.pel=X?X.m:null;
  L.push(op('traba',C.nom?'Trabar a '+C.nom:'Salirle a trabar','def',F.pro('def',(F.et?.700:.350)-Math.max(0,d-3)*.050),{ic:'trabar',c:'#FF8A80',qn:'quite',gc:.360}));
  if(X)L.push(op('tapa',X.m.nom?'Tapar el pase a '+X.m.nom:'Tapar el pase','def',F.pro('def',.700,(F.Q('vel')-F.Q('def'))*.250),{ic:'tapar',c:'#F7D259',m:X.m.i,qn:'marca',gc:.420}));
  if(F.et||d<9&&F.R()<.750)L.push(op('barre','Tirarte al piso','fis',F.pro('fis',.050,(F.Q('def')-F.Q('fis'))*.500),{ic:'barrida',c:'#7CCBF7',ama:1,gc:.200}));else L.push(op('espera','Aguantarlo sin entrar','fis',F.pro('fis',.550,(F.Q('def')-F.Q('fis'))*.500),{ic:'linea',c:'#7CCBF7',gc:.360}));
  while(L.length<3)L.push(op('espera','Aguantarlo sin entrar','fis',F.pro('fis',.550),{ic:'linea',c:'#7CCBF7',gc:.360}));return L.slice(0,3);
}
// el rival siguió: termina en remate suyo. gana: si entra
function peligro(F,W,i,q,t,pel,xw,cont){const m=define(F,W,i,q,t,xw,pel,cont);return m;}
function sigueDef(F,i,sale){
  const o=F.op[i],{A,T,yo,R,c}=F,W=nuevo(),Y=A[yo],C=A[c],po=posee(F,c),t0=Math.max(T,po.t),dv=C.v,go=uni(C.p,[-5,C.p[1]*.350]),n=N(C)||'el rival';
  let fre=1;const camina=t=>{const v=hy(...dv),k=fre*Math.min(4.800,Math.max(3,v)),h=t-T,w=[dv[0]*.500+go[0]*k*.500,dv[1]*.500+go[1]*k*.500];return[C.p[0]+w[0]*h,C.p[1]+w[1]*h];};
  const contra=(tq,q,xx)=>{ // el rival quedó con ventaja
    const D=hy(q[0],q[1]),P0=antes(F,c,tq);const l=P0[P0.length-1];if(l&&l.lleva===c)P0.pop();const t9=P0.length?P0[P0.length-1].t1:0;const u=uni(q,[-5,q[1]*.300]),av=cl(D-17,1.500,9),z=mas(q,u,av),t2=tq+Math.max(.500,av/5.600);W.wp[c].push([t2,z[0],z[1]]);const m=define(F,W,c,z,t2,xx,P0,.600),k=ultimo(P0,s=>s.lleva===c);P0[k].t0=t9;return{m,P0};};
  const malo=(m,extra)=>m.fin==='gol'?{gol:-1,autor:c,tit:`Gol de ${n}`,ic:'gol-',nota:-.700,tec:-4,hin:-4,...extra}:{tit:m.fin==='atajado'?'Te salvó el arquero':m.fin==='tapado'?'La taparon justo':'Se salvaron',ic:'mal',nota:-.300,tec:-2,hin:-2,...extra};
  const salgo=(q,t)=>{const s=q[1]>=0?1:-1,u=uni(q,[-30,s*18]);return[[t+.900,...mas(q,u,3.600)],[t+2.100,...mas(q,u,9)]];};
  if(o.k==='traba'||o.k==='barre'){const bar=o.k==='barre',tq=(()=>{for(;;){let t=t0+(bar?.750:.600);while(t<t0+1.600&&tarda(Y,mas(camina(t),uni(camina(t),Y.p),1))>t-T)t+=.050;if(t<t0+1.590||fre<.350)return t;fre-=.150;}})();
    if(sale){const q=camina(tq),b=mas(q,go,.950),z=mas(b,uni(b,Y.p),bar?1.500:.950),y=alc(Y,z,tq-T);W.wp[c]=[[tq,q[0],q[1],[go[0]*3,go[1]*3]],[tq+.800,...(bar?mas(mas(q,go,.250),uni(b,q),.200):mas(q,go,1.700))]];const P0=antes(F,c,tq);
      if(bar){W.wp[yo]=[[tq,y[0],y[1]]];W.vic=c;W.extra.push({i:yo,k:'barre',t:tq,a:b});const s=b[1]>=0?1:-1,a=[Math.min(-1.500,b[0]-1),b[1]+s*9,0],M=F.mios.slice().sort((p,r)=>dis(p.p,a)-dis(r.p,a))[0];P0.push({t0:tq,t1:tq+1.500,a,alto:.150,fr:1.600});W.wp[M.i]=[[tq+1.700,...alc(M,mas(a,uni(a,M.p),.700),tq+1.700-T)]];return{g:cierre(F,W,P0,{dura:tq+2.400,ev:tq+.300,fin:'quite'}),r:RES(F,i,true,{tit:'¡Qué barrida!',tx:`Le sacaste la pelota limpia a ${n}`,ic:'bien',nota:.650,tec:4,hin:6,pier:-5})};}
      W.wp[yo]=[[tq,y[0],y[1],[0,0]],...salgo(y,tq+.300)];const u=uni(y,[-30,(y[1]>=0?1:-1)*18]);P0.push({t0:tq,t1:tq+.450,a:[...mas(b,u,2.200),0],alto:0,fr:1.300},{t0:tq+.450,t1:tq+2.300,lleva:yo});W.estira.push({i:yo,t:tq,p:[...b,0]});return{g:cierre(F,W,P0,{dura:tq+2.200,ev:tq,fin:'quite'}),r:RES(F,i,true,{tit:'¡Se la sacaste!',tx:`Le ganaste a ${n} y salís jugando`,ic:'bien',nota:.550,tec:4,hin:4})};}
    const lad=(Y.p[1]>C.p[1]?-1:1),q0=camina(tq),pa=mas(q0,[-go[1]*lad,go[0]*lad],1.300),b=mas(q0,go,.500);
    if(bar&&R()<.550){ // falta: llega tarde y lo baja
      const y=mas(q0,uni(q0,Y.p),.950);W.wp[c]=[[tq,q0[0],q0[1],[go[0]*4,go[1]*4]]];W.wp[yo]=[[tq,...alc(Y,y,tq-T)]];const P0=antes(F,c,tq);W.extra.push({i:yo,k:'barre',t:tq,a:q0},{i:c,k:'cae',t:tq+.030});P0.push({t0:tq,t1:tq+1.300,a:[...mas(q0,go,5),0],alto:0,fr:1.700},{t0:tq+1.300,t1:tq+2.700,a:[...mas(q0,go,5.050),0],alto:0,fr:1});
      const am=R()<.800,gf=cierre(F,W,P0,{dura:tq+2.500,ev:tq,fin:'falta'});for(const q of gf.pel)if(q.a&&q.t1>tq&&q.a[0]>-.9)q.a=[-.9,...q.a.slice(1)]; // con la falta cobrada, la pelota suelta no llega a entrar
      return{g:gf,r:RES(F,i,false,{tit:am?'Falta y amarilla':'Falta',tx:`Llegaste tarde y bajaste a ${n}`,ic:'mal',nota:-.350,tec:-2,hin:-1,tarjeta:am?'am':null,pier:-5})};}
    const y=mas(pa,uni(pa,Y.p),1.200),yy=alc(Y,y,tq-T);W.wp[c]=[[tq,pa[0],pa[1],[go[0]*4.600,go[1]*4.600]]];W.wp[yo]=[[tq,yy[0],yy[1],[0,0]],[tq+1.600,...mas(yy,uni(yy,[-4,0]),4)]];if(bar)W.extra.push({i:yo,k:'barre',t:tq,a:b});else W.estira.push({i:yo,t:tq-.020,p:[...mas(pa,uni(pa,yy),.450),0]});
    const{m,P0}=contra(tq,pa,o.k==='barre'?.420:o.gc);return{g:cierre(F,W,P0,{dura:m.t+(m.fin==='gol'?2.300:1.700),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,false,malo(m,{tx:bar?`Pasaste de largo y ${n} siguió`:`${n[0].toUpperCase()+n.slice(1)} te dejó en el camino`}))};}
  if(o.k==='tapa'){const M=A[o.m],tk=Math.max(T+.700,t0+.600),Rr=recibe(F,C.p,M,'pase');W.wp[c]=[];const u=uni(C.p,Rr),h=tk-T,p=[C.p[0]+(dv[0]*.450+u[0]*1.900)*h,C.p[1]+(dv[1]*.450+u[1]*1.900)*h];W.wp[c]=[[tk,p[0],p[1],[u[0]*3.400,u[1]*3.400]],[tk+.450,...mas(p,u,1)]];const P0=antes(F,c,tk),d=dis(p,Rr),v=cl(9.500+d*.300,10.500,18);
    if(sale){const k=cl((Y.p[0]-p[0])*u[0]+(Y.p[1]-p[1])*u[1],Math.min(3.500,d*.400),d*.900);let q=mas(p,u,k),t=tk+k/v;if(tarda(Y,q)>t-T){let m=null;for(let e=.350;e<.930;e+=.050){const z=mas(p,u,d*e),s=Math.max(0,tarda(Y,z)-(tk+d*e/v-T))+e*.050;if(!m||s<m[0])m=[s,z,e];}q=m[1];t=Math.max(tk+d*m[2]/v,T+tarda(Y,q));}W.wp[yo]=[[t,q[0],q[1]],...salgo(q,t)];P0.push({t0:tk,t1:t,pie:c,a:[q[0],q[1],0],alto:0},{t0:t,t1:t+2.200,lleva:yo});return{g:cierre(F,W,P0,{dura:t+2.100,ev:t,fin:'quite'}),r:RES(F,i,true,{tit:'La leíste antes que nadie',tx:`Le cortaste el pase a ${N(M)||'su compañero'}`,ic:'bien',nota:.550,tec:5,hin:3})};}
    const t1=tk+Math.max(.400,d/v),y=mas(med(p,Rr,.600),[-u[1],u[0]],1.700*(((Y.p[0]-p[0])*-u[1]+(Y.p[1]-p[1])*u[0])>=0?1:-1));W.wp[yo]=[[tk+.550,...alc(Y,y,tk+.550-T),[0,0]]];W.wp[M.i]=[[t1,...alc(M,Rr,t1-T)]];P0.push({t0:tk,t1,pie:c,a:[W.wp[M.i][0][1],W.wp[M.i][0][2],0],alto:0});
    const q=[W.wp[M.i][0][1],W.wp[M.i][0][2]],D=hy(...q),av=cl(D-17,0,8);let tz=t1,z=q;if(av>1){z=mas(q,uni(q,[-5,q[1]*.300]),av);tz=t1+.250+av/5;W.wp[M.i].push([tz,z[0],z[1]]);}const m=define(F,W,M.i,z,tz,o.gc,P0,.700);const k=ultimo(P0,s=>s.lleva===M.i);P0[k].t0=t1;
    const mn=N(M)||'su compañero';return{g:cierre(F,W,P0,{dura:m.t+(m.fin==='gol'?2.300:1.700),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,false,{...malo(m,{tx:`El pase le llegó a ${mn}`}),...(m.fin==='gol'?{autor:M.i,tit:`Gol de ${mn}`}:{})})};}
  // aguantarlo: retrocede de frente, sin entrar
  let tq=t0+1.250;while(tq<t0+2.600&&tarda(Y,mas(camina(tq),uni(camina(tq),[0,0]),2.100))>tq-T)tq+=.050;const q=camina(tq),y=mas(q,uni(q,[0,0]),2.100);W.wp[c]=[[tq,q[0],q[1]]];W.wp[yo]=[[tq,...alc(Y,y,tq-T),[go[0]*1.500,go[1]*1.500]]];
  if(sale&&F.enc&&!F.et&&R()<.650){const P0=antes(F,c,tq+2.200),u=uni(q,[-6,q[1]*.500]);W.wp[c].push([tq+.700,...mas(q,u,1.200)],[tq+1.700,...mas(q,u,3)]);W.wp[yo].push([tq+.700,...mas(y,u,.900)],[tq+1.700,...mas(y,u,2.400)]);
    return{cad:{t:tq+.550},g:cierre(F,W,P0,{dura:tq+1.700,fin:'sigue'}),r:RES(F,i,true,{tit:'No lo dejaste pasar',tx:`Frenaste a ${n}`,ic:'bien',nota:.250,tec:2,hin:1})};}
  if(sale){const M=F.riv.filter(r=>r.i!==c).sort((a,b)=>a.p[0]-b.p[0])[0],P0=antes(F,c,tq+.250),z=M?M.p:mas(q,go,-9),t1=tq+.250+Math.max(.400,dis(q,z)/12);W.wp[c].push([tq+.700,...mas(q,uni(q,z),.800)]);W.wp[yo].push([tq+1.500,...mas(y,uni(y,q),.900)]);if(M)W.wp[M.i]=[[t1,z[0],z[1],[0,0]]];P0.push({t0:tq+.250,t1,pie:c,a:[z[0],z[1],0],alto:0});if(M)P0.push({t0:t1,t1:t1+1.300,lleva:M.i});return{g:cierre(F,W,P0,{dura:t1+1.200,fin:'sigue'}),r:RES(F,i,true,{tit:'No lo dejaste pasar',tx:`${n[0].toUpperCase()+n.slice(1)} tuvo que volver para atrás`,ic:'bien',nota:.350,tec:4,hin:1})};}
  const{m,P0}=contra(tq,q,o.gc);return{g:cierre(F,W,P0,{dura:m.t+(m.fin==='gol'?2.300:1.700),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,false,malo(m,{tx:`Le diste espacio a ${n} y le pegó`}))};
}

/* ===== en el arco ===== */
function opArq(F){
  const{A,yo}=F,c=dueno(F),C=A[c],p=C.p,D=hy(...p);F.c=c;const P=F.g.pel,s=P.find(s=>s.t0>=F.T-.050&&s.pie!=null),cen=s&&(s.alto||0)>1.200&&Math.abs(p[1])>9||Math.abs(p[1])>13&&p[0]>-19,L=[];F.cen=cen;
  const solo=F.mios.filter(m=>m.p[0]>p[0]+.500&&Math.abs(m.p[1]-p[1]*m.p[0]/p[0])<3).length<1&&D<21;F.solo=solo;
  if(cen){const M=F.riv.filter(r=>r.i!==c).sort((a,b)=>hy(...a.p)-hy(...b.p))[0];F.m=M?M.i:null;
    L.push(op('descuelga','Salir a descolgarla','sal',F.pro('sal',.350),{ic:'achicar',c:'#FF8A80'}),op('punos','Sacarla de puños','fis',F.pro('fis',.550,(F.Q('sal')-F.Q('fis'))*.500),{ic:'palo',c:'#7CCBF7'}),op('linea','Quedarte en el arco','ref',F.pro('ref',.200),{ic:'linea',c:'#F7D259'}));return L;}
  const x=xg(p),b=-Math.log(x/(1-x))*.420+.450;
  L.push(op('achica',solo?'Salir a achicar':'Adelantarte','sal',F.pro('sal',b+(solo?.250:-.150)),{ic:'achicar',c:'#FF8A80'}),op('linea','Aguantar en la línea','ref',F.pro('ref',b),{ic:'linea',c:'#F7D259'}),op('palo','Jugártela a un palo','ref',F.pro('ref',b-.450),{ic:'palo',c:'#7CCBF7',lado:p[1]>=0?-1:1}));return L;
}
function sigueArq(F,i,sale){
  const o=F.op[i],{A,T,yo,R,c}=F,W=nuevo(),Y=A[yo],C=A[c],po=posee(F,c),n=N(C)||'el rival',cap=s=>s[0].toUpperCase()+s.slice(1);W.gkFijo=1;
  if(F.cen){const tk=po.prim?po.t:Math.max(T+.620,po.t+.560),M=F.m!=null?A[F.m]:F.riv.find(r=>r.i!==c),u0=uni(C.p,[-7,0]),h=tk-T,p=po.prim?enR(C.r,tk):[C.p[0]+(C.v[0]*.450+u0[0]*1.900)*h,C.p[1]+(C.v[1]*.450+u0[1]*1.900)*h],P0=antes(F,c,tk);W.wp[c]=[[tk,p[0],p[1],[u0[0]*3,u0[1]*3]],[tk+.450,...mas(p,u0,.900)]];
    const sal=o.k!=='linea',Z=sal&&sale?[-5.200,cl(p[1]*.080,-3,3)]:[cl(M.p[0]+1.500,-9.500,-5.500),cl(M.p[1]*.700,-4.500,4.500)],d=dis(p,Z),t1=tk+Math.max(.950,d/17),al=1.230*(t1-tk)**2;
    if(sal&&sale){const pu=o.k==='punos',zp=mas(Z,uni(Z,Y.p),.300);W.wp[yo]=[[t1-.050,...alc(Y,zp,t1-T-.050),[0,0]],[t1+1.500,...zp]];W.wp[M.i]=[[t1,...mas(Z,uni(Z,M.p),1.900)]];P0.push({t0:tk,t1,pie:c,a:[Z[0],Z[1],2.620],alto:al});W.extra.push({i:yo,k:'salta',t:t1});W.extra.push({i:yo,k:'manos',t:t1,p:[Z[0],Z[1],2.620]});if(pu){const s=p[1]>=0?-1:1;P0.push({t0:t1,t1:t1+1.300,a:[-23,s*12,0],alto:1.800},{t0:t1+1.300,t1:t1+2.100,a:[-29,s*15,0],fr:1.500});}else P0.push({t0:t1,t1:t1+2.300,lleva:yo});
      return{g:cierre(F,W,P0,{dura:t1+2,ev:t1,fin:'despeje'}),r:RES(F,i,true,pu?{tit:'¡De puños, bien lejos!',tx:'Te hiciste dueño del área',ic:'bien',nota:.450,tec:3,hin:4}:{tit:'¡La descolgaste!',tx:'Saliste y te quedaste con el centro',ic:'bien',nota:.550,tec:4,hin:4})};}
    const q=alc(M,Z,t1-T);W.wp[M.i]=[[t1,q[0],q[1]],[t1+.450,...mas(q,uni(q,[0,0]),.800)]];P0.push({t0:tk,t1,pie:c,a:[q[0],q[1],2.200],alto:al});
    const g0=alc(Y,sal?[-4.500,q[1]*.500+1.500]:[-.900,cl(q[1]*.250,-1.500,1.500)],t1-T-.050);W.gk=g0;W.wp[yo]=[[t1-.050,g0[0],g0[1],[0,0]]];const que=sale?'ataja':R()<o.gc?'gol':'afuera',m=remate(F,W,M.i,q,t1,que,1);P0.push(...m.pel);if(que==='gol')festejo(F,W,M.i,q,m.t);const mn=N(M)||'el rival';
    return{g:cierre(F,W,P0,{dura:m.t+(que==='gol'?2.300:1.800),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,sale,sale?{tit:'¡Qué atajada!',tx:`Le sacaste el cabezazo a ${mn}`,ic:'bien',nota:.800,tec:4,hin:6}:que==='gol'?{gol:-1,autor:M.i,tit:`Gol de ${mn}`,tx:sal?'Saliste y no llegaste':'Cabeceó solo en el área',ic:'gol-',nota:-.500,tec:-3,hin:-3}:{tit:'Se salvaron',tx:sal?'Saliste mal y la cabeceó afuera':`${cap(mn)} la cabeceó afuera`,ic:'mal',nota:-.150,tec:-1,hin:-1})};}
  const tk=po.prim?po.t:Math.max(T+(F.solo?.950:.680),po.t+.580),u0=uni(C.p,[0,0]),h=tk-T,k0=F.solo?3.600:2.200,p=po.prim?enR(C.r,tk):[C.p[0]+(C.v[0]*.350+u0[0]*k0)*h,C.p[1]+(C.v[1]*.350+u0[1]*k0)*h],P0=antes(F,c,tk),D=hy(...p),v=uni([0,0],p);W.wp[c]=[[tk,p[0],p[1],[u0[0]*3.400,u0[1]*3.400]],[tk+.450,...mas(p,u0,.900)]];
  const gd=o.k==='achica'?Math.max(1.200,Math.min(D-3.400,D*.550,7.500)):o.k==='palo'?1.100:.900;let G=alc(Y,mas([0,0],v,gd),tk-T-.050);W.gk=G;W.wp[yo]=[[tk-.050,G[0],G[1],[0,0]]];
  const que=sale?'ataja':R()<o.gc?'gol':'afuera',m=remate(F,W,c,p,tk,que,po.prim&&po.z>1.300?1:0);P0.push(...m.pel);if(que==='gol')festejo(F,W,c,p,m.t);
  return{g:cierre(F,W,P0,{dura:m.t+(que==='gol'?2.300:1.900),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,sale,sale?{tit:o.k==='achica'?'¡Le achicaste el arco!':o.k==='palo'?'¡Adivinaste!':'¡Qué atajada!',tx:`Le sacaste el gol a ${n}`,ic:'bien',nota:.850,tec:4,hin:6}:que==='gol'?{gol:-1,autor:c,tit:`Gol de ${n}`,tx:o.k==='achica'?'Saliste y definió antes':o.k==='palo'?'Te la jugaste a un palo y fue al otro':'Fue imposible',ic:'gol-',nota:o.k==='linea'?-.300:-.450,tec:-2,hin:-2}:{tit:'La tiró afuera',tx:`${cap(n)} se apuró y te salvaste`,ic:'bien',nota:.050,tec:0,hin:0})};
}
function sigue(F,i,sale,enc){F.enc=enc?1:0;const o=F.R;const x=(F.ata?sigueAta:F.arq?sigueArq:sigueDef)(F,i,!!sale);F.R=o;const n=v=>typeof v==='number'?{nom:F.A[v].nom,num:F.A[v].num,i:v}:v;x.r.autor=n(x.r.autor);x.r.asist=n(x.r.asist);x.r.id=F.g.id;if(F.arq&&!sale&&x.g.fin==='atajado'){x.r.tit='La sacaste igual';x.r.tx='No salió como querías, pero llegaste';x.r.ic='bien';}
  // la que viene: la misma jugada, congelada un rato después
  if(x.cad){x.cad.g={...x.g,t0:x.cad.t,golero:null,et:F.et+1,noms:F.A.map(a=>[a.nom,a.num]),pas:[...(F.g.pas||[]),...(x.cad.pas!=null?[x.cad.pas]:[])]};}return x;}
// la misma jugada real vista desde el otro lado: el que la lleva decide atacando; el que marca o el arquero, defendiendo
function gira(g,a){
  const at=g.puesto==='defensa'||g.puesto==='golero',T=g.t0||1;if(a==='a'?!at:at&&a!=='g')return null;const cam=a==='a'||!at,act=g.act.map(q=>({...q,eq:cam?(q.eq==='n'?'r':'n'):q.eq,yo:0})),F={g,T};let yo=null;const c=dueno(F);if(c==null)return null;const P=act.map(q=>enR(q.r,T)),C=P[c];
  if(a==='a'){yo=c;}
  else if(a==='g'){yo=act.findIndex(q=>q.arq);if(yo<0||hy(...C)>27)return null;}
  else{const L=act.map((q,i)=>({i,q,d:dis(P[i],C)})).filter(q=>!q.q.arq&&q.q.eq==='n'&&P[q.i][0]>C[0]-1.500).sort((x,y)=>x.d-y.d)[0];if(!L||L.d>8||hy(...C)>42)return null;yo=L.i;}
  act[yo].yo=1;return{...g,id:g.id+a,puesto:a==='a'?(hy(...C)<30?'delantero':'volante'):a==='g'?'golero':'defensa',act};
}
window.mjDecide={mira,sigue,xg,gira};
})()
