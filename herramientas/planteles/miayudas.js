/* ---------- ayudas, tienda y anuncios ----------
   La tienda y los anuncios solo existen adentro de la app (window.MFApp, que pone la app de Android: comprar(id) y anuncio() devuelven una promesa con true o false,
   y precios es {id: texto}) o en el modo de prueba (?tienda=prueba en la dirección; ?tienda=no lo saca), que no cobra nada. En la web común no se ve nada de esto.
   Lo comprado para siempre queda en localStorage TI_CLAVE. En la partida: S.mc.sinTi (ocultar la tienda), S.mc.rep={y,n} (partidos repetidos), S.mc.co={y, inv, ojo} (lo que
   ya se compró este año). El tratamiento de las lesiones es para todos: S.mc.tr={clave: plan}, S.mc.cu={y,n} (cupos usados), S.mc.inf={clave: {h (hasta qué fecha le dura), d}}. */
const TI_PRUEBA='master-futbol.prueba',tiLee=k=>{try{return localStorage.getItem(k);}catch(e){return null;}},tiPone=(k,v)=>{try{v==null?localStorage.removeItem(k):localStorage.setItem(k,v);}catch(e){}};
{const q=typeof location!=='undefined'&&/[?&]tienda=(prueba|no)\b/.exec(location.search);if(q)tiPone(TI_PRUEBA,q[1]==='prueba'?'1':null);}
const tiApp=()=>typeof window!=='undefined'&&window.MFApp||null,tiHay=()=>!!tiApp()||tiLee(TI_PRUEBA)==='1';
const TI_CLAVE=()=>tiApp()?'master-futbol.compras':'master-futbol.compras-prueba';
const tiCompras=()=>{try{return JSON.parse(tiLee(TI_CLAVE()))||{};}catch(e){return{};}},tiTiene=k=>tiHay()&&!!tiCompras()[k],rtExtra=()=>tiHay()&&Object.keys(tiCompras()).length>0;
const ptLugares=()=>tiTiene('sin')?4:2;
const TI_REP=5,TI_REP1=2; // partidos que se pueden repetir por temporada, y veces cada uno
const tiAds=()=>tiHay()&&!!S.mc&&!S.mc.sinTi&&!rtAnda();
/* --- mirar un anuncio a cambio de algo. El que compró "Sin anuncios" lo tiene directo --- */
let TI_OC=false;
function tiAnuncio(fn){
  if(TI_OC)return;if(tiTiene('sin')){fn();return;}TI_OC=true;const fin=ok=>{TI_OC=false;if(ok)fn();render();};
  const A=tiApp();if(A){Promise.resolve(A.anuncio()).then(ok=>fin(!!ok),()=>fin(false));return;}
  const d=document.createElement('div');d.className='ti-ad';d.innerHTML='<div role="dialog" aria-label="Anuncio de prueba"><b>Acá va el anuncio</b><p>Es una prueba. Termina en <span class="num">3</span></p><button class="btn">Cerrar</button></div>';document.body.appendChild(d);
  let n=3;const t=setInterval(()=>{if(--n>0){d.querySelector('span').textContent=n;return;}sale(true);},1000),sale=ok=>{clearInterval(t);d.remove();fin(ok);};d.querySelector('button').onclick=()=>sale(false);d.querySelector('button').focus();
}
const TI_PLAY='<rect x="3.5" y="5" width="17" height="14" rx="3"/><path d="M10 9.200l5 2.800-5 2.800z"/>';
// el botón de siempre: borde punteado, para que no se confunda con los del juego
const tiBot=(act,t,s,der='',v='')=>`<button class="ti-an" data-act="${act}"${v?` data-v="${esc(v)}"`:''}>${tiTiene('sin')?'':MCI(TI_PLAY)}<span><b>${tiTiene('sin')?t[0].toUpperCase()+t.slice(1):'Ver un anuncio y '+t}</b>${s?`<small>${s}</small>`:''}</span>${der?`<em>${der}</em>`:''}</button>`;
/* --- repetir un partido: se guarda la partida antes de jugar y, al repetir, los otros resultados de la fecha quedan iguales --- */
let TI_P=null,TI_R=null;
const tiQueda=()=>{const r=S.mc.rep;return TI_REP-(r&&r.y===S.year?r.n:0);};
function tiAntes(){
  TI_P=null;TI_R=null;if(!tiAds()||S.se.fin||tiQueda()<1)return;const x=mcProx()[0];if(!x||x.f!==S.se.fecha+1)return;
  TI_P={t:JSON.stringify(S),f:x.f,y:S.year,n:0,m:{},u:null};TI_R={m:TI_P.m,re:false};
}
function tiDespues(){TI_R=null;if(TI_P)TI_P.fi=S.mc.plata+'|'+(S.jugN||0);}
const tiOtro=(k,re)=>{const l=TI_R.m[k];if(re&&l&&TI_R.i[k]<l.length)return JSON.parse(JSON.stringify(l[TI_R.i[k]++]));return null;};
function tiFija(k,mio,fn){ // los partidos de los demás: la primera vez se anotan, al repetir salen igual
  if(!TI_R||mio)return fn();if(TI_R.re){TI_R.i[k]=TI_R.i[k]||0;return tiOtro(k,true)||fn();}
  const r=fn();(TI_R.m[k]=TI_R.m[k]||[]).push(JSON.parse(JSON.stringify(r)));return r;
}
function jugar(h,a,neutral){return tiFija('j'+h+'|'+a,mcMio(h)||mcMio(a),()=>jugar0(h,a,neutral));}
function penales(a,b){return tiFija('p'+a+'|'+b,mcMio(a)||mcMio(b),()=>penales0(a,b));}
function tiPartido(cid,h,a,gh,ga){
  if(TI_P&&TI_R)TI_P.u=[cid,h,a,gh,ga];const m=S.mc;
  if(m.inf)for(const k in m.inf){const q=m.inf[k];if(q.h<=S.se.fecha){delete m.inf[k];continue;}if(m.on.includes(k)&&!mcLes(k)&&Math.random()<.3){const d=Math.ceil((q.h-S.se.fecha)*.5+q.d*.8);m.les[k]=S.se.fecha+d;m.nov.unshift({k:'les',j:k,d,re:1});delete m.inf[k];}}
}
function tiVisto(){ // no adelantar el resultado si todavía se está mostrando
  const R=ui.rev,u=TI_P&&TI_P.u;if(!R||!u||S.config.ritmo==='todos'||ui.tab!=='ligas')return true;const L=S.se.ligas[u[0]],r=L&&L.rounds[TI_P.f-1];
  return!r||ui.liga!==u[0]||(R.shown[u[0]]||0)>=r.length;
}
function tiPuede(){
  const P=TI_P,u=P&&P.u;if(!u||!tiAds()||P.y!==S.year||P.f!==S.se.fecha||P.n>=TI_REP1||tiQueda()<1||P.fi!==S.mc.plata+'|'+(S.jugN||0))return false;
  return(u[1]===S.mc.club?u[3]-u[4]:u[4]-u[3])<=0&&tiVisto();
}
function tiRepite(){
  const P=TI_P,q=S.mc.rep&&S.mc.rep.y===S.year?S.mc.rep.n:0,tab=ui.tab;S=normalizar(JSON.parse(P.t));CLAS_DE=null;PLANT.clear();S.mc.rep={y:S.year,n:q+1};
  P.t=JSON.stringify(S);P.n++;P.u=null;TI_R={m:P.m,re:true,i:{}};jugarFecha();tiDespues();ui.rev=null;ui.ronda={};ui.tab=tab;ui.ti='res';guardar();
}
function vTiRes(){
  const u=TI_P&&TI_P.u;if(!u){ui.ti=null;return vMcSem();}const[cid,h,a,gh,ga]=u,l=S.se.ligas[cid],q=tiQueda(),d=u[1]===S.mc.club?gh-ga:ga-gh;
  const x=jugadosDe(cid).filter(m=>m[1]===h&&m[2]===a&&m[3]===gh&&m[4]===ga||m[1]===a&&m[2]===h&&m[3]===ga&&m[4]===gh).pop(),G=x?goles(cid,...x):null,g=t=>{if(!G)return'';const i=x[1]===t?0:1,P=plantel(t);const Q=[];for(const[p,m]of G[i]){const q=Q.find(x=>x[0]===p);if(q)q[1].push(m);else Q.push([p,[m]]);}return Q.map(([p,m])=>`${esc(P[p]?P[p].ap||P[p].n:'')} ${m.map(x=>x+"'").join(' y ')}`).join(', ');};
  return`<div class="mcw"><header class="mc-top">${CASA_BTN('tiCerrar','','Volver')}<div class="mc-tit"><h1>Terminó el partido</h1><p>Fecha ${TI_P.f}, ${esc(nomComp(cid))}</p></div><button class="btn prim" data-act="tiCerrar">Seguir</button></header>
<div class="ti-fi"><section class="ti-mar"><div>${dot(h)}<b>${esc(nombre(h))}</b></div><strong class="num">${gh} : ${ga}</strong><div>${dot(a)}<b>${esc(nombre(a))}</b></div></section><div class="ti-gl"><span>${g(h)}</span><span>${g(a)}</span></div>
${tiPuede()?tiBot('tiRep','jugarlo de nuevo',`Vale el resultado nuevo. Podés ${TI_REP1-TI_P.n===1?'una vez más':TI_REP1+' veces'} con este partido. Te ${q===1?'queda 1':'quedan '+q} de los ${TI_REP} de este año`):`<p class="ti-no">${d>0?'Lo ganaste. Este resultado queda.':TI_P.n>=TI_REP1?'Ya lo repetiste dos veces. Este resultado queda.':'Este resultado queda.'}</p>`}</div></div>`;
}
/* --- las lesiones: qué hacés con el que se rompió --- */
const TI_LES=d=>d<2?'Golpe':d<3?'Contractura':d<5?'Distensión':d<7?'Desgarro':'Esguince grave';
const tiCupo=()=>2*ec().ins.med-1,tiUsados=()=>{const c=S.mc.cu;return c&&c.y===S.year?c.n:0;};
const tiFalta=k=>Math.max(0,(S.mc.les[k]||0)-S.se.fecha),tiEsp=d=>d-Math.max(1,Math.round(d*.4));
const tiTrata=k=>tiFalta(k)>=2&&!(S.mc.tr||{})[k]&&!!mcJ(k)&&!(S.mc.rt&&S.mc.rt.sin===k);
const tiFe=d=>d===1?'1 fecha':d+' fechas';
function tiClasico(){const l=mcLiga(),L=l&&S.se.ligas[l.id];if(!L)return 0;for(let f=S.se.fecha;f<L.rounds.length;f++)for(const m of L.rounds[f]||[])if(mcMio(m[0])||mcMio(m[1]))if(clasicoNombre(m[0],m[1]))return f+1-S.se.fecha;return 0;}
function vTiLes(){
  const X=ui.tiL,k=X.k,j=mcJ(k),d=tiFalta(k);if(!j||!tiTrata(k)){ui.ti=null;return vMcSem();}
  const n=ec().ins.med,qd=tiCupo()-tiUsados(),cl=tiClasico(),an=X.an?1:0,op=(p,t,s,e,no)=>`<button class="ti-op" data-act="tiPlan" data-v="${p}" aria-pressed="${X.p===p}"${no?' disabled':''}><span><b>${t}</b><small>${s}</small></span><em>${e}</em></button>`,c=n<5?ecCosto('med'):0;
  return`<div class="mcw"><header class="mc-top">${CASA_BTN('tiCerrar','','Volver')}${camiseta(S.mc.club,j[1]||'',j[2]==='P',44)}<div class="mc-tit"><h1>Se lesionó ${esc(j[0])}</h1><p>${TI_LES(d)}. Se pierde ${tiFe(d)}${cl&&cl<=d?cl===1?', y el clásico es el próximo':`, y el clásico es en ${cl}`:''}</p></div><button class="btn prim" data-act="tiCura">Confirmar</button></header>
<div class="ti-le"><section>${op('des','Que se recupere tranquilo','Vuelve entero',tiFe(Math.max(1,d-an)))}${op('esp','Atención especial',qd>0?`Te ${qd===1?'queda 1':'quedan '+qd} de ${tiCupo()===1?'1':'los '+tiCupo()} de este año`:'Ya usaste todos los cupos de este año',tiFe(Math.max(1,tiEsp(d)-an)),qd<1)}${op('inf','Infiltrarlo','Juega ya, pero puede volver a romperse','Riesgo')}${tiAds()?X.an?`<p class="ti-no">Listo: una fecha menos, con el plan que elijas.</p>`:tiBot('tiMenos','sacarle una fecha más','Con el plan que elijas','1 menos'):''}</section>
<section class="mc-p"><h2>Tu cuerpo médico</h2>${ecBar(n)}<p class="nota">Nivel ${n} de 5. Atiende a ${tiCupo()} ${tiCupo()===1?'jugador':'jugadores'} por año de forma especial.${n<5?` En el nivel ${n+1}, a ${tiCupo()+2}.`:''}</p>${n<5?`<div class="mc-f"><span>Mejorarlo</span><b class="num">${plata(c)}</b></div><div class="mc-f"><span>Tarda</span><b>${ecFe(ecTarda('med'))}</b></div>`:''}</section></div></div>`;
}
function tiCura(){
  const{k,p,an}=ui.tiL,m=S.mc,d=tiFalta(k);if(!tiTrata(k)||(p==='esp'&&tiUsados()>=tiCupo()))return;m.tr=m.tr||{};m.tr[k]=p;
  if(p==='esp')m.cu={y:S.year,n:tiUsados()+1};const q=Math.max(1,(p==='esp'?tiEsp(d):d)-(an?1:0));
  if(p==='inf'){delete m.les[k];m.inf=m.inf||{};m.inf[k]={h:S.se.fecha+q,d:q};m.en[k]=Math.min(mcEn(k),75);}else m.les[k]=S.se.fecha+q;
  for(const n of m.nov)if(n.k==='les'&&n.j===k){n.d=q;n.p=p;}
}
const tiFilaLes=n=>{const k=n.j,a=esc(k.split('|')[0]),d=tiFalta(k)||n.d;return`<div class="mc-f"><span>${n.p==='inf'?`${a} se infiltró y puede jugar<small>Puede volver a romperse</small>`:`${a} ${n.re?'se volvió a romper':'se lesionó'}. Vuelve en ${tiFe(d)}`}</span>${tiTrata(k)?`<button class="btn chico" data-act="tiLes" data-v="${esc(k)}">Tratarlo</button>`:''}</div>`;};
function tiNueva(){const m=S.mc;m.tr={};m.inf={};TI_P=null;}
/* --- las otras ayudas con anuncio --- */
const tiObra=k=>{const e=ec();return tiAds()&&e.ob[k]>1&&(e.ad||{})[k]!==S.year+'|'+S.se.fecha?tiBot('tiObra','adelantar una fecha','','',k):'';};
function tiOferta(){const O=ui.mrcO,j=mrcJ(O);if(!j||!tiAds()||!mrcVentana().ab||mcL().length>=30||fpNo()||mrcEstado().fue[O.k])return'';const it=mrcInt(O.t,O.k);return it.n>=3&&!it.ad&&!mrcQuedan(O.t,j)?tiBot('tiOferta','hacerle una oferta más','Una sola vez por jugador en este mercado'):'';}
const tiJuv=()=>tiAds()&&S.mc.juv!==S.year&&S.mc.can.length<12?tiBot('tiJuv','traer un juvenil ahora','','uno por año'):'';
/* --- la tienda --- */
const TI_I={sin:'<rect x="3.5" y="5" width="17" height="14" rx="3"/><path d="M4 19.500L20 4.500"/>',jefe:'<path d="M7 11V6a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v5M5 11h14v5H5zM7 16v4M17 16v4"/>',edi:'<path d="M5 19l1-4L16 5l3 3L9 18z"/>',inv:'<ellipse cx="12" cy="6.500" rx="7" ry="2.700"/><path d="M5 6.500v5.500c0 1.500 3.100 2.700 7 2.700s7-1.200 7-2.700V6.500M5 12v5.500c0 1.500 3.100 2.700 7 2.700s7-1.200 7-2.700V12"/>',san:'<path d="M5 8h14v11H5z"/><path d="M9 8V5h6v3M12 11v5M9.500 13.500h5"/>',ojo:'<circle cx="8" cy="14" r="4"/><circle cx="16" cy="14" r="4"/><path d="M6 10.500L8 5h1.500M18 10.500L16 5h-1.500M12 13v1"/>',ret:'<circle cx="12" cy="14.500" r="5"/><path d="M8.500 10.500L6 4M15.500 10.500L18 4"/>'};
const TI_T={sin:['Sin anuncios','US$ 3,99',1],jefe:['Técnico intocable','US$ 2,99',1],edi:['Editor','US$ 3,99',1],inv:['Llega un inversor','US$ 1,99'],san:['Todos sanos','US$ 0,99'],ojo:['Ojeador estrella','US$ 1,99']};
const tiPrecio=k=>(tiApp()&&tiApp().precios||{})[k]||TI_T[k][1],tiAnio=k=>(S.mc.co||{}).y===S.year&&!!S.mc.co[k];
const tiMal=()=>S.mc?mcL().filter(j=>tiFalta(jk(j))>0&&!(S.mc.rt&&S.mc.rt.sin===jk(j))):[],tiSuma=()=>Math.max(S.mc.plata,mcCaja(S.mc.club));
function tiDice(k){ // [qué dice abajo del nombre, se puede comprar]
  if(k==='edi'&&tiTiene('edi'))return rtAnda()?['En un reto no se puede',false]:S.jug?['Tocá para abrirlo',true]:['Necesita una partida con jugadores',false];
  if(TI_T[k][2]){if(tiTiene(k))return['Ya es tuyo',false];return[{sin:'Las ayudas directo, y 4 partidas',jefe:'La directiva no te puede echar',edi:'Cambiá nivel, edad y plata'}[k],true];}
  if(!S.mc)return['Es para el modo Mi club',false];if(rtAnda())return['En un reto no se puede',false];if(S.mc.sinTi)return['La ocultaste en esta partida',false];
  if(k==='san'){const n=tiMal().length;return n?[n===1?'Vuelve el lesionado, y todos frescos':`Vuelven los ${n}, y todos frescos`,true]:['No tenés lesionados',false];}
  if(tiAnio(k))return[k==='inv'?'Ya llegó uno este año':'Ya trabajó este año',false];
  return k==='inv'?[`Suma ${plata(tiSuma())} para fichar`,true]:S.mc.can&&S.mc.can.length>=12?['Tu cantera está llena',false]:['Un juvenil que puede llegar a 85',true];
}
function tiDar(k){
  const c=tiCompras();if(TI_T[k][2])c[k]=1;c.n=(c.n||0)+1;tiPone(TI_CLAVE(),JSON.stringify(c));const m=S.mc;let t='';
  if(!TI_T[k][2]){if(k!=='san')m.co={...((m.co||{}).y===S.year?m.co:{}),y:S.year,[k]:1};
    if(k==='inv'){const v=tiSuma();mcMover('inversor',v,'Llegó un inversor');t=`Llegaron ${plata(v)} para fichar`;}
    if(k==='san'){const L=tiMal();for(const j of L){delete m.les[jk(j)];if(m.inf)delete m.inf[jk(j)];}m.nov=m.nov.filter(n=>n.k!=='les');for(const j of mcL())delete m.en[jk(j)];t=L.length===1?`${esc(L[0][0])} ya puede jugar`:`Los ${L.length} ya pueden jugar`;}
    if(k==='ojo'){canIni();const q=canNace();q.j[6]=85+Math.floor(Math.random()*4);q.j[5]=Math.min(q.j[5],72);m.can.push(q);t=`Llegó ${esc(q.j[0])}, ${PUESTO[q.j[2]].toLowerCase()}. Está en la cantera`;}
  }else t=`${TI_T[k][0]} ya es tuyo`;
  ui.tiM=c.n===1?t+'. También se abrieron los 2 retos extra':t;guardar();
}
function tiCompra(k){
  if(TI_OC||!tiDice(k)[1])return;if(k==='edi'&&tiTiene(k)){edAbrir(S.mc?S.mc.club:null);return;}const A=tiApp();if(!A){ui.tiC=k;return;}
  TI_OC=true;Promise.resolve(A.comprar(k)).then(ok=>{TI_OC=false;if(ok)tiDar(k);render();},()=>{TI_OC=false;ui.tiM='No se pudo comprar. No se cobró nada';render();});
}
function vTienda(){
  const it=k=>{const[s,ok]=tiDice(k),tu=TI_T[k][2]&&tiTiene(k);return`<button class="ti-c" data-act="tiCompra" data-v="${k}"${ok?'':' disabled'}>${ICO(TI_I[k],30)}<span><b>${TI_T[k][0]}</b><small>${s}</small></span><em class="num">${tu?k==='edi'?'Abrir':'Tuyo':tiPrecio(k)}</em></button>`;},C=ui.tiC;
  const pie=C?`<div class="ti-pi pr" role="alertdialog" aria-label="Compra de prueba"><span><b>${TI_T[C][0]}, ${tiPrecio(C)}</b>Es una prueba: no se cobra nada. En la app, acá se abre el pago de Google Play.</span><button class="btn" data-act="tiNo">Cancelar</button><button class="btn prim" data-act="tiSi">Probar la compra</button></div>`
    :`<div class="ti-pi">${ICO(TI_I.ret,24)}<span aria-live="polite"><b>${ui.tiM||(rtExtra()?'Ya tenés los 2 retos extra':'Con cualquier compra se abren 2 retos extra')}</b>El inversor y el ojeador, una vez por año. Si sos menor, pedile permiso a un adulto antes de comprar.</span></div>`;
  return`<div class="mcw"><header class="mc-top">${CASA_BTN('tiCerrar','','Volver')}<div class="mc-tit"><h1>Tienda</h1><p>Nada de esto hace falta para ganar</p></div>${S.mc?`<button class="ti-oc" data-act="tiOculta" role="switch" aria-checked="${!!S.mc.sinTi}">Ocultar en esta partida<i></i></button>`:''}</header>
<div class="ti-g"><section><h2>Se paga una vez</h2>${it('sin')}${it('jefe')}${it('edi')}</section><section><h2>Una mano para tu club</h2>${it('inv')}${it('san')}${it('ojo')}</section></div>${pie}</div>`;
}
/* --- el editor: S.edi = {clave del jugador: [nivel, techo, año en que nació]} como estaba antes del primer cambio --- */
const edPuede=()=>tiTiene('edi')&&!!S.jug&&!rtAnda();
const edPlata=t=>mcMio(t)?S.mc.plata:mrcCaja(t);
function edAbrir(t){
  if(!edPuede())return;const l=ligas().find(l=>l.teams.some(x=>S.jug[x]))||{teams:[]};t=t&&S.jug[t]?t:(comp(ui.liga)||l).teams.find(x=>S.jug[x])||l.teams.find(x=>S.jug[x]);if(!t)return;
  ui.ed={t,q:'j',de:ui.ti==='tienda'?'tienda':null};edJug(edLista(t)[0]);ui.ti='edi';ui.panel=null;scrollTo(0,0);
}
const edLista=t=>S.jug[t].slice().sort((a,b)=>'PDMA'.indexOf(a[2])-'PDMA'.indexOf(b[2])||b[5]-a[5]);
function edJug(j){const E=ui.ed;E.q='j';E.k=j?jk(j):null;E.v=j?[j[5],j[6],edadJ(j)]:null;E.ok='';}
const edJ=()=>S.jug[ui.ed.t].find(j=>jk(j)===ui.ed.k);
function edSuma(i,d){ // cambia el número sin volver a dibujar la pantalla, para que se pueda dejar apretado
  const E=ui.ed;
  if(i==='pl'){const p=mrcPasoDe(d<0?E.pl-1:E.pl)*5;E.pl=Math.max(0,Math.min(3e9,mrcRed(E.pl+d*p)));}
  else{const v=E.v;i=+i;v[i]=i===2?Math.max(15,Math.min(45,v[2]+d)):Math.max(1,Math.min(99,v[i]+d));if(i===0)v[1]=Math.max(v[1],v[0]);if(i===1)v[0]=Math.min(v[0],v[1]);}
  document.querySelectorAll('[data-ed]').forEach(e=>{const k=e.dataset.ed;e.textContent=k==='pl'?ecP(E.pl):E.v[+k];});const b=$('.ed-ok');if(b)b.disabled=!edCambio();
}
const edCambio=()=>{const E=ui.ed;if(E.q==='pl')return E.pl!==edPlata(E.t);const j=edJ();return!!j&&(E.v[0]!==j[5]||E.v[1]!==j[6]||E.v[2]!==edadJ(j));};
function edPone(j,lv,te,an){
  const t=ui.ed.t,T=S.teams[t],k0=jk(j),k1=j[0]+'|'+an;if(k1!==k0&&S.jug[t].some(x=>x!==j&&jk(x)===k1)){ui.ed.ok='Ya hay otro con ese nombre y esa edad en el club';return false;}
  const l0=T.lv;j[5]=lv;j[6]=te;j[4]=an;
  if(k1!==k0){if(S.mc){const c=k=>JSON.stringify(k).slice(1,-1);S.mc=JSON.parse(JSON.stringify(S.mc).split(c(k0)).join(c(k1)));}if(S.edi&&S.edi[k0]){S.edi[k1]=S.edi[k0];delete S.edi[k0];}ui.ed.k=k1;}
  PLANT.clear();S.jugN=(S.jugN||0)+1;T.lv=nivelJ(t);if(T.ob!=null)T.ob+=T.lv-l0;return true;
}
function edGuarda(){
  const E=ui.ed;if(!edCambio())return;
  if(E.q==='pl'){if(mcMio(E.t))S.mc.plata=E.pl;else S.teams[E.t].cj=E.pl;E.ok='Guardado';guardar();return;}
  const j=edJ(),k=E.k;S.edi=S.edi||{};const nu=!S.edi[k];if(nu)S.edi[k]=[j[5],j[6],j[4]];
  if(edPone(j,E.v[0],E.v[1],S.year-E.v[2])){E.ok='Guardado';guardar();}else if(nu)delete S.edi[k];
}
function edVuelve(){const j=edJ(),o=j&&S.edi&&S.edi[ui.ed.k];if(!o)return;if(edPone(j,...o)){delete S.edi[ui.ed.k];edJug(j);ui.ed.ok='Quedó como estaba';guardar();}}
function vEdi(){
  const E=ui.ed,t=E.t,T=S.teams[t],pas=(k,n,s,v)=>`<div class="ed-n"><span><b>${n}</b><small>${s}</small></span><button data-act="tiEdN" data-id="${k}" data-v="-1" aria-label="Bajar ${n.toLowerCase()}">−</button><strong class="num" data-ed="${k}" aria-live="polite">${v}</strong><button data-act="tiEdN" data-id="${k}" data-v="1" aria-label="Subir ${n.toLowerCase()}">+</button></div>`;
  if(E.q==='club'){
    const A=ligas().filter(l=>l.teams.some(x=>S.jug[x])),ps=[...new Set(A.map(l=>l.p))],p=E.p&&ps.includes(E.p)?E.p:T.p,ls=A.filter(l=>l.p===p),l=ls.find(x=>x.id===E.l)||ls.find(x=>x.teams.includes(t))||ls[0];
    return`<div class="mcw"><header class="mc-top">${CASA_BTN('tiEdJ','','Volver al club')}<h1>¿Qué club?</h1></header><div class="mc-filtro"><select data-ch="edPais" aria-label="País">${ps.map(q=>`<option value="${q}"${q===p?' selected':''}>${esc(PAISES[q]||q)}</option>`).join('')}</select><div class="chips linea">${ls.map(x=>chip('tiEdL',x.id,x.name,x===l)).join('')}</div></div>
<div class="mc-clubes">${l?l.teams.filter(x=>S.jug[x]).sort((a,b)=>S.teams[b].lv-S.teams[a].lv).map(x=>`<button class="mc-c" data-act="tiEdT" data-v="${x}" aria-pressed="${x===t}">${dot(x)}<b>${esc(nombre(x))}</b><span><i class="num">${lv(x)}</i> nivel</span><span>${plata(edPlata(x))}</span></button>`).join(''):''}</div></div>`;
  }
  const j=edJ(),o=j&&S.edi&&S.edi[E.k],pie=(b,x)=>`<p class="ed-av" role="status">${E.ok||(E.q==='pl'?'Dejá apretado el botón para ir más rápido':'')}</p><div class="ed-b">${b}<button class="btn prim ed-ok" data-act="tiEdOk" ${edCambio()?'':'disabled'}>Guardar</button></div>`;
  return`<div class="mcw"><header class="mc-top">${CASA_BTN('tiEdSale','','Volver')}<button class="mc-yo" data-act="tiEdQ" data-v="club">${dot(t)}<span><b>${esc(nombre(t))}</b><small>Tocá para cambiar de club</small></span></button><div class="mc-pl"><b class="num">${ecP(edPlata(t))}</b><small>para fichar</small></div><button class="btn" data-act="tiEdQ" data-v="${E.q==='pl'?'j':'pl'}">${E.q==='pl'?'Ver jugadores':'Cambiar la plata'}</button></header>
<div class="ed-g"><section class="ed-l">${edLista(t).map(x=>{const k=jk(x);return`<button data-act="tiEdJ" data-v="${esc(k)}" aria-pressed="${E.q==='j'&&k===E.k}"><i class="num">${x[1]||''}</i><span><b>${esc(x[0])}</b><small>${PUESTO[x[2]]}, ${edadJ(x)} años</small></span><em class="num">${x[5]}</em></button>`;}).join('')}</section>
<section class="mc-p">${E.q==='pl'?`<div class="ed-h"><h2>La plata del club</h2></div>${pas('pl','Para fichar','',ecP(E.pl))}${pie('')}`:j?`<div class="ed-h"><h2>${esc(j[0])}</h2>${o?`<span>Antes tenía nivel ${o[0]}</span>`:''}</div>${pas(0,'Nivel','Cómo juega hoy',E.v[0])}${pas(1,'Puede llegar','El techo que tiene',E.v[1])}${pas(2,'Edad','Años',E.v[2])}${pie(o?'<button class="btn" data-act="tiEdV">Dejarlo como estaba</button>':'')}`:'<p class="nota">Elegí un jugador.</p>'}</section></div></div>`;
}
let ED_T=null,ED_M=false;
function edAct(a,v,id){
  const E=ui.ed;if(a==='tiEdAbre'){edAbrir(v);return true;}if(!E)return false;
  if(a!=='tiEdN'){const L=$('.ed-l');E.sc=a==='tiEdT'||!L?0:L.scrollTop;Promise.resolve().then(()=>{const L=$('.ed-l');if(L&&ui.ed)L.scrollTop=E.sc;});}
  switch(a){
    case'tiEdN':if(ED_M){ED_M=false;return false;}edSuma(id,+v);return false;
    case'tiEdJ':{const j=v&&S.jug[E.t].find(x=>jk(x)===v);if(j)edJug(j);else edJug(edJ()||edLista(E.t)[0]);return true;}
    case'tiEdQ':E.ok='';E.q=v;if(v==='pl')E.pl=edPlata(E.t);if(v==='j')edJug(edJ()||edLista(E.t)[0]);if(v==='club'){E.p=S.teams[E.t].p;E.l=null;}return true;
    case'tiEdL':E.l=v;return true;
    case'tiEdT':E.t=v;edJug(edLista(v)[0]);return true;
    case'tiEdOk':edGuarda();return true;
    case'tiEdV':edVuelve();return true;
    case'tiEdSale':ui.ti=E.de;ui.ed=null;return true;
  }return false;
}
if(typeof document!=='undefined'&&document.addEventListener){ // dejar apretado para ir más rápido
  const para=()=>{clearTimeout(ED_T);clearInterval(ED_T);ED_T=null;};
  document.addEventListener('pointerdown',e=>{const b=e.target.closest&&e.target.closest('[data-act=tiEdN]');if(!b)return;ED_M=false;para();ED_T=setTimeout(()=>{ED_M=true;ED_T=setInterval(()=>ui.ed?edSuma(b.dataset.id,+b.dataset.v):para(),80);},380);});
  for(const k of['pointerup','pointercancel'])document.addEventListener(k,para);
}
/* --- moverse --- */
const tiPant=()=>!!ui.ti&&(ui.ti==='tienda'?tiHay():ui.ti==='edi'?edPuede():!!S.mc);
const vTi=()=>ui.ti==='tienda'?vTienda():ui.ti==='edi'?vEdi():ui.ti==='les'?vTiLes():vTiRes();
function tiAct(a,v,id){
  if(/^tiEd/.test(a))return edAct(a,v,id);
  switch(a){
    case'tiAbrir':if(!tiHay())return false;ui.ti='tienda';ui.tiM='';ui.tiC=null;scrollTo(0,0);return true;
    case'tiCerrar':ui.ti=null;ui.tiC=null;return true;
    case'tiCompra':tiCompra(v);return true;
    case'tiNo':ui.tiC=null;return true;
    case'tiSi':{const k=ui.tiC;ui.tiC=null;if(k&&!tiApp())tiDar(k);return true;}
    case'tiOculta':S.mc.sinTi=!S.mc.sinTi;ui.tiC=null;guardar();return true;
    case'tiVer':ui.ti='res';return true;
    case'tiRep':if(tiPuede())tiAnuncio(()=>{if(tiPuede())tiRepite();});return true;
    case'tiLes':if(tiTrata(v)){ui.ti='les';ui.tiL={k:v,p:'des'};}return true;
    case'tiPlan':ui.tiL.p=v;return true;
    case'tiMenos':tiAnuncio(()=>{if(ui.tiL)ui.tiL.an=1;});return true;
    case'tiCura':tiCura();ui.ti=null;guardar();return true;
    case'tiObra':tiAnuncio(()=>{const e=ec();if(e.ob[v]>1){e.ob[v]--;e.ad={...(e.ad||{}),[v]:S.year+'|'+S.se.fecha};guardar();}});return true;
    case'tiOferta':tiAnuncio(()=>{const O=ui.mrcO;if(!O)return;const it=mrcEstado().int[mrcVentana().id+'|'+O.t+'|'+O.k];if(it&&!it.ad){it.ad=1;it.n=2;it.x=0;O.r=null;guardar();}});return true;
    case'tiJuv':tiAnuncio(()=>{if(S.mc.juv===S.year)return;S.mc.juv=S.year;S.mc.can.push(canNace());ui.canT='juv';guardar();});return true;
  }return false;
}
