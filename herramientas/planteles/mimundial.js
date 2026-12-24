/* ---------- Mi jugador: las eliminatorias, la copa del continente y el Mundial ----------
   Todo gira en ciclos de cuatro años. S.mj.ci = {w (año del Mundial), c (confederación), anf (anfitriones), eq, fx (jornadas: [local, visita, gl, gv]),
   V (en qué ventana cae cada par de jornadas), h (última ventana cerrada), cl ('si' | 'rep' | 'no'), rp {r, res} repechaje, cc y mu (torneos)}.
   Cada año tiene 4 ventanas (slFechas); la ventana n del ciclo es (año - (w - 3)) * 4 + n. La copa del continente cae en la 5 y el Mundial en la 13.
   Un torneo: {k, n (nombre), y, g: [{eq, fx: 3 jornadas}], st (jornadas de grupo jugadas), ko: [rondas de [a, b, ga, gb, pa, pb]], camp}.
   Los partidos de tu selección, si estás convocado, se juegan de verdad (misel.js) y acá se anota el resultado. El resto se sortea. */
const CI_ANF={2026:['USA','MEX','CAN'],2030:['ESP','POR','MAR','URU','ARG','PAR'],2034:['KSA']},CI_CUPO={S:6,E:16,F:9,A:9,N:6},
  CI_CC={S:['Copa América',16],E:['Eurocopa',24],F:['Copa África',24],A:['Copa Asia',24],N:['Copa Oro',16]},CI_PASAN={48:32,24:16,16:8,8:4,4:2};
const ciCo=p=>SEL_CONF[p]==='O'?'A':SEL_CONF[p]; // Nueva Zelanda juega en Asia: es la única de Oceanía que hay
const ciTodos=()=>Object.keys(SEL_COL).filter(p=>NACION[p]&&SEL_CONF[p]),ciMez=L=>{L=L.slice();for(let i=L.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[L[i],L[j]]=[L[j],L[i]];}return L;};
const ciPoi=l=>{let k=0,x=Math.exp(-l),s=x;const u=Math.random();while(u>s&&k<9){k++;x*=l/k;s+=x;}return k;};
const ciRes=(a,b,loc=0)=>{const d=(slNv0(a)-slNv0(b)+loc*2.5)*.036;return[ciPoi(Math.min(5.5,1.3*Math.exp(d))),ciPoi(Math.min(5.5,1.3*Math.exp(-d)))];};
const ciPen=()=>{const r=[[4,2],[5,4],[3,2],[4,3],[3,1],[5,3],[4,1]][Math.floor(Math.random()*7)];return Math.random()<.5?r:[r[1],r[0]];};
const ciGana=f=>f[2]===f[3]?f[4]>f[5]?f[0]:f[1]:f[2]>f[3]?f[0]:f[1];
function ciTabla(eq,fx){
  const T=Object.fromEntries(eq.map(p=>[p,{p,pj:0,dg:0,gf:0,pt:0}]));for(const f of fx.flat()){if(f[2]==null)continue;const A=T[f[0]],B=T[f[1]],d=f[2]-f[3];A.pj++;B.pj++;A.dg+=d;B.dg-=d;A.gf+=f[2];B.gf+=f[3];if(d>0)A.pt+=3;else if(d<0)B.pt+=3;else{A.pt++;B.pt++;}}
  return Object.values(T).sort((a,b)=>b.pt-a.pt||b.dg-a.dg||b.gf-a.gf||slNv0(b.p)-slNv0(a.p)||(a.p<b.p?-1:1));
}
function ciTodosContra(eq){ // ida y vuelta
  const L=ciMez(eq),n=L.length,R=[];for(let r=0;r<n-1;r++){const f=[];for(let i=0;i<n/2;i++){const a=L[i],b=L[n-1-i];f.push((i||r)%2?[b,a,null,null]:[a,b,null,null]);}R.push(f);L.splice(1,0,L.pop());}
  return[...R,...R.map(f=>f.map(x=>[x[1],x[0],null,null]))];
}
function ciNueva(w){
  const p=S.mj.p,c=ciCo(p),N=ciTodos().filter(q=>ciCo(q)===c).sort((a,b)=>slNv0(b)-slNv0(a)),L=ciTodos().sort((a,b)=>slNv0(b)-slNv0(a));let eq,V;
  if(c==='S'){eq=N;V=[0,1,2,3,4,6,7,8,9];}
  else{const G=Math.max(1,Math.floor(N.length/6));let mi=Math.floor(N.indexOf(p)/G);if(mi>5)mi=5;eq=[];for(let i=0;i<6;i++){if(i===mi)eq.push(p);else{const B=N.slice(i*G,(i+1)*G).filter(q=>q!==p);eq.push(B[Math.floor(Math.random()*B.length)]);}}V=[6,7,8,9,10];}
  if(eq.length%2)eq=eq.slice(0,-1);return{w,c,anf:CI_ANF[w]||[L[hash('mundial'+w)%24]],eq,fx:ciTodosContra(eq),V,h:-1,cl:'',rp:null,cc:null,mu:null};
}
function ciDe(){const M=S.mj;if(!M.ci||S.year>M.ci.w){let w=S.year;while(w%4!==2)w++;if(M.ci&&M.ci.mu)(M.muH=M.muH||[]).push([M.ci.w,M.ci.mu.camp,torHasta(M.ci.mu,M.p)]);M.ci=ciNueva(w);}return M.ci;}
// quién está entrando al Mundial con la tabla como va: los anfitriones ya están, y el siguiente juega el repechaje
function ciEstado(ci,T=ciTabla(ci.eq,ci.fx)){const o={};let n=ci.c==='S'?6:1;for(const x of T)if(ci.anf.includes(x.p)){o[x.p]='cl';n--;}if(ci.c!=='S')n=1;let rp=0;for(const x of T){if(o[x.p])continue;if(n>0){o[x.p]='cl';n--;}else if(!rp){o[x.p]='rp';rp=1;}}return o;}
const ciJor=(ci,i)=>{for(const f of ci.fx[i]||[])if(f[2]==null)[f[2],f[3]]=ciRes(f[0],f[1],1);};
function ciClasifica(ci){
  const p=S.mj.p,e=ciEstado(ci)[p];ci.cl=e==='cl'?'si':e==='rp'?'rep':'no';
  if(ci.cl==='rep'){const V=ciTodos().filter(q=>ciCo(q)!==ci.c&&ciCo(q)!=='E'&&!ci.anf.includes(q)).map(q=>[q,Math.exp(-Math.pow((slNv0(q)-75)/4,2))]);ci.rp={r:pvSorteo(V),res:[null,null]};}
}
function ciRepCierra(ci){const R=ci.rp;R.res=R.res.map((r,i)=>r||(i?ciRes(S.mj.p,R.r):ciRes(S.mj.p,R.r,.4)));const a=R.res[0][0]+R.res[1][0],b=R.res[0][1]+R.res[1][1];if(a===b&&!R.pen)R.pen=ciPen();ci.cl=a>b||a===b&&R.pen[0]>R.pen[1]?'si':'no';}
/* --- los torneos --- */
function ciArma(ci,k){
  const p=S.mj.p,az=q=>slNv0(q)+gauss()*3,ord=L=>L.map(q=>[az(q),q]).sort((a,b)=>b[0]-a[0]).map(x=>x[1]);let E=[];
  if(k==='cc'){const L=ciTodos().filter(q=>ciCo(q)===ci.c);const n=[24,16,8,4].find(n=>n<=CI_CC[ci.c][1]&&n<=(ci.c==='S'?16:L.length));E=ci.c==='S'?[...L,...ord(ciTodos().filter(q=>ciCo(q)==='N')).slice(0,n-L.length)]:ord(L).slice(0,n);}
  else{const no=new Set(ci.eq);if(ci.c==='S'){const e=ciEstado(ci);E=ci.eq.filter(q=>e[q]==='cl');}else{const e=ciEstado(ci);E=ci.eq.filter(q=>e[q]==='cl'&&q!==p);}
    if(ci.cl==='si'&&!E.includes(p))E.push(p);for(const a of ci.anf)if(!E.includes(a))E.push(a);
    for(const c in CI_CUPO){let n=CI_CUPO[c]-E.filter(q=>ciCo(q)===c).length;for(const q of ord(ciTodos().filter(q=>ciCo(q)===c&&!no.has(q))))if(n>0&&!E.includes(q)){E.push(q);n--;}}
    for(const q of ord(ciTodos().filter(q=>ciCo(q)!=='E'&&!no.has(q))))if(E.length<48&&!E.includes(q))E.push(q);E=E.slice(0,48);if(ci.cl==='si'&&!E.includes(p))E[47]=p;if(E.length<48){E=E.filter(q=>q!==p).slice(0,ci.cl==='si'?23:24);if(ci.cl==='si')E.push(p);}}
  // cuatro bombos y, dentro de lo posible, sin juntar a los del mismo continente
  E.sort((a,b)=>slNv0(b)-slNv0(a));const G=E.length/4,g=Array.from({length:G},()=>[]);
  for(let b=0;b<4;b++){const B=E.slice(b*G,(b+1)*G);let me=null,mv=99;for(let t=0;t<60&&mv;t++){const X=ciMez(B),v=X.reduce((s,q,i)=>s+Math.max(0,g[i].filter(z=>ciCo(z)===ciCo(q)).length-(ciCo(q)==='E'&&G>8?1:0)),0);if(v<mv){mv=v;me=X;}}me.forEach((q,i)=>g[i].push(q));}
  return{k,n:k==='mu'?'Mundial '+ci.w:CI_CC[ci.c][0]+' '+(ci.w-2),y:k==='mu'?ci.w:ci.w-2,st:0,ko:[],camp:null,g:g.map(e=>({eq:e,fx:[[[e[0],e[1],null,null],[e[2],e[3],null,null]],[[e[0],e[2],null,null],[e[3],e[1],null,null]],[[e[3],e[0],null,null],[e[1],e[2],null,null]]]}))};
}
const torEsta=(t,p)=>!!t&&t.g.some(g=>g.eq.includes(p)),torGr=(t,p)=>t.g.findIndex(g=>g.eq.includes(p));
function torPasan(t){const T=t.g.map(g=>ciTabla(g.eq,g.fx)),n=CI_PASAN[t.g.length*4],o=(a,b)=>b.pt-a.pt||b.dg-a.dg||b.gf-a.gf||slNv0(b.p)-slNv0(a.p),L=[T.map(x=>x[0]).sort(o),T.map(x=>x[1]).sort(o),T.map(x=>x[2]).sort(o)].flat().slice(0,n).map(x=>x.p);return L;}
function torCruces(t){ // el mejor primero contra el último que pasó, y así. Sin repetir el rival del grupo
  const L=torPasan(t),n=L.length;let o=[0];while(o.length<n){const m=o.length*2;o=o.flatMap(x=>[x,m-1-x]);}const gr=p=>torGr(t,p);
  for(let i=0;i<n/2;i++){const j=n-1-i;if(gr(L[i])===gr(L[j]))for(const d of[1,-1,2,-2,3,-3]){const q=j+d;if(q<n/2||q>=n)continue;const r=n-1-q;if(gr(L[i])!==gr(L[q])&&gr(L[r])!==gr(L[j])){[L[j],L[q]]=[L[q],L[j]];break;}}}
  const R=[];for(let i=0;i<n;i+=2)R.push([L[o[i]],L[o[i+1]],null,null]);t.ko=[R];
}
function torAvanza(t){ // cierra lo que falta de la fecha de grupos o de la ronda, y arma la que sigue
  if(t.camp)return;if(t.st<3){for(const g of t.g)for(const f of g.fx[t.st])if(f[2]==null)[f[2],f[3]]=ciRes(f[0],f[1]);if(++t.st===3)torCruces(t);return;}
  const R=t.ko[t.ko.length-1];for(const f of R)if(f[2]==null){[f[2],f[3]]=ciRes(f[0],f[1]);if(f[2]===f[3])[f[4],f[5]]=ciPen();}
  if(R.length===1){t.camp=ciGana(R[0]);return;}const N=[];for(let i=0;i<R.length;i+=2)N.push([ciGana(R[i]),ciGana(R[i+1]),null,null]);t.ko.push(N);
}
const torTodo=t=>{while(!t.camp)torAvanza(t);};
const torMio=(t,p)=>t.camp?null:t.st<3?(t.g[torGr(t,p)]||{fx:[]}).fx.length&&t.g[torGr(t,p)].fx[t.st].find(f=>f[2]==null&&(f[0]===p||f[1]===p))||null:t.ko[t.ko.length-1].find(f=>f[2]==null&&(f[0]===p||f[1]===p))||null;
const TOR_R={16:'Dieciseisavos',8:'Octavos',4:'Cuartos',2:'Semis',1:'Final'},TOR_D={16:'Jugar los dieciseisavos',8:'Jugar los octavos',4:'Jugar los cuartos',2:'Jugar la semifinal',1:'Jugar la final'};
function torHasta(t,p){if(!torEsta(t,p))return'No estuvo';if(t.camp===p)return'Campeón';let u=null;for(const R of t.ko)if(R.some(f=>f[0]===p||f[1]===p))u=R.length;return u?u===1?'Subcampeón':TOR_R[u]:'Grupos';}
/* --- las ventanas --- */
const ciW=(ci,y,q)=>(y-(ci.w-3))*4+q;
function ciCierraV(ci,w){
  const i=ci.V.indexOf(w);if(i>=0){ciJor(ci,2*i);ciJor(ci,2*i+1);if(i===ci.V.length-1&&!ci.cl)ciClasifica(ci);}
  if(w===11&&ci.rp)ciRepCierra(ci);if(w===5){ci.cc=ci.cc||ciArma(ci,'cc');torTodo(ci.cc);}if(w===13){ci.mu=ci.mu||ciArma(ci,'mu');torTodo(ci.mu);}ci.h=w;
}
const ciPasa=(ci,w)=>{while(ci.h<w)ciCierraV(ci,ci.h+1);};
function ciVentana(ci,w){const p=S.mj.p;if(ci.V.includes(w))return ci.eq.includes(p)?'el':'am';if(w===11&&ci.rp)return'rep';if(w===5){ci.cc=ci.cc||ciArma(ci,'cc');return torEsta(ci.cc,p)?'cc':'am';}if(w===13){ci.mu=ci.mu||ciArma(ci,'mu');return torEsta(ci.mu,p)?'mu':'no';}return'am';}
// el próximo partido de tu selección en esta ventana: {r, loc, n (neutral), d (cuándo)}
function ciProx(s){
  const ci=S.mj.ci,p=S.mj.p;if(s.k==='el'){const j=2*ci.V.indexOf(s.w)+s.i;if(s.i>1)return null;const f=ci.fx[j].find(f=>f[0]===p||f[1]===p);return{r:f[0]===p?f[1]:f[0],loc:f[0]===p,d:s.i?'Martes':'Jueves'};}
  if(s.k==='rep')return s.i>1?null:{r:ci.rp.r,loc:s.i===1,d:s.i?'La vuelta':'La ida'};
  const t=ci[s.k],f=torMio(t,p);if(!f)return null;const r=f[0]===p?f[1]:f[0],an=t.k==='mu'?ci.anf:[],yo=an.includes(p),el=an.includes(r);return{r,loc:yo===el?f[0]===p:yo,n:yo===el,d:t.st<3?`Fecha ${t.st+1} del grupo`:TOR_R[t.ko[t.ko.length-1].length]};
}
function ciAnota(s,x){ // x.res = [los míos, los de ellos]
  const ci=S.mj.ci,p=S.mj.p,[a,b]=x.res;
  if(s.k==='el'){const j=2*ci.V.indexOf(s.w)+s.i,f=ci.fx[j].find(f=>f[0]===p||f[1]===p);[f[2],f[3]]=f[0]===p?[a,b]:[b,a];ciJor(ci,j);if(s.i===1&&s.w===ci.V[ci.V.length-1])ciClasifica(ci);}
  else if(s.k==='rep'){ci.rp.res[s.i]=[a,b];if(s.i===1){const q=ci.rp.res;if(q[0][0]+a===q[0][1]+b)x.pen=ci.rp.pen=ciPen();ciRepCierra(ci);}}
  else{const t=ci[s.k],f=torMio(t,p),l=f[0]===p;[f[2],f[3]]=l?[a,b]:[b,a];if(t.st>=3&&a===b){x.pen=ciPen();[f[4],f[5]]=l?x.pen:[x.pen[1],x.pen[0]];}
    torAvanza(t);if(!torMio(t,p)){torTodo(t);if(t.camp===p){const e=S.mj.se;(e.tit=e.tit||[]).push([t.y,t.n.replace(/ \d+$/,'')]);x.camp=1;}}}
}
/* --- lo que se ve --- */
function sCam(p){const[a,b]=SEL_COL[p]||['#7DB9E8','#fff'],D='M17 6 L6 13 L11 25 L16 22.5 V46 H44 V22.5 L49 25 L54 13 L43 6 C40 10.5 35.5 12.5 30 12.5 S20 10.5 17 6Z',k='sc'+(++figN);return`<svg class="s-cam" viewBox="4 4 52 44" aria-hidden="true"><defs><clipPath id="${k}"><path d="${D}"/></clipPath></defs><path d="${D}" fill="${a}"/><g clip-path="url(#${k})">${SEL_RAYAS.has(p)?[8,17.5,27.5,37.5,47].map(x=>`<rect x="${x}" width="5" height="50" fill="${b}"/>`).join(''):''}<path d="M5 9.500L9.500 26.500L12.500 25.500L8 8ZM55 9.500L50.500 26.500L47.500 25.500L52 8Z" fill="${b}"/><path d="M16 22V47H21C18.500 38 18.500 30 20 20ZM44 22V47H40C42 38 42 30 40.500 20Z" fill="#000" opacity=".13"/></g><path d="M17 6C20 10.500 24.500 12.500 30 12.500S40 10.500 43 6L40.200 5C37.500 8.500 34 9.800 30 9.800S22.500 8.500 19.800 5Z" fill="${b}"/></svg>`;}
const sN=p=>esc(slN(p)),sPts=n=>`${n} ${n===1?'punto':'puntos'}`,sDg=n=>n>0?'+'+n:n<0?'−'+-n:0;
const sCab=(p,t,s,der='',vu='')=>`<header class="s-cab">${vu?`<button class="casa" data-act="${vu}" aria-label="Volver">${MCI('<path d="M15 5l-7 7 7 7"/>')}</button>`:CASA_BTN('tab','inicio','Ir al inicio')}${sCam(p)}<div><h1>${t}</h1><p>${s}</p></div>${der}</header>`;
const sFila=(x,i,yo,c,co='')=>`<div class="s-f${x.p===yo?' yo':''}${co}"><em class="${c}">${i+1}</em><span>${bandera(x.p)}<b>${sN(x.p)}</b></span><span>${x.pj}</span><span>${sDg(x.dg)}</span><strong>${x.pt}</strong></div>`,S_ENC=t=>`<div class="s-f enc"><span></span><span>${t}</span><span>PJ</span><span>Dif</span><span>Pts</span></div>`;
const sFue=(r,a,b,pen)=>pen?`${pen[0]>pen[1]?'Pasaste':'Perdiste'} por penales con ${sN(r)}`:a>b?`Le ganaste a ${sN(r)}`:a<b?`Perdiste con ${sN(r)}`:`Empataste con ${sN(r)}`;
function ciTexto(ci,T){ // [lo grande, lo chico] de tu situación
  const p=S.mj.p,e=ciEstado(ci,T),i=T.findIndex(x=>x.p===p),yo=T[i],fin=!!ci.cl,dif=(q,t,z)=>{const d=q.pt-yo.pt;return d>0?[`A ${sPts(d)} ${t}`,z]:[`A un gol ${t}`,z];};if(ci.anf.includes(p))return['Ya estás en el Mundial',`${sN(p)} es anfitrión. Esto se juega igual`];
  if(fin)return ci.cl==='si'?['¡Al Mundial!',ci.rp?'Entraste por el repechaje':'Clasificaron directo']:ci.cl==='rep'?['Van al repechaje',`Contra ${sN(ci.rp.r)}, ida y vuelta`]:['Afuera del Mundial',ci.rp?'No alcanzó en el repechaje':'Habrá que esperar cuatro años'];
  if(!yo.pj)return['Arrancan las eliminatorias',ci.c==='S'?`${T.filter(x=>e[x.p]==='cl').length} van al Mundial`:'El primero va al Mundial'];
  if(e[p]==='cl'){const q=T.slice(i+1).find(x=>e[x.p]!=='cl'),d=q?yo.pt-q.pt:0;return['Hoy estás clasificando',d>0?`${sPts(d)} arriba de ${sN(q.p)}`:'Por diferencia de gol'];}
  const cl=T.filter(x=>e[x.p]==='cl'&&!ci.anf.includes(x.p)),u=cl[cl.length-1];if(e[p]==='rp')return dif(u,'de clasificar','Hoy irías al repechaje');const r=T.find(x=>e[x.p]==='rp');return dif(r,'del repechaje','Hoy te quedás afuera');
}
function vElim(ci,s,bot,vu){
  const p=S.mj.p,T=ciTabla(ci.eq,ci.fx),e=ciEstado(ci,T),x=s&&s.ps[s.i],[a,b]=ciTexto(ci,T),n=ci.fx.filter(j=>j.every(f=>f[2]!=null)).length,pos=q=>{const i=T.findIndex(x=>x.p===q);return i<0?'':`${i+1}.º, ${sPts(T[i].pt)}`;},rep=s&&s.k==='rep'||!s&&ci.rp&&ci.rp.res[0],lado=q=>`<div>${sCam(q)}<b class="${slN(q).length>13?'l':''}">${sN(q)}</b><small>${pos(q)||{A:'De Asia',F:'De África',N:'Del norte',S:'De Sudamérica',E:'De Europa'}[ciCo(q)]}</small></div>`;
  const J=rep?ci.rp.res.map((r,i)=>r&&[ci.rp.r,r[0],r[1],i?ci.rp.pen:null]).filter(Boolean):s?s.ps.filter(x=>x.res).map(x=>[x.r,...x.res]):ci.fx.flat().filter(f=>f[2]!=null&&(f[0]===p||f[1]===p)).slice(-4).map(f=>f[0]===p?[f[1],f[2],f[3]]:[f[0],f[3],f[2]]);
  const izq=x?`<h2>${x.d}, de ${x.loc?'local':'visitante'}</h2><div class="s-vs">${x.loc?lado(p):lado(x.r)}<i>vs.</i>${x.loc?lado(x.r):lado(p)}</div>`:`<h2>${s?'Cómo les fue':'Lo último'}</h2><div class="s-pa suel">${J.map(([r,g,h,pe])=>`<div>${bandera(r)}<span>${sFue(r,g,h,pe)}</span><b class="num">${g} a ${h}</b></div>`).join('')||'<p class="nota">Todavía no se jugó ninguna fecha.</p>'}</div>`;
  return`<div class="ptd s-p">${sCab(p,rep?'El repechaje':'Eliminatorias',rep?`Ida y vuelta contra ${sN(ci.rp.r)}, por un lugar en el Mundial`:n>=ci.fx.length?`Terminaron. Rumbo al Mundial ${ci.w}`:`${n?`Fecha ${n} de ${ci.fx.length}`:`Son ${ci.fx.length} fechas`}. Rumbo al Mundial ${ci.w}`,bot,vu)}
<div class="s-2"><section class="mc-p s-pr">${izq}<p class="s-av"><b>${a}</b><span>${b}</span></p></section>
<section class="mc-p s-t n${T.length}">${S_ENC('Selección')}${T.map((x,i)=>sFila(x,i,p,e[x.p]||'')).join('')}<p class="s-le"><i class="cl"></i>${ci.c==='S'?'Van al Mundial':'Va al Mundial'}<i class="rp"></i>Repechaje</p></section></div></div>`;
}
// en la última fecha del grupo: qué necesitás para terminar entre los dos primeros
function torNec(g,p){
  const F=g.fx[2],mi=F.find(f=>f[0]===p||f[1]===p),ot=F.find(f=>f!==mi),va=r=>[[1,0],[0,0],[0,1]].every(o=>{const fx=[g.fx[0],g.fx[1],[mi[0]===p?[p,mi[1],...r]:[mi[0],p,r[1],r[0]],[ot[0],ot[1],...o]]],T=ciTabla(g.eq,fx),i=T.findIndex(x=>x.p===p);return i<2&&(!T[2]||T[i].pt>T[2].pt||i<2&&T[i].dg>T[2].dg);});
  return va([0,1])?'Ya estás clasificado':va([0,0])?'Con un empate pasás':va([1,0])?'Si ganás, pasás':'Hay que ganar y esperar';
}
function vGrupos(t,s,bot,vu,seg){
  const p=S.mj.p,gi=Math.max(0,torGr(t,p)),mio=torEsta(t,p),g=t.g[gi],T=ciTabla(g.eq,g.fx),pas=t.st>=3?new Set(torPasan(t)):null,L=String.fromCharCode(65+gi),x=s&&s.ps[s.i],pa=q=>pas?pas.has(q):0;
  const J=g.fx.flat().filter(f=>f[0]===p||f[1]===p).map(f=>f[0]===p?[f[1],f[2],f[3]]:[f[0],f[3],f[2]]);
  return`<div class="ptd s-p mun">${sCab(p,t.n,mio?`${sN(p)}, grupo ${L}. ${t.st>=3?'Terminó la primera fase':t.st===2?'Última fecha':'Fecha '+(t.st+1)}`:'La primera fase',seg+bot,vu)}
<div class="s-2 g"><section class="mc-p s-t n4"><h2>Grupo ${L}</h2>${S_ENC('')}${T.map((x,i)=>sFila(x,i,p,(pas?pa(x.p):i<2)?'cl':'')).join('')}
<div class="s-pa">${mio?J.map(([r,a,b],i)=>a!=null?`<div>${bandera(r)}<span>${sFue(r,a,b)}</span><b class="num">${a} a ${b}</b></div>`:i===t.st&&x?`<div class="ho">${bandera(r)}<span>Hoy, contra ${sN(r)}</span><b>${t.st===2?torNec(g,p):''}</b></div>`:`<div>${bandera(r)}<span>${sN(r)}</span></div>`).join(''):g.fx.flat().slice(-3).map(f=>`<div>${bandera(f[0])}<span>${sN(f[0])} y ${sN(f[1])}</span><b class="num">${f[2]==null?'':f[2]+' a '+f[3]}</b></div>`).join('')}</div></section>
<section class="s-gr n${t.g.length}">${t.g.map((g,i)=>`<div class="${i===gi&&mio?'yo':''}"><b>${String.fromCharCode(65+i)}</b>${ciTabla(g.eq,g.fx).map((x,q)=>`<span class="${(pas?!pas.has(x.p):t.st&&q>1)?'no':''}">${bandera(x.p)}<small>${x.p}</small></span>`).join('')}</div>`).join('')}</section></div></div>`;
}
function vLlaves(t,s,bot,vu,seg){
  const p=S.mj.p,K=t.ko,x=s&&s.ps[s.i],uR=K[K.length-1],n0=K[0].length,mio=torHasta(t,p),yo=torEsta(t,p),W=t.camp;
  const fi=(q,g,pe,ga,cod)=>q?`<div class="s-ll${ga?' gn':''}${q===p?' yo':''}">${bandera(q)}<b${cod?' class="cod"':''} title="${sN(q)}">${cod?q:sN(q)}</b>${g!=null?`<em>${g}${pe!=null?`<sup>${pe}</sup>`:''}</em>`:''}</div>`:'<div class="s-ll va"></div>',ca=(f,c)=>{const j=f&&f[2]!=null,w=j&&ciGana(f);return`<div class="s-ca${j?'':' fu'}">${f?fi(f[0],f[2],f[4],w===f[0],c)+fi(f[1],f[3],f[5],w===f[1],c):fi()+fi()}</div>`;};
  const sub=W?W===p?`${sN(p)} es ${t.k==='mu'?'campeón del mundo':'campeón'}`:`Campeón: ${sN(W)}${yo?`. ${sN(p)}, ${mio==='Grupos'?'afuera en los grupos':mio==='Subcampeón'?'subcampeón':'hasta '+mio.toLowerCase()}`:''}`:x?`${sN(p)}, en ${x.d.toLowerCase().replace('semis','semifinales').replace(/^final$/,'la final')}`:'Las llaves';
  const cab=sCab(p,W===p?'¡Campeones!':t.n,sub,seg+(uR.length===16?bot:''),vu);
  if(uR.length===16)return`<div class="ptd s-p mun">${cab}<div class="s-16">${uR.map(f=>`<div class="${f[0]===p||f[1]===p?'mia':''}">${ca(f)}</div>`).join('')}</div></div>`;
  const B=K.filter(R=>R.length<=8&&R.length>1),b0=B[0]?B[0].length:2,cols=[];for(let n=b0;n>1;n/=2)cols.push(n);const av=(K.find(R=>R.length===2)||[]).length>0,F=K.find(R=>R.length===1),co=(n,d)=>{const R=K.find(r=>r.length===n)||[],h=n/2,M=Array.from({length:h},(_,i)=>R[d?i+h:i]);return`<div class="s-co ${n===8?'o':n===4?'c':'m'}${d?' d':''}"><h3>${TOR_R[n]}</h3><div>${M.map(f=>ca(f,av&&n>=4&&b0===8)).join('')}</div></div>`;};
  const an=cols.map(n=>n===8?av?'.9fr':'1.42fr':n===4?av&&b0===8?'.9fr':'1.24fr':av?'1.35fr':'.38fr').map(x=>`minmax(0,${x})`),med=`minmax(${innerWidth<800?138:innerWidth<1000?150:210}px,1fr)`;
  return`<div class="ptd s-p mun${W===p?' camp':''}">${cab}${W===p?`<i class="s-pp" aria-hidden="true">${Array.from({length:26},(_,i)=>`<s style="left:${(i*37)%100}%;--d:${(i*.13%1.6).toFixed(2)}s;--r:${i*47%360}deg;background:${['#F0CE5E','#fff',SEL_COL[p][0]][i%3]}"></s>`).join('')}</i>`:''}
<div class="s-lz" style="grid-template-columns:${[...an,med,...an.slice().reverse()].join(' ')}">${cols.map(n=>co(n,0)).join('')}<div class="s-fi">${LL_COPA}<b>${W?sN(W):'Final'}</b>${F?`<div class="s-fp">${ca(F[0])}</div>`:`<small>${W?'Campeón':'Por la copa'}</small>`}${bot}</div>${cols.slice().reverse().map(n=>co(n,1)).join('')}</div></div>`;
}
// la pantalla: la ventana que estás jugando (M.sl), lo que pasó sin vos (M.ver) o la consulta desde Mi carrera y Copas (ui.torV)
function vMjTor(){
  const M=S.mj,s=M.sl&&M.sl.c?M.sl:null,ci=M.ci,k=s?s.k:M.ver||(ci.mu?'mu':ci.h>=5&&ci.h<6&&ci.cc?'cc':'el'),x=s&&s.ps[s.i],les=s&&(tiFalta(mjK())>0||s.le);
  const vu=!s&&!M.ver?'mjTorA':'',t=ci[k],bot=s?x?mjBoton('mjIrS',les?`Seguir sin vos`:t&&t.st>=3?TOR_D[t.ko[t.ko.length-1].length]:`Jugar contra ${sN(x.r)}`):mjBoton('mjTorS','Volver al club'):M.ver?mjBoton('mjTorC','Seguir'):'';
  if(k==='el'||k==='rep')return vElim(ci,s,bot,vu);if(t.st<3)return vGrupos(t,s,bot,vu,'');
  const en=torEsta(t,M.p)&&t.ko[0].some(f=>f[0]===M.p||f[1]===M.p),v=ui.torL||(en||!torEsta(t,M.p)||t.camp&&!s?'ll':'gr'),seg=`<div class="seg mc-pasos s-seg">${[['gr','Grupos'],['ll','Llaves']].map(([q,n])=>`<button data-act="mjTorL" data-v="${q}" aria-pressed="${v===q}">${n}</button>`).join('')}</div>`;
  return(v==='gr'?vGrupos:vLlaves)(t,s,bot,vu,seg);
}
// en Copas: cómo va tu selección, con la puerta para verlo
function ciAviso(){const M=S.mj;if(!M||M.ret||!SEL_COL[M.p]||M.sl&&M.sl.c)return'';const ci=ciDe(),T=ciTabla(ci.eq,ci.fx),i=T.findIndex(x=>x.p===M.p);if(i<0)return'';return`<button class="s-avi" data-act="mjTorV">${bandera(M.p)}<span><b>${ci.mu?ci.mu.n:'Eliminatorias al Mundial '+ci.w}</b><small>${ci.mu?ci.mu.camp?`Campeón: ${sN(ci.mu.camp)}`:'Se está jugando':T[i].pj?`${sN(M.p)} va ${i+1}.º con ${sPts(T[i].pt)}`:'Todavía no arrancaron'}</small></span>${MCI('<path d="M9 6l6 6-6 6"/>')}</button>`;}
