/* Mi jugador: la jugada en pantalla. window.Jugadas (ver CONTRATO-mijugador.md): baja la lista, arma la decisión, la muestra, la anima y dice qué pasó */
(()=>{
const{mira,sigue,gira}=mjDecide,{lista,camara,voltea}=mjGuion,{arma}=mjMueve,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),su=v=>{v=cl(v);return v*v*(3-2*v);},mz=(a,b,t)=>a+(b-a)*t,hy=Math.hypot,esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);
const W=844,HM=700,JC=mjCampo,CARAS=[['#E2AD86','#C68B66','#3B271D',0],['#8A5A3C','#6F452C','#17120F',0],['#F0C3A0','#DDA47F','#8A5227',0],['#C48A62','#A87049','#241A15',1],['#D9A27C','#C08863','#2A1C16',0],['#6E4530','#553322','#120E0C',0],['#F0C3A0','#DDA47F','#C98B3A',0],['#D9A27C','#C08863','#1F1612',1]];
let G=null,E=null;const PD=JC.mira([-50,-54,37],[-18,1,0],828,694,216),PI=(x,y,z=0)=>{const[a,b,e]=PD(x,y,z);return[W-a,b,e];};
const dibujos={};const campoDe=iz=>dibujos[iz?1:0]??={P:iz?PI:PD,cancha:JC.cancha(iz?PI:PD,HM)};
/* --- las camisetas --- */
const rgb=c=>{c=String(c||'#888').replace('#','');if(c.length===3)c=[...c].map(x=>x+x).join('');return[0,2,4].map(i=>parseInt(c.slice(i,i+2),16)||0);},lum=c=>{const[r,g,b]=rgb(c);return(r*.3+g*.59+b*.11)/255;},dif=(a,b)=>{const x=rgb(a),y=rgb(b);return hy((x[0]-y[0])*.8,x[1]-y[1],(x[2]-y[2])*.8)/255;};
const TT=document.createElement('canvas').getContext('2d'),hex=c=>{if(!c)return c;TT.fillStyle='#888888';TT.fillStyle=c;return TT.fillStyle;};
const kit=(k,alt)=>{let[a,b]=(k.col||[]).map(hex);a=a||'#F2F4F8';b=b||'#26324A';const ra=k.pat==='rayas';if(alt){return lum(a)>.5?{a:'#1B2A4E',b:'#F2F4F8',sh:'#1B2A4E',me:'#1B2A4E',mv:'#F2F4F8',bo:'#F2F4F8'}:{a:'#F4F6FA',b:a,sh:lum(a)>.8?'#26324A':a,me:'#F4F6FA',mv:a,bo:'#1B2230'};}const sh=ra?(lum(a)<.3?a:lum(b)<.3?b:'#14263A'):dif(a,b)<.25?'#26324A':b;return{a,b,fr:ra?1:0,sh,me:ra?(lum(b)>.85?a:b):a,mv:ra?a:b,bo:lum(sh)>.6?'#1B2230':'#F2F4F8'};};
const ARQK=['#E79A45','#8F7AD6','#7FCB6A','#F2D24B','#5FB6E8'].map((a,i)=>({a,b:['#A8641C','#6E59B8','#4E9A3C','#B99516','#3585B5'][i],sh:'#26324A',me:a,mv:['#A8641C','#6E59B8','#4E9A3C','#B99516','#3585B5'][i],bo:'#F2F4F8',gu:'#F2F4F8'}));
function camisetas(o){const A=kit(o.mio||{}),B0=kit(o.riv||{}),B=dif(A.a,B0.a)<.42||A.fr&&B0.fr&&dif(A.b,B0.a)<.3?kit(o.riv||{},1):B0,li=ARQK.filter(k=>Math.min(dif(k.a,A.a),dif(k.a,B.a),dif(k.a,'#1F6B45'))>.33);return{BR:A,NA:B,AQ:li[0]||ARQK[1],AR:li[1]||ARQK[0]};}
/* --- lista y decisión --- */
const PU={ARQ:['golero'],DFC:['defensa'],LD:['defensa','defensa','defensa','volante'],LI:['defensa','defensa','defensa','volante'],MCD:['defensa','volante'],MC:['volante','volante','volante','defensa'],MCO:['volante','delantero'],ED:['volante','delantero','delantero'],EI:['volante','delantero','delantero'],DC:['delantero','delantero','delantero','volante']};
const base=id=>String(id).slice(0,3);
const cual=J=>voltea(G.find(g=>g.id===J.id)||G[0]);
// la foto en la que se decide. J.h: lo que ya elegiste en esta misma jugada ([opción, si salió]); sin: cuántas de esas saltear
const mirar=(J,g,n)=>mira(g,{...J.o,semilla:J.sem+n*7919});
function foto(J){let F=mirar(J,cual(J),0);(J.h||[]).forEach(([i,s],n)=>{if(!F)return;const x=sigue(F,i,s,1);F=x.cad?mirar(J,x.cad.g,n+1):null;});return F;}
// si la jugada ya terminó (se cerró el juego después de elegir), qué pasó; si no, null
function queda(J){let F=mirar(J,cual(J),0),A=[];for(const[n,[i,s]]of(J.h||[]).entries()){const x=sigue(F,i,s,1);if(!x.cad)return junta(x.r,A);A.push(x.r);F=mirar(J,x.cad.g,n+1);}return null;}
// lo que sumaste en los pasos de antes
function junta(r,A){if(!A.length)return r;const s=k=>A.reduce((t,x)=>t+(x[k]||0),0);return{...r,nota:+((r.nota||0)+s('nota')*.700).toFixed(2),tec:(r.tec||0)+Math.min(3,s('tec')),hin:(r.hin||0)+Math.min(6,s('hin')),pier:(r.pier||0)+s('pier'),pasos:A.length+1};}
async function trae(){if(!G){const r=await fetch('jugadas.json'),l=await r.json();G=l.concat(l.flatMap(g=>['a','m','g'].map(m=>gira(g,m)).filter(Boolean)));}return G.length;}
function armaJ(o){
  const l=o.tipo==='defensa'?(o.puesto==='ARQ'?['golero']:['defensa']):o.tipo==='ataque'?(PU[o.puesto]||['volante']).filter(p=>p!=='defensa'):PU[o.puesto]||['volante'],pu=(l.length?l:['volante'])[Math.floor(Math.random()*Math.max(1,l.length))],T=G.filter(g=>g.puesto===pu),ev=(o.evita||[]).map(base),L=T.filter(g=>!ev.includes(base(g.id)));
  // si ya salieron todas, una de las que salieron hace más tiempo: nunca la última
  const g=L.length?L[Math.floor(Math.random()*L.length)]:T.slice().sort((a,b)=>ev.lastIndexOf(base(a.id))-ev.lastIndexOf(base(b.id)))[Math.floor(Math.random()*Math.min(3,T.length))],s=l=>(l||[]).map(({nom,num,pos,nv})=>({nom,num,pos,nv}));
  const J={id:g.id,pu,sem:Math.floor(Math.random()*2147483647),o:{yo:o.yo,mio:o.mio,riv:o.riv,comp:s(o.comp),rivs:s(o.rivs),dif:o.dif||0,piernas:o.piernas??1}};
  J.op=ops(foto(J));return J;
}
const ops=F=>F.op.map(({t,q,qn,v,p,dif,ic,c,g,gc,k})=>({t,q,qn,v,p:+p.toFixed(3),dif,ic:`<svg viewBox="0 0 52 34" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${JC.IC[ic]||''}</svg>`,c,g:g||0,gc:gc||0,k}));
const resuelve=(J,i,sale)=>sigue(mirar(J,cual(J),0),i,sale).r;
/* --- lo que se dibuja sobre el pasto mientras elegís --- */
function trazos(F,P){
  const{A,yo,op}=F,Y=A[yo].p,o=[],t=(ps,c,k)=>JC.trazo(P,ps,c,k),m=(ps,c,k)=>JC.marca(P,ps,c,k),am=ps=>JC.amenaza(P,ps),u=(a,b)=>{const d=hy(b[0]-a[0],b[1]-a[1])||1;return[(b[0]-a[0])/d,(b[1]-a[1])/d];},al=(a,b,k)=>{const v=u(a,b);return[a[0]+v[0]*k,a[1]+v[1]*k];},cur=(a,b,k)=>{const v=u(a,b),n=[-v[1],v[0]],c=[(a[0]+b[0])/2+n[0]*k,(a[1]+b[1])/2+n[1]*k];return JC.bez(a,c,b);};
  const c=F.c!=null?A[F.c].p:null,pr=F.po&&F.po.prim?F.py:Y;let fondo='';
  if(c){fondo+=am([al(c,[0,0],1.300),al([0,0],c,F.arq?3:9)]);const X=F.pel||(F.m!=null?A[F.m]:null);if(X)fondo+=am(cur(al(c,X.p,1.300),al(X.p,c,1.300),1.500));}
  for(const x of op){let h='';const ini=q=>al(pr,q,1.900);
    if(x.k==='tiro'){const b=[-.100,x.a[1]];h=t(cur(ini(b),b,hy(...pr)*.080*(pr[1]>0?-1:1)),x.c,x.pica?'aire':'tiro');}
    else if(x.R){const b=[x.R[0],x.R[1]],air=x.k==='centro'||x.k==='cambio',d=hy(b[0]-pr[0],b[1]-pr[1]);h=t(air?cur(ini(b),b,d*.140*(pr[1]>0?-1:1)):[ini(b),al(pr,b,(1.900+d)/2),b],x.c,air?'aire':'pase');}
    else if(['encara','pica','para','arq'].includes(x.k)){const ar=x.k==='arq',g=ar?[2,pr[1]*.200]:[-5,pr[1]*.350],v=u(pr,g),r=x.r!=null?A[x.r].p:al(pr,g,4),s=((r[0]-pr[0])*-v[1]+(r[1]-pr[1])*v[0])>0?-1:1,pa=[r[0]-v[1]*s*2,r[1]+v[0]*s*2],f=ar?[Math.min(-.4,pa[0]+2.200),pa[1]*.850]:al(pa,[-5,pa[1]*.300],4.500);h=t([al(pr,pa,1.900),pa,f],x.c,'encara');}
    else if(x.k==='aguanta'){const v=u([0,0],pr),n=[-v[1],v[0]];h=m([[pr[0]-v[0]*1.800-n[0]*1.500,pr[1]-v[1]*1.800-n[1]*1.500],[pr[0]-v[0]*1.800+n[0]*1.500,pr[1]-v[1]*1.800+n[1]*1.500]],x.c,'linea');}
    else if(x.k==='traba')h=t(cur(al(Y,c,1.600),al(c,Y,1.500),.700),x.c,'tiro');
    else if(x.k==='barre')h=t(cur(al(Y,c,1.600),al(c,Y,1.500),-1.600),x.c,'barrida');
    else if(x.k==='tapa'){const M=A[x.m].p,q=[c[0]+(M[0]-c[0])*.500,c[1]+(M[1]-c[1])*.500];h=m([al(Y,q,1.600),[(Y[0]+q[0])/2,(Y[1]+q[1])/2],q],x.c,'muro');}
    else if(x.k==='espera'){const v=u(c,[0,0]),q=[c[0]+v[0]*5.500,c[1]+v[1]*5.500],n=[-v[1],v[0]];h=m([[q[0]-n[0]*1.900,q[1]-n[1]*1.900],[q[0]+n[0]*1.900,q[1]+n[1]*1.900]],x.c,'linea');}
    else if(x.k==='achica')h=m([al(Y,c,1.700),al(Y,c,Math.min(8,hy(c[0]-Y[0],c[1]-Y[1])*.550))],x.c,'pasos');
    else if(x.k==='descuelga'){const q=[-6,cl(c[1]*.150,-4,4)];h=m([al(Y,q,1.700),al(Y,q,6)],x.c,'pasos');}
    else if(x.k==='punos')h=t(cur([-3,Y[1]+(c[1]>0?-1:1)*1.500],[-11,(c[1]>0?-1:1)*5],.600),x.c,'pase');
    else if(x.k==='palo'){const s=x.lado;h=t(cur([Y[0]*.700,Y[1]+s*1.500],[-.700,s*3.500],.600),x.c,'pase');}
    else if(x.k==='linea')h=m([[-.700,-2.900],[-.700,2.900]],x.c,'linea');
    o.push(h);}
  return{fondo,o};
}
const letra=(x,y,t,k)=>`<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" text-anchor="middle" font-size="${(14*k).toFixed(2)}" font-weight="700" fill="#fff" stroke="#0B2A1E" stroke-width="${(3.200*k).toFixed(2)}" stroke-linejoin="round" paint-order="stroke">${esc(t)}</text>`;
const botones=O=>O.map((x,i)=>`<button class="btn" data-jug="${i}" style="--c:${x.c}">${x.ic}<span><b class="${x.t.length>21?'xl':x.t.length>16?'l':''}">${esc(x.t)}</b><small${(x.dif+x.qn).length>17?' class="l"':''}><em>${x.dif}</em>, ${x.q==='ref'?'tus reflejos son':'tu '+x.qn+' es'} ${x.v}</small></span></button>`).join('');
/* --- en pantalla --- */
function monta(el,J,c={}){
  saca();J.h=J.h||[];let F=foto(J),T=F.T,O=ops(F);const iz=!F.ata,D=campoDe(iz),P=D.P,K=camisetas(J.o),q0=J.o.mio?.col?.map(hex)||['#C6F04D','#172548'],q1=J.o.riv?.col?.map(hex)||['#F2F4F8','#26324A'];
  el.innerHTML=`<div class="ptd jg jgviva jv-mira"><canvas class="pr-li" role="img" aria-label="Tu jugada en la cancha"></canvas><svg class="pr-ge" aria-hidden="true"></svg>${c.cab||''}<div class="jg-op an">${botones(O)}</div><div class="jg-fr" role="status"><div class="jg-fo"><i class="jg-f1"></i><i class="jg-f2"></i></div><div class="jg-tx"></div></div><div class="jg-ga"></div><button class="btn prim pr-sig" data-jug="sigue">Seguir</button></div>`;
  const R=el.firstChild,$=s=>R.querySelector(s),cv=$('.pr-li'),sv=$('.pr-ge'),L=mjLienzo(cv,{P,cancha:D.cancha,red:JC.red,palos:JC.palos,W,H:390,HM});L.mide();
  const viste=j=>{j.actores.forEach((a,i)=>{const q=F.A[i];if(q.num)a.base.num=q.num;if(a.yo){const k=CARAS[(J.o.yo?.cara||0)%CARAS.length];Object.assign(a.base,{piel:k[0],som:k[1],pelo:k[2],cor:k[3]});}});return j;};
  const CAM=()=>({H:HM,asp:L.asp,z0:2.750,z1:3.400});
  // la primera parte: lo que pasó de verdad hasta que te toca
  const g=F.g,g0={...g,dura:Math.min(g.dura,T+.900),pel:g.pel.filter(s=>s.t0<T+.900).map(s=>({...s})),golero:null,toques:[],fin:'sigue'};let base=arma(viste(lista(g0,K)));base.C=camara(base,P,CAM());
  // la cámara de decidir: entra todo lo que importa, entre el marcador y los botones
  const fija=()=>{const cw=cv.getBoundingClientRect(),k=cw.width/W||1,ar=(R.querySelector('.pt-m')?.getBoundingClientRect().bottom||60)-cw.top+24,ab=cw.bottom-$('.jg-op').getBoundingClientRect().top+24,pts=[];const pon=(q,z=0)=>{const p=P(q[0],q[1],z);pts.push(p);};const Y=F.A[F.yo].p;pon(Y);pon(Y,3.400);if(F.c!=null){pon(F.A[F.c].p,2.800);pon(F.A[F.c].p);}
      for(const x of F.op){if(x.m!=null){pon(F.A[x.m].p,3.600);pon(F.A[x.m].p);}if(x.R)pon(x.R);if(x.r!=null)pon(F.A[x.r].p,3.200);if(x.k==='tiro'){pon([0,-3.700],0);pon([0,3.700],2.500);}}if(F.c!=null&&hy(...F.A[F.c].p)<27||F.arq){pon([0,-3.700]);pon([0,3.700],2.500);}
      const x0=Math.min(...pts.map(p=>p[0]))-26,x1=Math.max(...pts.map(p=>p[0]))+26,y0=Math.min(...pts.map(p=>p[1]))-8,y1=Math.max(...pts.map(p=>p[1]))+20,hv=W*L.asp,z=cl(Math.min(W/(x1-x0),(hv-(ar+ab)/k)/(y1-y0)),Math.max(1,hv/HM),3),w=W/z,h=hv/z,cy=(y0+y1)/2+((ab-ar)/k/2)/z;return[cl((x0+x1)/2,w/2,W-w/2),cl(cy,h/2,Math.max(h/2,HM-h/2)),z];};
  let fj=fija();const caja=v=>{const w=W/v[2],h=W*L.asp/v[2];return`${(v[0]-w/2).toFixed(2)} ${(v[1]-h/2).toFixed(2)} ${w.toFixed(2)} ${h.toFixed(2)}`;};
  // los trazos se pintan en el pasto, por debajo de los futbolistas
  const cinta=(h,c)=>{const l=[...h.matchAll(/ d="([^"]*)"/g)].map(m=>m[1]),n=l.length>1?l.length/2:0;return{p:new Path2D(l.slice(n).join('')),c,s:n>0,a:0};},pinceles=()=>{const z=trazos(F,P);return[z.o.map((h,i)=>cinta(h,F.op[i].c)),(z.fondo.match(/<path[^>]*>/g)||[]).map(h=>({...cinta(h,'#fff'),o:.720}))];};let[TZ,AM]=pinceles();
  const antes=g=>{for(const q of[...AM,...TZ]){const a=q.a*(q.o||1);if(a<.010)continue;if(q.s){g.save();g.translate(0,1.600);g.globalAlpha=a*.350;g.fillStyle='#06140E';g.fill(q.p);g.restore();}g.globalAlpha=a;g.fillStyle=q.c;g.fill(q.p);}g.globalAlpha=1;};
  const nombres=()=>{const b=cv.getBoundingClientRect(),k=(W/fj[2])/(b.width||W)*(b.width>1000?1.250:1),o=[],caj=[],ya=new Set(),pon=(i,ab)=>{if(i==null||ya.has(i)||!F.A[i].nom)return;ya.add(i);const p=P(...F.A[i].p,ab?0:2.350),an=F.A[i].nom.length*4*k;let x=p[0],y=ab?p[1]+p[2]*.560+13*k:p[1]-3*k;for(let n=0;n<4;n++){const c=caj.find(c=>Math.abs(c[0]-x)<c[2]+an&&Math.abs(c[1]-y)<14*k);if(!c)break;y=c[1]-15*k;}caj.push([x,y,an]);o.push(letra(x,y,F.A[i].nom,k));};pon(F.yo,1);for(const x of F.op){pon(x.m);pon(x.r);}pon(F.c);sv.innerHTML=`<g class="pr-le">${o.join('')}</g>`;};
  nombres();
  const anillo=(g,j)=>{const[x,y,e]=P(j.x,j.y);g.beginPath();g.ellipse(x,y,e*1.050,e*.560,0,0,7);g.fillStyle='rgba(255,255,255,.120)';g.fill();g.strokeStyle='rgba(255,255,255,'+(X.fase==='elige'||X.fase==='mira'?1:.620)+')';g.lineWidth=X.fase==='va'?1.500:2.200;g.stroke();};
  const X=E={R,fase:'mira',vivo:1,L};let t=Math.max(0,T-.950),an=0,Jv=base,sg=null,prom=16,cua=0,dada=0,tel=0,ca0=null,ult=null,sF=null;const PAS=[];(J.h||[]).reduce((f,[i,s],n)=>{const x=sigue(f,i,s,1);PAS.push(x.r);return x.cad&&mirar(J,x.cad.g,n+1);},J.h.length?mirar(J,cual(J),0):null);
  const C=(j,t)=>{const n=cl(t*60,0,j.N-1.001),a=j.C[Math.floor(n)],b=j.C[Math.min(j.N-1,Math.floor(n)+1)],u=n%1;return a.map((v,k)=>v+(b[k]-v)*u);},mezC=(a,b,w)=>a.map((v,k)=>v+(b[k]-v)*w);
  const pinta=()=>{let v=X.fase==='mira'?mezC(C(base,t),fj,su((t-T+.900)/.900)):X.fase==='elige'?fj:mezC(fj,C(Jv,t),su((t-T-.050)/1.100));if(Jv!==base&&X.fase!=='mira'&&X.fase!=='elige'&&!(sg&&sg.cad))v[1]+=W*L.asp/v[2]*.085*su((t-X.tf+.600)/.900);if(ca0&&X.fase==='mira')v=mezC(ca0.v,v,su((t-ca0.t)/.750));ult=v;L.pinta(Jv,t,v,{anillo,antes});if(X.fase!=='fin'&&(X.fase!=='va'||t<T+1))sv.setAttribute('viewBox',caja(v));};
  const clase=k=>{R.className='ptd jg jgviva '+k;};
  // te salió y la jugada sigue: se vuelve a frenar con otras tres opciones
  const otra=()=>{PAS.push(sg.r);F=sF;T=F.T;base=Jv;ca0={v:ult,t};O=ops(F);JE={...J,h:J.h.slice()};[TZ,AM]=pinceles();$('.jg-op').innerHTML=botones(O);sel=-1;tE=-1;for(const k in PRE)delete PRE[k];sg=null;fj=fija();sv.innerHTML='';X.fase='mira';clase('jv-mira');};
  let tE=0,sel=-1,tV=0;const elige=()=>{X.fase='elige';t=T;clase('jv-elige');fj=fija();nombres();tE=performance.now();if(c.quieto){for(const q of[...AM,...TZ])q.a=1;tE=-1;}pinta();if(!c.quieto)setTimeout(()=>prepara(0),420);};
  // aparecen y se van suave; el que elegiste queda un ratito más
  const luz=n=>{if(X.fase==='elige'){const a=su((n-tE)/220);for(const q of[...AM,...TZ])q.a=a;return n-tE<260;}if(sel>=0){for(const q of AM)q.a=Math.min(q.a,1-su((n-tV)/160));TZ.forEach((q,i)=>q.a=Math.min(q.a,1-su((n-tV-(i===sel?420:0))/(i===sel?300:160))));}return true;};
  const entro=()=>{tel=1;const m=sg.r.gol;if(!m)return;c.suena&&c.suena(m>0?'gol':'contra');if(c.marca){const M=R.querySelector('.pt-m'),d=document.createElement('div');d.innerHTML=c.marca(m);const n=d.querySelector('.pt-m');if(M&&n)M.replaceWith(n);}};
  const fin=()=>{X.fase='fin';if(!tel)entro();dada=1;X.r=junta(sg.r,PAS);const r=X.r,go=r.gol===1,en=r.gol===-1,q=en?q1:q0;const fr=$('.jg-fr');fr.style.setProperty('--c1',q[0]);fr.style.setProperty('--c2',q[1]||q[0]);$('.jg-tx').innerHTML=`<strong class="${r.tit.length>24?'l':''}">${esc(r.tit)}</strong><p>${esc(r.tx)}</p>`;const ch=(n,v)=>v?`<span>${n} <b class="${v<0?'me':''}">${v>0?'+'+v:'−'+-v}</b></span>`:'';$('.jg-ga').innerHTML=ch('El técnico',r.tec)+ch('La hinchada',r.hin)+(r.tarjeta?`<span>${r.tarjeta==='ro'?'Roja':'Amarilla'} <i class="tj ${r.tarjeta}"></i></span>`:'');clase('jv-fin '+(go?'jv-gol':en?'jv-con':'jv-sin'));};
  // lo que se escucha: cada toque a la pelota según lo fuerte que sale, el "uh" cuando no entra y el pito en la falta
  let tO=t;const oye=()=>{if(!c.suena||c.quieto)return;const a=tO,b=t;tO=t;if(b<=a||b-a>.300)return;const en=q=>q>a&&q<=b;
    for(const s of Jv.pelota)if(s.pie!=null&&s.a&&en(s.t0)){const A=Jv.actores[s.pie],q=Jv.pelota.find(z=>z.t0<s.t0&&Math.abs(z.t1-s.t0)<.060&&z.a),d=q?hy(s.a[0]-q.a[0],s.a[1]-q.a[1]):0,v=s.vel||(d||12)/Math.max(.100,s.t1-s.t0);c.suena(v>13?'patea':'toca',{v:v>13?cl(v/22,.700,1):.900,vel:.940+(s.t0*7%1)*.120});}
    if(sg&&!sg.cad&&X.fase!=='mira'){const f=sg.g.fin,e=sg.g.ev;if(e!=null&&en(e+.120)){if(f==='falta')c.suena('falta');else if(/^(atajado|afuera|tapado|palo)$/.test(f))c.suena('uh',{riv:!F.ata,ya:1});}}};
  const paso=n=>{if(!X.vivo)return;const re=tE>=0&&X.fase!=='mira'&&luz(n);if(an&&X.fase!=='elige'){const d=Math.min(n-an,60);prom+=(d-prom)*.100;let k=1;if(X.fase==='mira')k=cl(.120+(T-t)/.320,.120,1);else if(X.fase==='va')k=cl(.250+(t-T)/.260,.250,1);t+=d/1000*k;oye();
      if(++cua>25&&prom>22){L.baja();prom=16;cua=0;}
      if(X.fase==='mira'&&t>=T)elige();
      else if(X.fase==='va'&&sg.cad){if(t>=Math.max(T+.800,sg.cad.t-1.050))otra();}
      else if(X.fase==='va'||X.fase==='fin'){if(!tel&&Jv.gol!=null&&t>=Jv.gol)entro();
        if(!dada&&t>=X.tf)fin();}}
    an=n;if(X.fase==='elige'?re:(t<=Jv.dura+.050||X.fase==='va'))pinta();if(X.fase==='fin'&&t>Jv.dura)return;requestAnimationFrame(paso);};
  // mientras pensás se van preparando las seis continuaciones, de a una: así al tocar arranca enseguida
  let JE={...J,h:J.h.slice()};const PRE={},lista6=(i,s)=>PRE[i+(s?'s':'n')]??=(()=>{const q=sigue(foto(JE),i,s,1);return{s:q,f:q.cad?mirar(J,q.cad.g,JE.h.length+1):null,j:arma(viste(lista(q.g,K)))};})();
  const prepara=n=>{if(!X.vivo||X.fase!=='elige'||n>5)return;lista6(n%3,n<3);setTimeout(()=>prepara(n+1),90);};
  const juega=i=>{if(X.fase!=='elige')return;sel=i;tV=performance.now();const sale=c.suerte?!!c.suerte(i,O[i].p,J.h.length):Math.random()<O[i].p;J.h.push([i,sale?1:0]);X.fase='pre';clase('jv-va jv-va'+i);c.elige&&c.elige(i);
    setTimeout(()=>{if(!X.vivo)return;const z=lista6(i,sale);sg=z.s;sF=z.f;if(c.quieto){if(sg.cad){Jv=z.j;Jv.C=camara(Jv,P,CAM());t=sg.cad.t;ult=C(Jv,t);otra();elige();return;}Jv=z.j;Jv.C=camara(Jv,P,CAM());t=Math.min(Jv.dura,(Jv.gol??Jv.dura-1)+.500);X.fase='va';X.tf=t;L.pinta(Jv,t,C(Jv,t),{anillo});fin();return;}
      Jv=z.j;Jv.de={J:base,t:T};Jv.C=camara(Jv,P,CAM());const ev=sg.g.golero?sg.g.golero.t:0;X.tf=Math.min(Jv.dura-.500,Math.max(Jv.gol!=null?Jv.gol+.550:0,ev+.650,Jv.dura-1.450));t=T;an=0;X.fase='va';},130);};
  R.addEventListener('click',e=>{const b=e.target.closest('[data-jug]');if(!b)return;e.stopPropagation();if(b.dataset.jug==='sigue'){if(X.fase==='fin'){const r=X.r;c.fin&&c.fin(r);}return;}juega(+b.dataset.jug);});
  X.re=()=>{L.mide();base.C=camara(base,P,CAM());if(Jv!==base)Jv.C=camara(Jv,P,CAM());fj=fija();nombres();pinta();};addEventListener('resize',X.re);
  try{document.fonts.load('800 17px "Saira Condensed"','0123456789').then(()=>{mj2d.CIF&&Object.keys(mj2d.CIF).forEach(k=>delete mj2d.CIF[k]);});}catch(e){}
  if(c.quieto){t=T;elige();}else requestAnimationFrame(paso);
  X.pr={ir:(q,fa)=>{t=q;if(fa)X.fase=fa;pinta();},juega,F,base:()=>base,Jv:()=>Jv,sg:()=>sg,elige};return X;
}
function saca(){if(!E)return;E.vivo=0;removeEventListener('resize',E.re);const p=E.R.parentNode;if(p)p.innerHTML='';E=null;}
const css=document.createElement('style');css.textContent=mjCss;document.head.appendChild(css);
window.Jugadas={lista:trae,arma:armaJ,monta,resuelve,queda,saca,_foto:foto,_G:()=>G,_K:camisetas,_P:iz=>campoDe(iz).P};
})();
