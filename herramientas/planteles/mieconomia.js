/* ---------- la economía de Mi club ----------
   Toda la plata pasa por mcMover(rubro, monto, texto): positivo entra, negativo sale. Lo de cada club que dirigiste queda en
   S.mcEco[club], aparte de S.mc, que se arma de nuevo en cada firma:
   {y (último año ahí), i0 (lo que mueve el club en un año normal, sale del valor del plantel), vn (nivel del plantel al llegar),
    lb0 y lb (tamaño de la liga al llegar y hoy), g0 (gente que va normalmente), cap, pr (precio de la entrada), nh (partidos de local),
    hin (hinchada: 1 al llegar, cambia cada año con los resultados), rend (cómo te fue el año pasado, para los sponsors), su (qué parte de i0 son los sueldos), ra (racha),
    ins (nivel de cada instalación), in0 (el nivel al llegar), ob (obras: cuántas fechas les faltan), an (lo del año por rubro),
    cp (copas: lo que vale cada una y hasta dónde cobraste), ge (gente de cada partido de local: [suma, partidos]), ul (lo último que se movió), his}. */
const RUBROS={entradas:'Entradas',socios:'Socios',tele:'Televisión',spon:'Sponsors',premios:'Premios',ventas:'Ventas',sueldos:'Sueldos',mant:'Mantenimiento',viajes:'Viajes',cantera:'Cantera',compras:'Fichajes',obras:'Obras',multas:'Multas'};
// cada instalación: [nombre, qué cambia, cuánto cuesta, fechas que tarda]
const EC_INS={est:['Estadio','Va más gente',1.3,12],pre:['Predio de entrenamiento','Los jugadores mejoran más',1,8],can:['Cantera','Suben mejores juveniles',1,8],med:['Cuerpo médico','Menos lesiones',.6,5],fis:['Preparación física','Se cansan menos',.7,5]};
const EC_NIV=[0,.06,.1,.16,.26]; // lo que cuesta pasar del nivel n al siguiente, en años de lo que mueve el club
/* El estadio tiene 4 escalones de 5 niveles: ins.est va de 1 a 20 y cada nivel es una capacidad. Agrandarlo sirve si la hinchada lo llena, y la hinchada crece ganando. */
const EC_ESC=['Cancha chica','Estadio','Gran estadio','Monumental'],EC_CAP=[2000,3500,5000,6500,8000,11000,14000,18000,22000,26000,31000,36000,42000,48000,55000,62000,70000,80000,90000,100000];
const ecTope=k=>k==='est'?20:5,ecEsc=n=>Math.floor((n-1)/5),ecEn5=n=>(n-1)%5+1;
const ecEntre=(x,a,b)=>Math.max(a,Math.min(b,x));
const ecP=v=>v<0?'−'+plata(-v):v?plata(v):'US$ 0';
const ecMil=n=>String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g,'.');
const ecNivelV=t=>S.jug[t].reduce((s,j)=>s+valorDe(j[5],j[5],27,S.teams[t]),0);
// el tamaño de un grupo de clubes: el promedio geométrico, para que un gigante no arrastre a todos
const ecTam=T=>{const V=T.filter(t=>S.jug[t]);return V.length?.5*Math.exp(V.reduce((s,t)=>s+Math.log(Math.max(1e4,valorJug(t))),0)/V.length)+2e5:2e5;};
// de dónde vive un club según dónde juega: [entradas, socios, televisión], el resto son sponsors
const ecRep=t=>contClub(t.p)==='S'?[.24,.24,.18]:/^(ENG|ESP|ITA|GER|FRA)$/.test(t.p)&&t.lv>=62?[.18,.06,.42]:[.24,.12,.26];
// el que juega copas internacionales arma el plantel contando con esa plata; si se queda afuera, los sueldos se acomodan en un par de años
const ecSue=id=>Object.values(S.se.copas).some(c=>c.def.p==='INT'&&c.teams&&c.teams.includes(id))?.82:.75;
function ecNace(id,v){
  const T=S.teams[id],V=valorJug(id),i0=Math.round(.5*V+2e5),l=ligas().find(l=>l.teams.includes(id)),lb=l?ecTam(l.teams):i0,L=l&&S.se.ligas[l.id],cap=+(T.info&&T.info.cap)||0;
  let g=900*Math.pow(V/(contClub(T.p)==='S'?.5:.9)/3e5,.54);if(cap)g=Math.min(g,cap*.9);
  const nh=Math.max(8,Math.round((L?L.rounds.length:20)/2)),r=rng(hash(id+T.n+'ins')),b=T.lv>=74?4:T.lv>=62?3:T.lv>=50?2:1,ins={};
  for(const k in EC_INS){const x=r();ins[k]=v?Math.min(ecTope(k),v.ins[k]+(v.ob[k]?1:0)):ecEntre(b+(x<.22?-1:x>.8?1:0),1,b<4?b+1:5);}
  if(!v){const q=cap||g*1.35;ins.est=EC_CAP.reduce((m,c,i)=>Math.abs(c-q)<Math.abs(EC_CAP[m]-q)?i:m,0)+1;}
  return{y:S.year,i0,vn:ecNivelV(id),lb0:lb,lb,g0:Math.round(g),cap:EC_CAP[ins.est-1],pr:i0*ecRep(T)[0]/(nh*g),nh,hin:v?v.hin:1,rend:1,ra:0,ins,in0:{...ins},ob:{},an:{},cp:{},ge:[0,0],ul:null,his:v?v.his:[],
    su:ecSue(id)};
}
function ec(){const id=S.mc.club,E=S.mcEco=S.mcEco||{};if(!E[id]||S.year-E[id].y>1)E[id]=ecNace(id,E[id]);return E[id];}
function mcMover(r,v,t){v=Math.round(v);if(!v)return;const e=ec();S.mc.plata+=v;e.an[r]=(e.an[r]||0)+v;if(t)e.ul=[v,t];}
// la liga donde estás pesa en la televisión, los sponsors, las entradas y los sueldos (los contratos bajan si te vas al descenso)
const ecLb=e=>Math.pow(e.lb/e.lb0,.6),ecX=e=>ecEntre(e.lb/e.lb0,.4,2.5);
// lo que se cobra y se paga todas las fechas, por año
function ecAnual(){
  const e=ec(),T=S.teams[S.mc.club],[pe,ps,pt]=ecRep(T),I=e.i0,B=e.lb0*(.5+.5*I/e.lb0),q=ecEntre(ecNivelV(S.mc.club)/e.vn,.15,8),x=ecX(e),obra=Object.keys(EC_INS).reduce((s,k)=>s+(k==='est'?0:e.ins[k]-e.in0[k]),0),ca=ecCap(e)/EC_CAP[e.in0.est-1],hi=Math.min(e.hin,ca*1.6);
  return{socios:I*ps*hi,tele:pt*B*ecLb(e),spon:I*Math.max(.12,.94-pe-ps-pt*B/I)*e.rend*Math.sqrt(e.hin)*Math.pow(x,.4)*Math.sqrt(q),
    sueldos:-I*e.su*Math.pow(q,.75)*Math.pow(x,.3),mant:-I*(.115+.03*ca+.008*obra)};
}
const ecCap=(e,mas=0)=>EC_CAP[Math.min(20,e.ins.est+mas)-1];
// los que quieren ir: la hinchada, y un poco más si la cancha es nueva
const ecQuieren=(e,mas=0)=>e.g0*e.hin*(1+.03*(e.ins.est+mas-e.in0.est)),ecVan=(e,mas=0)=>Math.min(ecCap(e,mas),ecQuieren(e,mas));
const ecEntrada=e=>e.pr*Math.pow(ecX(e),.35);
// en cada partido del club: la gente si es de local, el viaje si no, y el premio si pasaste de ronda en una copa
function ecPartido(cid,h,a,d){
  const m=S.mc,e=ec(),c=S.se.copas[cid],int=!!c&&c.def.p==='INT';
  if(c)ecCopa(cid,c,e,int);
  if(m.club===h){const cl=clasicoNombre(h,a),van=Math.round(Math.min(ecCap(e),ecVan(e)*(1+.22*e.ra)*(1+ecEntre((S.teams[a].lv-S.teams[h].lv)*.012,-.12,.18))*(cl?1.35:c&&!int?.8:int?1.15:1)*(.95+Math.random()*.1)));
    e.ge[0]+=van;e.ge[1]++;mcMover('entradas',van*ecEntrada(e)*(cl?1.15:1));}
  else mcMover('viajes',-e.i0*.045/e.nh*(int?2.5:1));
  e.ra=e.ra*.7+Math.sign(d)*.3; // después de cobrar: el que va a la cancha todavía no sabe cómo sale
}
function ecCopa(cid,c,e,int){
  if(c.def.efecto||!c.teams)return;const s=c.plan.slots[c.fechas.indexOf(S.se.fecha)];if(!s)return;
  const p=e.cp[cid]=e.cp[cid]||[Math.sqrt(ecTam(c.teams)*e.i0),-1],gr=!!(c.L||c.groups),k=c.L||s.k==='g'?0:s.r+(gr?1:0);
  if(k>p[1]){p[1]=k;mcMover('premios',p[0]*(int?.035:.012)*(1+.5*k),`${k===0&&gr?'Primera fase':nombreRonda(c,s.r)}, ${nomComp(cid)}`);}
}
// después de cada fecha: lo fijo, la obra y el descanso
function ecFecha(){
  const m=S.mc,e=ec(),n=S.se.total,A=ecAnual();for(const r in A)mcMover(r,A[r]/n);
  delete e.lista;for(const k in e.ob)if(--e.ob[k]<=0){delete e.ob[k];e.ins[k]++;e.lista=k;}
  const x=ecDescanso(e.ins.fis);for(const k in m.en){m.en[k]=Math.min(100,m.en[k]+x);if(m.en[k]>=100)delete m.en[k];}
}
const ecDescanso=n=>(n-1)*.5,ecMedico=(n=ec().ins.med)=>1-.1*(n-1);
const ecPremioLiga=(e,pos,n)=>e.lb0*(.5+.5*e.i0/e.lb0)*ecLb(e)*.16*Math.pow((n-pos)/Math.max(1,n-1),1.5);
// al terminar: los premios por el puesto y los títulos, y cuánto creció la hinchada
function ecCierre(h){
  const m=S.mc,t=m.club,e=ec(),l=Object.values(h.ligas).find(x=>x.tabla.some(r=>r[0]===t));let d=0;
  for(const cid in S.se.copas){const c=S.se.copas[cid],p=e.cp[cid];if(c.champ===t&&p){mcMover('premios',p[0]*(c.def.p==='INT'?.13:.05),`Campeón, ${nomComp(cid)}`);d+=.05;}}
  if(l){const n=l.tabla.length,pos=l.tabla.findIndex(r=>r[0]===t)+1,ca=campeonesDe(l).includes(t);
    mcMover('premios',ecPremioLiga(e,pos,n)*(ca?1.4:1),`${ca?'Campeón':pos+'.º puesto'}, ${l.name}`);
    d+=ca?.1:pos<=m.pide.pos?.04:pos<=m.pide.pos+2?0:-.04;d+=l.asc.includes(t)?.1:l.desc.includes(t)?-.1:0;e.rend=1.1-.16*(pos-1)/Math.max(1,n-1);}
  fpCierre(h);
  e.hin=ecEntre(e.hin*(1+(d>0?d*1.15:d))-(e.hin>1&&d<=0?(e.hin-1)*.03:0),.6,25); // ganando seguido, en 15 o 20 años un club chico llena un gigante
}
// al empezar la temporada: cierra las cuentas viejas, mira de nuevo el tamaño de la liga y hace crecer al plantel según el predio
// si el club arranca el año debiendo, la directiva vende: primero al que alcance para pagar, si no al que más vale
function ecDeuda(){
  const M=S.mc,e=ec();e.vd=[];if(M.plata>=0)return;mrcEstado();M.of=[];
  for(let n=0;n<4&&M.plata<0;n++){
    const L=S.jug[M.club].map(j=>[j,valorJ(j,M.club)]).sort((a,b)=>a[1]-b[1]),a=L.filter(x=>x[1]*.9>=-M.plata),o=[...a,...L.slice(0,L.length-a.length).reverse()];let q=null;
    for(const[j]of o){q=mrcOferta(jk(j),true);if(q)break;}
    if(!q)break;const j=mcJ(q.k);e.vd.push([j[0],q.t,q.m]);mrcMover(j,M.club,q.t,q.m);
  }
  M.of=[];
}
function ecNueva(){
  let e=ec();const t=S.mc.club,l=mcLiga();
  if(e.y===S.year)e=S.mcEco[t]=ecNace(t,e); // club nuevo: pudo nacer en medio del mercado, antes de armar las copas
  else{const[a,b]=ecSuma(e.an);e.his.unshift([e.y,a,b,S.mc.plata]);e.his.length=Math.min(8,e.his.length);e.nt=[fpNeto(e),...(e.nt||[])].slice(0,2);e.pz=e.an.premios||0;}
  e.y=S.year;e.an={};e.cp={};e.ge=[0,0];e.ul=null;e.su+=(ecSue(t)-e.su)*.6;if(l)e.lb=ecTam(l.teams);
  for(const j of S.jug[t])if(edadJ(j)<31&&Math.random()<e.ins.pre*.1){j[5]=Math.min(97,j[5]+1);j[6]=Math.max(j[5],j[6]);}
  PLANT.clear();S.jugN=(S.jugN||0)+1;S.teams[t].lv=nivelJ(t);mcMejores(true);
  ecDeuda();
}
const ecSuma=an=>Object.values(an).reduce((s,v)=>(s[v>0?0:1]+=Math.abs(v),s),[0,0]);
// la cantera de tu club: cuánto mejores salen y cada cuánto aparece una joya
const ecCantera=t=>mcMio(t.id)?ec().ins.can-1:0;
// agrandar cuesta según las butacas que se suman; cambiar de escalón es hacer un estadio nuevo y sale más
const ecButacas=e=>(ecCap(e,1)-ecCap(e))*Math.max(ecEntrada(e)*e.nh*2.2,250+ecCap(e)*.01)*(e.ins.est%5?1:1.5);
const ecCosto=k=>{const e=ec(),v=k==='est'?ecButacas(e):e.i0*EC_INS[k][2]*EC_NIV[e.ins[k]],u=Math.max(1e4,Math.pow(10,Math.floor(Math.log10(v))-1));return Math.max(1e4,Math.round(v/u)*u);};
function ecObra(k){const e=ec(),c=ecCosto(k);if(e.ob[k]||e.ins[k]>=ecTope(k)||S.mc.plata<c)return;mcMover('obras',-c,`Obra: ${EC_INS[k][0]}`);e.ob[k]=ecTarda(k);}
const ecTarda=k=>k==='est'&&ec().ins.est%5===0?20:EC_INS[k][3];
// cómo termina el año si sigue así: lo fijo que falta, los partidos que quedan y el premio del puesto donde estás
function ecFinal(){
  const e=ec(),se=S.se,A=ecAnual(),L=mcLiga(),p=mcPos(S.mc.club),q=Math.max(0,(L&&se.ligas[L.id]?se.ligas[L.id].rounds.length:se.total)-se.fecha)/2;
  return S.mc.plata+Object.values(A).reduce((a,b)=>a+b,0)*(se.total-se.fecha)/se.total+q*(ecVan(e)*ecEntrada(e)-e.i0*.045/e.nh)+(L?ecPremioLiga(e,p?p[0]:Math.min(S.mc.pide.pos,L.teams.length),L.teams.length):0);
}
/* lo que se ve */
const ecFe=n=>`${n} ${n===1?'fecha':'fechas'}`,ecBar=n=>`<i class="ec-niv" role="img" aria-label="Nivel ${n} de 5">${[1,2,3,4,5].map(i=>`<u class="${i<=n?'si':''}"></u>`).join('')}</i>`;
function ecAvisos(){const m=S.mc,e=ec(),o=[fpAviso()].filter(Boolean);
  if(m.plata<0)o.push(`<div class="mc-f"><span>El club debe ${plata(-m.plata)}<small>Si termina el año así, la directiva vende a alguien</small></span><button class="btn" data-act="ecVer" data-v="cuentas">Ver las cuentas</button></div>`);
  if(e.vd&&e.vd.length&&S.se.fecha===0)for(const[n,t,v]of e.vd.slice(0,2))o.push(`<div class="mc-f"><span>La directiva vendió a ${esc(n)}<small>${esc(nombre(t))} pagó ${plata(v)}: el club tenía deudas</small></span></div>`);
  if(e.lista)o.push(`<div class="mc-f"><span>Terminó la obra: ${e.lista==='est'?`ahora entran ${ecMil(ecCap(e))} personas`:`${EC_INS[e.lista][0].toLowerCase()}, nivel ${e.ins[e.lista]}`}</span></div>`);return o;}
// lo que da una instalación en el nivel n
function ecDa(k,n){const e=ec(),ob=(S.teams[S.mc.club].ob||S.teams[S.mc.club].lv)+n-1;
  return{est:()=>`Entran ${ecMil(EC_CAP[n-1])} personas`,pre:()=>`${n===5?'La mitad':n===1?'Uno de cada 10':n+' de cada 10'} sube un punto extra por año`.replace(/^([234].*) sube/,'$1 suben'),can:()=>`Suben con nivel ${Math.max(18,Math.round(ob-12))} a ${Math.round(ob-5)}`,med:()=>n===1?'Las lesiones de siempre':`${(n-1)*10} % menos de lesiones, y más cortas`,fis:()=>`Recuperan ${String(11+ecDescanso(n)).replace('.',',')} de energía por fecha`}[k]();}
function vEcIns(){
  const e=ec(),k=EC_INS[ui.ecK]?ui.ecK:'est',n=e.ins[k],tp=ecTope(k),[t]=EC_INS[k],f=ecTarda(k),c=n<tp?ecCosto(k):0,ob=e.ob[k],T=S.teams[S.mc.club],falta=c-S.mc.plata,I=T.info||{},es=k==='est',salto=es&&n%5===0&&n<tp,q=ecQuieren(e),lleno=q/ecCap(e);
  const ver=salto?`Construir un ${['','estadio','gran estadio','Monumental'][ecEsc(n)+1]}`:'Mejorar';
  const pie=ob?`<p class="ec-obra"><b>${salto?'Se está construyendo':'En obra'}</b>Queda ${salto?'listo':'lista'} en ${ecFe(ob)}</p>`:n>=tp?'<p class="ec-obra"><b>No se puede mejorar más</b>Es de lo mejor que hay</p>':`<button class="btn" data-act="ecObra" data-v="${k}" ${falta>0?'disabled':''}>${ui.conf==='obra'+k&&falta<=0?`Tocá de nuevo: ${plata(c)}`:`${ver}${salto?',':falta>0?' cuesta':' por'} ${plata(c)}`}</button><small>${falta>0?`Te faltan ${plata(falta)}`:`${ecFe(f)} de obra`}</small>`;
  const est=es?`<div class="mc-f"><span><small>${EC_ESC[ecEsc(n)]}, nivel ${ecEn5(n)} de 5</small>Entran ${ecMil(ecCap(e))}, ${lleno>=1?`y quieren ir ${ecMil(Math.round(q/100)*100)}`:`van unas ${ecMil(Math.round(q/100)*100)}`}</span><i class="mc-bar ec-ll" role="img" aria-label="Se llena al ${Math.round(Math.min(1,lleno)*100)} por ciento"><u style="width:${Math.min(100,lleno*100)}%"></u></i></div>${n<tp?`<div class="mc-f"><span><small>${salto?EC_ESC[ecEsc(n)+1]:'En el nivel '+(ecEn5(n)+1)}</small>Entrarían ${ecMil(ecCap(e,1))}${lleno<.85?'. Todavía no lo llenás':''}</span></div>`:''}`:`<div class="mc-f"><span><small>Hoy, nivel ${n}</small>${ecDa(k,n)}</span></div>${n<5?`<div class="mc-f"><span><small>En el nivel ${n+1}</small>${ecDa(k,n+1)}</span></div>`:''}`;
  return`<div class="ec-ins"><div class="ec-gr" role="group" aria-label="Instalaciones">${Object.keys(EC_INS).map(x=>`<button data-act="ecK" data-v="${x}" aria-pressed="${x===k}"><b>${x==='est'?EC_ESC[ecEsc(e.ins.est)]:EC_INS[x][0]}</b><small>${e.ob[x]?`En obra, ${ecFe(e.ob[x])}`:x==='est'?`Entran ${ecMil(ecCap(e))} personas`:EC_INS[x][1]}</small>${ecBar(x==='est'?ecEn5(e.ins.est):e.ins[x])}</button>`).join('')}<p><small>Mantener todo</small><b class="num">${plata(-ecAnual().mant)}</b><small>por año</small></p></div>
<section class="mc-p ec-det"><h2>${es&&I.estadio&&ecEsc(n)===ecEsc(e.in0.est)?esc(I.estadio):es?EC_ESC[ecEsc(n)]:t}</h2>${est}<div class="ec-pie">${pie}</div></section></div>`;
}
function vEcCuentas(){
  const m=S.mc,e=ec(),an=e.an,[a,b]=ecSuma(an),mx=Math.max(a,b,1),fijos=[['entradas','socios','tele','spon','premios'],['sueldos','mant','viajes']],K=[[],[]];
  for(const r of new Set([...fijos.flat(),...Object.keys(an)])){const v=an[r]||0,q=v?(v>0?0:1):fijos[0].includes(r)?0:1;K[q].push([RUBROS[r]||r,Math.abs(v)]);}
  const tope=Math.max(1,...K.flat().map(x=>x[1])),lista=(L,c)=>L.sort((p,q)=>q[1]-p[1]).map(([n,v])=>`<div class="ec-r"><span>${esc(n)}</span><i><u class="${c}" style="width:${v?Math.max(2,v/tope*100):0}%"></u></i><b class="num">${v?plata(v):'0'}</b></div>`).join(''),fin=ecFinal();
  return`<div class="ec-cu"><section class="ec-an"><h2>${S.se.fin?'Terminó':'En lo que va de'} ${S.se.fin?'la '+S.se.year:S.se.year}</h2><b class="ec-g ${a<b?'bj':a>b?'sb':''}">${a>b?'+':''}${ecP(a-b)}</b><div class="ec-2"><span>Entró</span><i><u class="en" style="width:${a/mx*100}%"></u></i><b class="num">${ecP(a)}</b><span>Salió</span><i><u class="sa" style="width:${b/mx*100}%"></u></i><b class="num">${ecP(b)}</b></div><p>${S.se.fin?`Quedaron <b>${ecP(m.plata)}</b> en la caja.`:`Si sigue así, terminás el año ${fin<0?`debiendo <b>${plata(-fin)}</b>. Hay que vender a alguien`:`con <b>${ecP(fin)}</b>`}.`}</p></section>
<section class="mc-p"><h2>Entra</h2>${lista(K[0],'en')}</section><section class="mc-p"><h2>Sale</h2>${lista(K[1],'sa')}</section></div>${e.his.length?`<h2 class="mc-h">Años anteriores</h2><table class="tt ec-his"><thead><tr><th>Año</th><th class="r">Entró</th><th class="r">Salió</th><th class="r">Diferencia</th><th class="r">Quedó en caja</th></tr></thead><tbody>${e.his.map(([y,p,q,c])=>`<tr><td>${y}</td><td class="r">${ecP(p)}</td><td class="r">${ecP(q)}</td><td class="r ${p<q?'bj':'sb'}">${p>q?'+':''}${ecP(p-q)}</td><td class="r">${ecP(c)}</td></tr>`).join('')}</tbody></table>`:''}`;
}
const EC_V=[['club','Mi plantel'],['ins','Instalaciones'],['cuentas','Las cuentas'],['fp','Control económico'],['car','Mi carrera']];
const ecUl=u=>u?`<p>Lo último: ${esc(u[1])} <b class="num ${u[0]<0?'bj':'sb'}">${u[0]>0?'+':''}${ecP(u[0])}</b></p>`:'';
const vEcClub=()=>{if(ui.ecV==='fp'&&!fpHay())ui.ecV='club';return`<div class="ec-cab"><div class="ec-seg" role="group" aria-label="Mi club">${EC_V.filter(x=>x[0]!=='fp'||fpHay()).map(([k,n])=>`<button data-act="ecVer" data-v="${k}" aria-pressed="${(ui.ecV||'club')===k}">${n.replace(' económico','<span class="ec-lar"> económico</span>')}</button>`).join('')}</div>${ui.ecV==='cuentas'?ecUl(ec().ul):ui.ecV==='fp'?`<p>Lo revisa la ${contClub(S.teams[S.mc.club].p)==='E'?'UEFA':'CBF'}</p>`:''}</div>${ui.ecV==='ins'?vEcIns():ui.ecV==='cuentas'?vEcCuentas():ui.ecV==='fp'?vEcFp():ui.ecV==='car'?vMcCarrera():vMcClub()}`;};
