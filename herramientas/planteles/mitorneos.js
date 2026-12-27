/* ---------- los torneos de un paquete ----------
   La solapa Torneos del creador (vPkT: la lista y un resumen del elegido) y la pantalla de un torneo (vPkTorneo, ui.pk.v='torneo'), con una solapa por tema.
   Todo cambio pasa por pkTCam, que trabaja sobre una copia y la guarda con cdpHace: así Deshacer anda en todo. Los botones llevan data-act="pkTDo" data-v="función|dato|…" y los
   campos data-pkt="función|dato"; las funciones están en PKT y devuelven {mal:'por qué no'} si no se puede. En ui.pk: tor el torneo, ts la solapa, y lo elegido en cada una. */
const PKT_L={copa:256,fuentes:80,fechasLiga:200,fechasCopa:120,fechas:420,etapas:12};
const pkTO=n=>n+'.º',pkTPl=(n,s,p)=>`${n} ${n===1?s:p||s+'s'}`,pkTDe=n=>(n=String(n)).startsWith('El ')?'del '+n.slice(3):'de '+n;
const pkTP=p=>p==='INT'?'Internacionales':CDP.p.H.paises[p]||p;
// el nombre de una liga; con el país atrás si no es del mismo
const pkTNom=(c,p)=>!c?'un torneo que ya no está':p&&c.p!==p&&c.p!=='INT'&&!cdpN(c.name).includes(cdpN(pkTP(c.p)))?`${c.name} (${pkTP(c.p)})`:c.name;

/* ---- quiénes entran ----  se le presta al juego un mundo con los clubes del paquete y se le pregunta a él: así lo que se ve es lo que va a pasar */
let PKT_M={k:'',m:null};
function pkTMem(){const P=CDP.p,k=[P.id,P.us,P.un.length,P.re.length].join();if(PKT_M.k!==k)PKT_M={k,m:new Map(),S:{teams:Object.fromEntries(P.E),comps:[...P.C.values()],hist:[],se:null,year:P.H.anio,campeones:P.H.campeones||{},config:{},mc:null}};return PKT_M;}
function pkTHoy(c){ // los del primer año, en orden de cabezas de serie
  const M=pkTMem(),k=JSON.stringify([c.id,c.fuentes,c.sin,c.inicio,c.orden,c.p]);if(M.m.has(k))return M.m.get(k);let r=[];const S0=S;if(!pkTVuelta(c))try{S=M.S;r=clasificados({...c,fuentes:c.fuentes||[]},'anterior');}catch(e){r=[];}finally{S=S0;}M.m.set(k,r);return r;}
const pkTVa=c=>pkTHoy({...c,inicio:null}),pkTTeams=l=>l.teams.filter(i=>{const t=cdpT(i);return t&&!t.filial;});
// cuántos la juegan: los que de verdad entran, sin contar repetidos ni lugares que no existen. El lugar que sale de otra copa cuenta aunque el primer año no se sepa quién es
const pkTSabe=id=>{const l=(CDP.p.H.campeones||{})[id];return!!(l&&l.length&&cdpT(l[l.length-1][1]));};
const pkTN=c=>{if(c.type==='liga')return c.teams.length;const t=pkTVa(c).length;return t+(c.fuentes||[]).reduce((s,f,i)=>s+(f.copa&&!f.ultimas&&!f.sino&&cdpC(f.copa)?Math.max(0,f.hasta-f.desde+1-t+pkTVa({...c,fuentes:c.fuentes.filter((x,k)=>k!==i)}).length):0),0);};
// copas que se miran en redondo, o tan enredadas que contarlas no terminaría
function pkTVuelta(c){
  const G=id=>id===c.id?c:cdpC(id);let n=0;const pesa=(d,h)=>{if(h>6||n>4e3)return;for(const f of d&&d.fuentes||[])if(f.copa&&!f.ultimas&&!f.sino){n++;pesa(G(f.copa),h+1);}};pesa(c,0);if(n>4e3)return'Esta copa depende de demasiadas copas.';
  let m=0;const sin=(d,cam,h)=>{for(const x of d&&d.sin||[]){if(cam.includes(x)||h>12||++m>400)return true;if(sin(G(x),[...cam,x],h+1))return true;}return false;};return sin(c,[c.id],0)?'Esas copas se excluyen una a la otra y ninguna se podría armar.':'';
}
/* ---- lo que no se puede guardar, porque el juego se trabaría ---- */
const pkTX=(c,n)=>({etapas:c.etapas,campeon:c.campeon,teams:c.type==='liga'?c.teams:Array(Math.max(0,n)).fill(0)});
const pkTEtOk=(c,n)=>!!(c.etapas&&c.etapas.length)&&!revisarEtapas(pkTX(c,n)).length;
function pkTFechas(c,n=pkTN(c)){
  if(n<2)return 0;if(pkTEtOk(c,n)){const X=pkTX(c,n);return c.etapas.reduce((s,e)=>s+fechasEtapa(e,X),0);}
  return c.type==='liga'?(n%2?n:n-1)*(c.formato==='iv'?2:1):plan({...c,etapas:null},n).slots.length;}
function pkTTope(c){
  if((c.etapas||[]).length>PKT_L.etapas)return`Un torneo puede tener hasta ${PKT_L.etapas} etapas.`;
  if(c.type==='copa'){if((c.fuentes||[]).length>PKT_L.fuentes)return'Esa copa ya tiene demasiados cupos distintos.';const v=pkTVuelta(c);if(v)return v;const n=(c.fuentes||[]).reduce((s,f)=>s+(f.equipo?1:f.ultimas||f.cuantos||f.hasta-f.desde+1),0);if(Math.min(n,CDP.p.E.size)>PKT_L.copa)return`Serían ${n} clubes. En una copa entran hasta ${PKT_L.copa}.`;}
  const f=pkTFechas(c),t=c.type==='liga'?PKT_L.fechasLiga:PKT_L.fechasCopa;if(f>t)return`Así tendría ${f} fechas en un año, y entran hasta ${t}. Poné menos ruedas o más grupos.`;
  // las que se juegan al terminar las ligas van una atrás de la otra
  const de=(d,h)=>{if(h>6)return 0;const x=d.id===c.id?c:d;return pkTFechas(x)+Math.max(0,...(x.fuentes||[]).filter(q=>q.copa&&q.copa!==x.id).map(q=>cdpC(q.copa)).filter(q=>q&&(q.cuando!=='durante'||q.efecto)).map(q=>de(q,h+1)));};
  const lg=Math.max(0,...cdpLigas().map(l=>pkTFechas(l.id===c.id?c:l))),cola=c.type==='copa'&&(c.cuando!=='durante'||c.efecto)?de(c,0):0;if(lg+cola>PKT_L.fechas)return`El año tendría ${lg+cola} fechas, y entran hasta ${PKT_L.fechas}.`;return'';
}
// cambia un torneo: fn recibe una copia. Guarda solo lo que cambió
function pkTCam(id,fn,n='Cambiar torneo'){return cdpHace(n,P=>{
  const o=cdpC(id);if(!o)return cdpMal('Ese torneo ya no está.');const x=clone(o),r=fn(x,P);if(r&&r.mal)return r;
  if(x.type==='copa'&&!cdpIgual(x.fuentes,o.fuentes)&&cdpIgual(x.inicio,o.inicio))delete x.inicio;
  const t=pkTTope(x);if(t)return cdpMal(t);for(const k of CDP_KC)if(!['id','type','teams'].includes(k)&&!cdpIgual(o[k],x[k])){if(k==='baja')cdpBaja(o,x.baja||null);else cdpPC(o,k,x[k]);}return r;});}
// después de deshacer un borrado, los torneos quedan en el orden de la lista (es el que va al archivo)
function pkTOrdena(){const P=CDP.p,L=P.H.oc.filter(i=>P.C.has(i));let i=0,mal=false;for(const k of P.C.keys())if(L[i++]!==k){mal=true;break;}if(!mal)return;const m=L.map(i=>P.C.get(i));P.C.clear();for(const c of m)P.C.set(c.id,c);}
const pkTLista=p=>[...CDP.p.C.values()].filter(c=>c.p===p).map((c,i)=>[c,i]).sort(([a,i],[b,j])=>(a.type==='copa')-(b.type==='copa')||(a.type==='liga'?(a.tier||1)-(b.tier||1):0)||i-j).map(x=>x[0]);

/* ---- los cupos, en palabras ---- */
const pkTRan=(a,b,u)=>a===b?`El ${pkTO(a)}`:a===1&&!u?`Los ${b} primeros`:`Del ${pkTO(a)} al ${pkTO(b)}`;
const pkTCan=f=>f.equipo?1:f.ultimas?f.ultimas:f.lista?Math.min(f.cuantos,f.lista.length):f.paises?f.cuantos:f.hasta-f.desde+1;
function pkTCupo(f,p){
  if(f.equipo)return[(cdpT(f.equipo)||{n:'Un club que ya no está'}).n,'Entra siempre'];if(f.lista)return[`${f.cuantos} de ${pkTPl(f.lista.length,'club','clubes')}`,'Los que lleguen mejor de tu lista'];
  if(f.paises)return[`Los ${f.cuantos} mejores`,`De ${f.paises.length<3?lista(f.paises.map(pkTP)):f.paises.length+' países'}${f.tope?`, hasta ${f.tope} de cada uno`:''}`];const c=cdpC(f.copa||f.liga),n=pkTNom(c,p);
  if(f.ultimas)return[n,`Los campeones de los últimos ${f.ultimas} años`];
  if(f.copa)return[n,(f.desde===1&&f.hasta===1?'El campeón':f.desde===2&&f.hasta===2?'El finalista':f.desde===1&&f.hasta===2?'Los dos finalistas':pkTRan(f.desde,f.hasta))+(f.sino&&cdpC(f.sino)?`. Si ya entró, sigue ${cdpC(f.sino).name}`:'')];
  const k=f.hasta-f.desde+1;return[n,f.abajo?(f.desde===1?(k===1?'El último':`Los ${k} últimos`):`Del ${pkTO(f.desde)} al ${pkTO(f.hasta)} contando desde abajo`):pkTRan(f.desde,f.hasta)];
}

/* ---- ¿cierra? ----  [{s: solapa, g:'mal'|'ojo', t: qué pasa, a: [texto del botón, 'función|dato']}] */
const pkTRonda=q=>({2:'Final',4:'Semifinales',8:'Cuartos de final',16:'Octavos de final',32:'Dieciseisavos',64:'Treintaidosavos'}[q]||`Ronda de ${q}`);
const pkTReps=l=>cdpCopas().filter(c=>c.efecto&&c.efecto.arriba===l.id);
// cómo quedan la liga de arriba y la de abajo el año que viene, contando los repechajes
function pkTProy(l){
  const R=pkTReps(l),b=l.baja,lo=cdpC(b?b.a:R[0]&&R[0].efecto.abajo);if(!lo)return null;const D=b?b.n|0:0,U=b?(b.up??b.n)|0:0;let de=0,pl=0;
  for(const c of R)if(c.efecto.abajo===lo.id){pl+=c.efecto.plazas|0;for(const f of c.fuentes)if(f.liga===l.id)de+=Math.max(0,Math.min(f.hasta,l.teams.length)-f.desde+1);}
  const n=l.teams.length-D+U-de+pl;return{lo,n,D,U,de,pl,abajo:l.teams.length+lo.teams.length-n};}
// cuántos tienen que bajar y subir para que quede igual. Se toca lo menos posible: primero cuántos bajan, después cuántos suben, y si no da, los lugares de los repechajes
function pkTPar(l){
  const q=pkTProy(l);if(!q)return null;const mx=Math.max(0,Math.min(20,l.teams.length-2)),mu=Math.min(20,pkTTeams(q.lo).length-1),va=(U,D,de,pl)=>{const d=U-de+pl;if(d>=0&&d<=mx&&U<=mu)return{n:d,up:U};const u=D+de-pl;return u>=0&&u<=mu?{n:D,up:u}:null;};
  let r=va(q.U,Math.min(mx,q.D),q.de,q.pl);if(r)return{a:q.lo.id,...r,pl:{}};const pl={};let s=0;for(const c of pkTReps(l))if(c.efecto.abajo===q.lo.id){let d=0;for(const f of c.fuentes)if(f.liga===l.id)d+=Math.max(0,Math.min(f.hasta,l.teams.length)-f.desde+1);pl[c.id]=Math.max(1,Math.min(20,d));s+=pl[c.id];if(pl[c.id]>=pkTN(c))return null;}
  r=va(q.U,Math.min(mx,q.D),q.de,s)||va(0,0,q.de,s);return r?{a:q.lo.id,...r,pl}:null;}
function pkTEtMal(c,n){ // cosas de las etapas que se pueden arreglar solas
  const L=[],X=pkTX(c,n);if(!c.etapas)return L;const er=revisarEtapas(X);if(er.length)return[er[0]];
  c.etapas.forEach((e,i)=>{for(const x of e.entran||[]){const o=c.etapas.find(q=>q.id===x.e),t=!o?n:o.tipo==='llave'?cantEtapa(o,X):Math.max(...gruposDe(o,X));if((x.hasta||x.desde||1)>t)L.push(`“${e.n}” pide hasta el ${pkTO(x.hasta||x.desde)} ${o?`de “${o.n}”, y ahí ${o.zonas>1?'cada grupo tiene':'hay'} ${t}`:`y son ${n}`}`);}
    if(e.partidos&&e.partidos>Math.max(...gruposDe(e,X).map(k=>k%2?k:k-1)))L.push(`en “${e.n}” no alcanzan los rivales para jugar ${e.partidos} partidos cada uno`);if(e.zonas>1&&e.zonas>Math.floor(cantEtapa(e,X)/2))L.push(`en “${e.n}” no da para ${e.zonas} grupos`);});
  if(c.campeon==='titulos'&&!c.etapas.some(e=>e.titulo))L.push('ninguna etapa da un título, así que no habría campeón');return L;}
function pkTMira(c){
  const M=pkTMem(),k='mira'+c.id;if(M.m.has(k))return M.m.get(k);const L=[],di=(s,g,t,a)=>L.push({s,g,t,a});
  const tp=pkTTope(c);if(tp)di('juega','mal',tp,c.etapas?['Volver al formato simple','eSimple']:null);
  if(c.type==='liga'){
    const n=c.teams.length;if(n<2)di('clubes','mal',n?'Tiene un solo club.':'No tiene clubes.',['Completar hasta 10','clubesN|10']);
    else{for(const e of pkTEtMal(c,n).slice(0,2))di('juega',revisarEtapas(pkTX(c,n)).length?'mal':'ojo',Mayus(e)+'.',['Arreglarlo','eArregla']);}
    const q=pkTProy(c);if(q&&n>1){if(c.baja&&c.baja.n>=n)di('baja','mal','Bajan más clubes de los que hay.',['Que bajen 2','baja|n|2']);else if(q.n!==n)di('baja','ojo',`El año que viene quedaría con ${pkTPl(q.n,'club','clubes')} en vez de ${n}.`,pkTPar(c)?['Emparejarlo','bajaPar']:null);}
  }else{
    const F=c.fuentes||[],hoy=pkTVa(c),n=pkTN(c),sum=F.reduce((s,f)=>s+pkTCan(f),0);let ya=false;
    F.forEach((f,i)=>{if(!f.liga)return;const l=cdpC(f.liga);if(!l)return di('entran','mal','Un cupo sale de una liga que ya no está.',['Sacar ese cupo','cupoSaca|'+i]);const t=pkTTeams(l).length;if(f.hasta>t){ya=true;di('entran','ojo',`${l.name} tiene ${pkTPl(t,'club','clubes')} y el cupo llega al ${pkTO(f.hasta)}.`,f.desde>t?['Sacar ese cupo','cupoSaca|'+i]:[`Que llegue al ${pkTO(t)}`,`cupo|${i}|hasta|${t}`]);}});
    F.forEach((f,i)=>{if(!f.copa)return;const d=cdpC(f.copa);if(!d)return;
      if(f.copa===c.id&&!f.ultimas&&c.cuando!=='durante'){ya=true;di('entran','mal','Su propio campeón entra solo si la copa se juega durante el año.',['Jugarla durante el año','pon|cuando|durante']);}
      else if(c.cuando!=='durante'&&d.cuando!=='durante'&&(d.fuentes||[]).some(x=>x.copa===c.id)&&d.id!==c.id){ya=true;di('entran','mal',`Esta copa espera a ${d.name}, y ${d.name} espera a esta: no se jugaría ninguna.`,['Jugar esta durante el año','pon|cuando|durante']);}
      else if(c.cuando==='durante'&&f.desde===1&&!f.sino&&!pkTSabe(f.copa)){ya=true;di('entran','ojo',`${pkTVa(c).length<2?'El primer año no se juega: falta':'El primer año falta'} saber quién es el campeón de ${f.copa===c.id?'esta copa':d.name}.`,['Cargar los campeones','irHist|'+f.copa]);}});
    if(n<2)di('entran','mal',n?'La juega un solo club.':'Todavía no la juega nadie.',F.length?null:['Sumar los 8 mejores','cupo8']);
    else{
      if(sum>n&&!ya&&!F.some(f=>f.ultimas))di('entran','ojo',`Los cupos suman ${sum} y entran ${n}: hay clubes que entran por dos lados.`,null);
      if(c.inicio&&c.inicio.length!==n)di('entran','ojo',`El primer año juegan ${c.inicio.length} y después ${n}.`,['Que sea automático','iniNo']);
      const X=pkTEtMal(c,n);if(c.etapas){if(revisarEtapas(pkTX(c,n)).length)di('juega','mal',Mayus(X[0])+'. Así se jugaría por eliminación directa.',['Arreglarlo','eArregla']);else for(const e of X.slice(0,2))di('juega','ojo',Mayus(e)+'.',['Arreglarlo','eArregla']);}
      else if(conGrupos(c)){const G=c.grupos|0||1,mx=Math.max(1,Math.floor(n/2));
        if(c.formato==='grupos'&&n<4)di('juega','mal',`Son ${n} clubes, muy pocos para hacer grupos.`,['Jugar por eliminación','pon|formato|eliminacion']);
        else if(G>mx){const g=Math.max(1,Math.round(n/4));di('juega','ojo',`Con ${n} clubes no da para ${G} grupos.`,[g===1?'Hacer uno solo':`Hacer ${g}`,'pon|grupos|'+g]);}
        else{const t=tamGrupos(n,G),q=Math.min(...t);if(c.formato==='grupos'&&c.pasan>=q)di('juega','ojo',`Los grupos son de ${q} y pasan ${c.pasan}: no quedaría nadie afuera.`,q>1?[q===2?'Que pase uno':'Que pasen 2','pon|pasan|'+Math.min(2,q-1)]:null);}}
      if(c.efecto){const a=cdpC(c.efecto.arriba),b=cdpC(c.efecto.abajo);if(!a||!b||a===b)di('base','mal','Falta decir entre qué ligas reparte lugares.',null);else{if(c.efecto.plazas>=n)di('base','mal',`Reparte ${c.efecto.plazas} lugares y la juegan ${n}.`,['Que sea uno','efecto|plazas|1']);
        if(hoy.some(t=>!a.teams.includes(t)&&!b.teams.includes(t)))di('entran','ojo',`La juegan clubes que no son de ${a.name} ni de ${b.name}: si ganan, el lugar se pierde.`,null);
        const q=pkTProy(a);if(q&&q.lo===b&&q.n!==a.teams.length)di('base','ojo',`Con este repechaje, ${a.name} quedaría con ${pkTPl(q.n,'club','clubes')} en vez de ${a.teams.length}.`,pkTPar(a)?['Emparejarlo','bajaPar|'+a.id]:null);}}
    }}
  L.sort((a,b)=>(a.g==='ojo')-(b.g==='ojo'));M.m.set(k,L);return L;
}
// para la solapa Datos: lo que impide jugarlo o compartirlo
function pkTRevisa(di){for(const c of CDP.p.C.values())for(const x of pkTMira(c))if(x.g==='mal'&&!(x.s==='clubes'))di((x.s==='entran'&&/juega (un|nadie)/.test(x.t)?'c2':'tt'+x.s)+c.id,'mal',`${c.name}: ${x.t[0].toLowerCase()+x.t.slice(1).replace(/\.$/,'')}`,{t:c.type,id:c.id,campo:x.s});}
const PKT_IR={name:'base',tier:'base',nivel:'clubes',teams:'clubes',etapas:'juega',formato:'juega',baja:'baja',fuentes:'entran'};
function pkTIr(z){const K=ui.pk,c=cdpC(z.id);if(c&&z.campo)pkTAbre(c.id,PKT_IR[z.campo]||z.campo);}

/* ---- las etapas ---- */
const pkTNuevaE=c=>{let k=1;while((c.etapas||[]).some(e=>e.id==='e'+k))k++;return'e'+k;};
// deja las etapas en condiciones de jugarse con n clubes, tocando lo menos posible
function pkTArregla(c,n){
  const X=pkTX(c,n),ya=[];if(!c.etapas||!c.etapas.length)return;
  c.etapas=c.etapas.filter((e,i)=>{
    const ant=ya[ya.length-1],tam=x=>{if(x==='anual'||x==='entrada')return n;const o=ya.find(q=>q.id===x);return o.tipo==='llave'?cantEtapa(o,X):Math.max(...gruposDe(o,X));};if(!e.n||!e.n.trim())e.n='Etapa '+(i+1);
    if(e.puestos){e.puestos=e.puestos.filter(p=>p[0]<n).map(([a,b])=>[a,Math.min(b,n)]).filter(p=>p[1]>p[0]);if(!e.puestos.length){delete e.puestos;delete e.nombres;}else e.puestos[e.puestos.length-1][1]=n;}
    if(e.entran){e.entran=e.entran.filter(x=>x.e==='anual'||x.e==='entrada'||ya.some(q=>q.id===x.e));for(const x of e.entran){const t=tam(x.e);x.desde=Math.min(x.desde||1,t);x.hasta=Math.max(x.desde,Math.min(x.hasta||x.desde,t));}if(!e.entran.length)delete e.entran;}
    if(e.directo){e.directo=e.directo.filter(d=>ya.some(q=>q.id===d));if(!e.directo.length)delete e.directo;}
    if(e.tipo==='llave'&&!e.total&&(cantEtapa(e,X)<2||!e.entran&&ant))e.entran=ant?[{e:ant.id,desde:1,hasta:Math.max(1,Math.min(ant.zonas>1?2:4,tam(ant.id)))}]:undefined;if(!e.entran)delete e.entran;
    if(e.total&&(e.total<2||e.total>n))e.total=Math.max(2,Math.min(n,e.total));if(cantEtapa(e,X)<2)delete e.entran;
    const q=cantEtapa(e,X);if(e.zonas>1){e.zonas=Math.max(1,Math.min(e.zonas,Math.floor(q/2)));if(e.zonas<2)for(const k of['zonas','extra','cruza','reparto','soloExtra','fijos','regiones'])delete e[k];}
    if(e.tipo==='todos'&&e.partidos){const m=Math.max(1,...gruposDe(e,X).map(k=>k%2?k:k-1));if(e.partidos>m)e.partidos=m;}ya.push(e);X.etapas=ya;return true;});
  if(c.campeon==='titulos'?!c.etapas.some(e=>e.titulo):c.campeon!=='anual'&&!c.etapas.some(e=>e.id===c.campeon)){const u=c.etapas[c.etapas.length-1];c.campeon=u.tipo==='llave'?u.id:'anual';}
}
// un modelo de los que ya trae el juego, también para una copa
function pkTModelo(c,k,n){if(c.type==='liga')return ponerModelo(c,k);const x={teams:Array(n).fill(0)};ponerModelo(x,k);if(x.etapas){c.etapas=x.etapas;c.campeon=x.campeon;c.modelo=k;}else{delete c.etapas;delete c.campeon;delete c.modelo;}}
const pkTMod=(c,n)=>c.type==='liga'?modeloDe(c):c.etapas?c.modelo&&JSON.stringify(((MODELOS.find(x=>x[0]===c.modelo)||[0,0,0,()=>null])[3](n)||{}).etapas)===JSON.stringify(c.etapas)?c.modelo:'medida':'';

/* ---- lo que hacen los botones ----  cada función recibe el id del torneo abierto y los datos */
const pkTInt=(v,a,b)=>cdpEnt(v,a,b,a);
const pkTEt=(id,i,fn)=>pkTCam(id,(c,P)=>{const e=(c.etapas||[])[i];if(!e)return cdpMal('Esa etapa ya no está.');const r=fn(e,c,P);if(!(r&&r.mal))delete c.modelo;return r;},'Cambiar etapa');
const PKT={
  nombre:(id,v)=>pkTCam(id,c=>{const n=cdpTx(v,CDP_LIM.torneo);if(!n)return cdpMal('El torneo necesita un nombre.');c.name=n;}),
  pais:(id,v)=>{const r=pkTCam(id,(c,P)=>{if(!P.H.paises[v]&&!(c.type==='copa'&&v==='INT'))return cdpMal('Ese país no está en el paquete.');c.p=v;});if(!r.mal)ui.pk.paisT=v;return r;},
  // un dato suelto. Lo que no va con su tipo se saca
  pon:(id,k,v)=>pkTCam(id,c=>{const N={grupos:[1,32],pasan:[1,16],tier:[1,9],promTemp:[1,10]}[k],O={formato:c.type==='liga'?['iv','i']:['eliminacion','grupos','todos'],cuando:['durante','despues'],cruces:['posicion','sorteo'],orden:['puesto','lista'],desempate:['dg','victorias','entre'],descenso:['anual','promedio','mixto']}[k];
    if(N)c[k]=pkTInt(v,...N);else if(O){if(!O.includes(v))return;c[k]=v;}else if(['gruposIV','llavesIV','finalUnica'].includes(k))c[k]=v==='1';else return;
    if(k==='formato'&&c.type==='copa'){delete c.etapas;delete c.campeon;delete c.modelo;delete c.puntos;delete c.desempate;const n=pkTN(c);if(v!=='eliminacion'&&n>3&&(!c.grupos||n/c.grupos<3||v==='grupos'&&c.grupos<2))c.grupos=Math.max(v==='grupos'?2:1,Math.round(n/4));if(v==='grupos')c.pasan=Math.max(1,Math.min(c.pasan||2,Math.max(1,Math.floor(n/c.grupos)-1)));}}),
  puntos:(id,i,v)=>pkTCam(id,c=>{const p=(c.puntos||[3,1,0]).slice();p[i]=pkTInt(v,0,10);if(i==0)p[0]=Math.max(1,p[0]);for(let k=+i+1;k<3;k++)p[k]=Math.min(p[k],p[k-1]);for(let k=i-1;k>=0;k--)p[k]=Math.max(p[k],p[k+1]);if(p.join()==='3,1,0')delete c.puntos;else c.puntos=p;}),
  cada:(id,k,v)=>pkTCam(id,(c,P)=>{const x=c.cada||{n:2,desde:P.H.anio};if(k==='n'&&+v<2||k==='no')return void delete c.cada;x[k]=k==='n'?pkTInt(v,2,10):pkTInt(v,1950,2150);c.cada=x;}),
  gana:(id,v)=>pkTCam(id,(c,P)=>{if(v!=='lugar'){delete c.efecto;return;}const L=cdpLigas().filter(l=>l.p===c.p),a=L.find(l=>l.baja)||L[0]||cdpLigas()[0],b=a&&(cdpC((a.baja||{}).a)||cdpLigas().find(l=>l!==a&&l.p===a.p)||cdpLigas().find(l=>l!==a));if(!b)return cdpMal('Hacen falta dos ligas: una donde se gana el lugar y otra para los que pierden.');c.efecto={arriba:a.id,abajo:b.id,plazas:1};c.cuando='despues';delete c.cada;}),
  efecto:(id,k,v)=>pkTCam(id,c=>{if(!c.efecto)return;if(k==='plazas')c.efecto.plazas=pkTInt(v,1,20);else{const o=k==='arriba'?'abajo':'arriba';if(c.efecto[o]===v)c.efecto[o]=c.efecto[k];c.efecto[k]=v;}}),
  sin:(id,v)=>pkTCam(id,(c,P)=>{if(!v)return;const L=c.sin||[];if(L.includes(v))c.sin=L.filter(x=>x!==v);else{if(L.length>7)return cdpMal('Son hasta 8 copas.');c.sin=[...L,v];
    // esa se tiene que armar antes: va primero en la lista
    const o=P.H.oc.filter(x=>x!==id);o.splice(o.indexOf(v)+1,0,id);if(P.H.oc.indexOf(id)<P.H.oc.indexOf(v))cdpPH('oc',o);}if(!c.sin.length)delete c.sin;}),
  // cupos
  cupo:(id,i,k,v)=>pkTCam(id,c=>{const f=(c.fuentes||[])[i];if(!f)return cdpMal('Ese cupo ya no está.');
    if(k==='liga'){if(!cdpC(v))return;f.liga=v;const t=pkTTeams(cdpC(v)).length;f.hasta=Math.max(1,Math.min(f.hasta,t));f.desde=Math.min(f.desde,f.hasta);}else if(k==='copa'){if(cdpC(v))f.copa=v;}
    else if(k==='sino'){if(cdpC(v))f.sino=v;else delete f.sino;}else if(k==='abajo'){const n=f.hasta-f.desde+1;f.desde=1;f.hasta=n;if(v==='1')f.abajo=true;else delete f.abajo;}
    else if(k==='desde'){f.desde=pkTInt(v,1,99);f.hasta=Math.max(f.hasta,f.desde);}else if(k==='hasta'){f.hasta=pkTInt(v,1,99);f.desde=Math.min(f.desde,f.hasta);}else if(k==='can')f.hasta=f.desde+pkTInt(v,1,99)-1;
    else if(k==='quien'){[f.desde,f.hasta]=v.split('-').map(Number);}else if(k==='ultimas')f.ultimas=pkTInt(v,1,20);else if(k==='cuantos')f.cuantos=pkTInt(v,1,f.lista?f.lista.length:128);
    else if(k==='tope'){if(+v)f.tope=pkTInt(v,1,64);else delete f.tope;}else if(k==='pais'){f.paises=f.paises.includes(v)?f.paises.filter(x=>x!==v):[...f.paises,v];if(!f.paises.length)return cdpMal('Tiene que quedar al menos un país.');}
    else if(k==='conti'){const z=((CDP.p.H.continentes||[])[v]||[0,[]])[1],si=z.every(p=>f.paises.includes(p)),q=si?f.paises.filter(p=>!z.includes(p)):[...new Set([...f.paises,...z])];if(!q.length)return cdpMal('Tiene que quedar al menos un país.');f.paises=q;}
    else if(k==='listaNo'){f.lista=f.lista.filter(x=>x!==v);f.cuantos=Math.min(f.cuantos,f.lista.length);if(!f.lista.length)c.fuentes.splice(i,1);}
    else if(k==='sube'){const j=+i+ +v;if(c.fuentes[j]){[c.fuentes[i],c.fuentes[j]]=[c.fuentes[j],c.fuentes[i]];ui.pk.cu=j;}}},'Cambiar cupo'),
  cupoSaca:(id,i)=>{const r=pkTCam(id,c=>{c.fuentes.splice(i,1);},'Sacar cupo');if(!r.mal)ui.pk.cu=null;return r;},
  cupoMas:(id,q)=>{const r=pkTCam(id,(c,P)=>{const F=c.fuentes=c.fuentes||[],L=cdpLigas(),C=cdpCopas().filter(x=>!x.efecto);
    if(q==='liga'){const us=F.map(f=>f.liga),l=c.efecto?cdpC(us.includes(c.efecto.abajo)?c.efecto.arriba:c.efecto.abajo):L.filter(x=>(c.p==='INT'?(x.tier||1)===1:x.p===c.p)&&!us.includes(x.id)).sort((a,b)=>(a.tier||1)-(b.tier||1))[0]||L.find(x=>x.p===c.p)||L[0];if(!l)return cdpMal('Primero hace falta una liga.');const t=pkTTeams(l).length,de=Math.max(0,...F.filter(f=>f.liga===l.id&&!f.abajo).map(f=>f.hasta))+1;if(de>t)return cdpMal('De esa liga ya entran todos.');F.push({liga:l.id,desde:de,hasta:Math.min(t,de+(c.p==='INT'?1:3))});}
    else if(q==='copa'){const o=C.find(x=>x.id!==id&&x.p===c.p&&!F.some(f=>f.copa===x.id))||C.find(x=>x.id!==id)||c,l=L.filter(x=>x.p===o.p).sort((a,b)=>(a.tier||1)-(b.tier||1))[0];F.push({copa:o.id,desde:1,hasta:1,...(l?{sino:l.id}:{})});}
    else if(q==='ultimas'){F.push({copa:id,ultimas:4});}
    else if(q==='paises'){const z=P.H.continentes&&P.H.continentes[0],con=new Set(cdpClubes().map(t=>t.p));F.push({paises:c.p!=='INT'?[c.p]:(z?z[1]:Object.keys(P.H.paises)).filter(p=>con.has(p)),cuantos:8,...(c.p==='INT'?{tope:2}:{})});}},'Sumar cupo');
    if(!r.mal){ui.pk.cu=cdpC(id).fuentes.length-1;ui.pk.mas=0;}return r;},
  cupo8:id=>pkTCam(id,c=>{const l=cdpLigas().filter(x=>x.p===c.p).sort((a,b)=>(a.tier||1)-(b.tier||1))[0];if(l)c.fuentes=[{liga:l.id,desde:1,hasta:Math.min(8,pkTTeams(l).length)}];else c.fuentes=[{paises:[...new Set(cdpClubes().map(t=>t.p))],cuantos:8,tope:2}];},'Sumar cupo'),
  // desde el lado de la liga: los puestos a..b van o no van a esa copa
  zona:(id,co,a,b,si)=>{const l=cdpC(id),n=pkTTeams(l).length;return pkTCam(co,c=>{const F=c.fuentes||[],s=pkTZona(c,id,n);for(let i=+a;i<=+b;i++)si==='1'?s.add(i):s.delete(i);const R=[];for(let i=1;i<=n;i++)if(s.has(i)){const u=R[R.length-1];if(u&&u.hasta===i-1)u.hasta=i;else R.push({liga:id,desde:i,hasta:i});}
    const i=F.findIndex(f=>f.liga===id),q=F.filter(f=>f.liga!==id);q.splice(i<0?q.length:F.slice(0,i).filter(f=>f.liga!==id).length,0,...R);if(!q.length)return cdpMal('Esa copa se quedaría sin clubes. Sumale otro cupo antes.');c.fuentes=q;},'Cambiar clasificados');},
  // a mano, el primer año
  iniSi:id=>pkTCam(id,c=>{c.inicio=pkTVa(c);if(c.inicio.length<2)return cdpMal('Primero la copa necesita clubes.');}),iniNo:id=>{ui.pk.bq=null;return pkTCam(id,c=>{delete c.inicio;});},
  iniSaca:(id,t)=>pkTCam(id,c=>{c.inicio=(c.inicio||[]).filter(x=>x!==t);if(c.inicio.length<2)return cdpMal('Tienen que quedar al menos dos.');}),
  // clubes de la liga
  clubesN:(id,v)=>cdpHace('Cantidad de clubes',()=>{const r=cdpCantidad(id,v);if(r.mal)return r;const t=pkTTope(cdpC(id));if(t)return cdpMal(t);}),
  clubNuevo:id=>{const r=cdpHace('Club nuevo',()=>{const r=cdpClubMas(id);if(r.mal)return r;const t=pkTTope(cdpC(id));return t?cdpMal(t):r;});if(!r.mal)ui.pk.cl=r.id;return r;},
  clubOrden:(id,t,j)=>cdpHace('Ordenar la liga',()=>{const l=cdpC(id),L=l.teams.filter(x=>x!==t);L.splice(pkTInt(j,1,l.teams.length)-1,0,t);cdpPC(l,'teams',L);}),
  porNivel:id=>cdpHace('Ordenar la liga',()=>{const l=cdpC(id);cdpPC(l,'teams',l.teams.slice().sort((a,b)=>cdpT(b).lv-cdpT(a).lv));}),
  clubVa:(id,t,li)=>{if(!li)return;const r=cdpHace('Mover club',()=>{const a=cdpLigaDe(t);if(a&&a.teams.length<=2)return cdpMal(`${a.name} se quedaría sin clubes. Sumale uno antes.`);const r=cdpMueve(t,li==='-'?null:li);if(r&&r.mal)return r;const x=li!=='-'&&pkTTope(cdpC(li));if(x)return cdpMal(x);});if(!r.mal){ui.pk.cl=null;ui.pk.dice=li==='-'?`${cdpT(t).n} quedó sin liga.`:`${cdpT(t).n} pasó a ${cdpC(li).name}.`;}return r;},
  // historia
  anio:(id,y,q)=>cdpHace('Campeones de antes',P=>{const H={...(P.H.campeones||{})},L=(H[id]||[]).filter(x=>x[0]!==+y);y=pkTInt(y,1850,P.H.anio-1);if(q)L.push([y,q]);if(L.length>250)return cdpMal('Entran hasta 250 años.');L.sort((a,b)=>a[0]-b[0]);if(L.length)H[id]=L;else delete H[id];cdpPH('campeones',Object.keys(H).length?H:null);ui.pk.an=q?y:null;}),
  anioCambia:(id,y,v)=>cdpHace('Campeones de antes',P=>{const H={...(P.H.campeones||{})},L=(H[id]||[]).slice(),i=L.findIndex(x=>x[0]===+y);v=pkTInt(v,1850,P.H.anio-1);if(i<0){ui.pk.an=v;return;}if(L.some((x,k)=>k!==i&&x[0]===v))return cdpMal(`${v} ya tiene campeón.`);L[i]=[v,L[i][1]];L.sort((a,b)=>a[0]-b[0]);H[id]=L;cdpPH('campeones',H);ui.pk.an=v;}),
  previa:(id,y,t,k,v)=>cdpHace('Puntos de antes',P=>{const H=clone(P.H.previas||{}),A=H[id]=H[id]||{},Y=A[y]=A[y]||{},x=(Y[t]||[0,Math.max(1,pkTFechas(cdpC(id)))]).slice();x[k]=pkTInt(v,k==='1'?1:0,k==='1'?400:4000);x[0]=Math.min(x[0],x[1]*((cdpC(id).puntos||[3])[0]));Y[t]=x;cdpPH('previas',H);}),
  previaNo:id=>cdpHace('Puntos de antes',P=>{const H=clone(P.H.previas||{});delete H[id];cdpPH('previas',Object.keys(H).length?H:null);}),
  // ascensos y descensos
  bajaA:(id,v)=>cdpHace('Descenso',()=>{const o=cdpC(id),u=v&&cdpC(v);if(!u)return pkTCam(id,c=>{c.baja=null;});for(let x=u,i=0;x&&i<9;i++,x=x.baja&&cdpC(x.baja.a))if(x.id===id)return cdpMal(`${u.name} ya baja a esta liga: no pueden bajar una a la otra.`);
    const m=Math.max(0,Math.min(20,o.teams.length-2)),n=o.baja?o.baja.n:Math.min(2,m),r=pkTCam(id,c=>{c.baja={a:v,n:Math.min(m,n),up:Math.min(Math.max(0,u.teams.length-1),o.baja?o.baja.up??n:n)};});if(r&&r.mal)return r;if(u.tier<=o.tier)cdpPC(u,'tier',Math.min(9,o.tier+1));}),
  baja:(id,k,v)=>pkTCam(id,c=>{if(!c.baja)return;const ig=(c.baja.up??c.baja.n)===c.baja.n,q=pkTInt(v,0,k==='n'?Math.max(0,Math.min(20,c.teams.length-2)):20);if(c.baja.up==null)c.baja.up=c.baja.n;c.baja[k]=q;if(ig&&!pkTReps(c).length)c.baja.n=c.baja.up=q;}),
  // que la liga no cambie de tamaño
  bajaPar:(id,o)=>cdpHace('Emparejar la liga',()=>{const c=cdpC(o||id),q=c&&pkTPar(c);if(!q)return cdpMal('Eso hay que acomodarlo a mano: cambiá cuántos juegan el repechaje.');for(const k in q.pl)cdpPC(cdpC(k),'efecto',{...cdpC(k).efecto,plazas:q.pl[k]});cdpBaja(c,{a:q.a,n:q.n,up:q.up});}),
  repe:(id,q)=>{const r=cdpHace('Repechaje',P=>{const a=cdpC(id),b=a&&a.baja&&cdpC(a.baja.a);if(!b)return cdpMal('Primero elegí a qué liga bajan.');const n=a.teams.length,D=a.baja.n,U=a.baja.up??D,t=pkTTeams(b).length;let F,pl=1;
      if(q==='cruce'){F=[{liga:a.id,desde:n-D,hasta:n-D},{liga:b.id,desde:U+1,hasta:U+1}];if(n-D<2||U+1>t)return cdpMal('No alcanzan los clubes para un repechaje.');}
      else if(q==='doble'){F=[{liga:a.id,desde:n-D-1,hasta:n-D},{liga:b.id,desde:U+1,hasta:U+2}];pl=2;if(n-D<4||U+2>t)return cdpMal('No alcanzan los clubes para un repechaje.');}
      else{ // uno de los que subían derecho pasa a salir del reducido; si no subía nadie, baja uno más
        const u=U>=D&&D>0?D-1:U,h=Math.min(t,u+4);if(h-u<2)return cdpMal('No alcanzan los clubes de abajo.');F=[{liga:b.id,desde:u+1,hasta:h}];cdpBaja(a,{...a.baja,n:D||1,up:u});}
      const c={...clone(COPA0),id:cdpIdC('promo'),name:cdpTx((q==='reducido'?'Reducido ':'Repechaje ')+pkTDe(a.name),CDP_LIM.torneo),p:a.p,cuando:'despues',llavesIV:q!=='reducido',finalUnica:q==='reducido',orden:'lista',efecto:{arriba:a.id,abajo:b.id,plazas:pl},fuentes:F};
      if(q==='doble'){c.etapas=[{id:'e1',n:'Repechaje',tipo:'llave',iv:true,finalIV:true,rondas:1}];c.campeon='e1';}
      if(P.C.size>=CDP_LIM.torneos)return cdpMal('No entran más torneos.');cdpMasUno('c',c);const x=pkTTope(c);if(x)return cdpMal(x);
      return cdpOk({id:c.id});});return r;},
  // etapas
  modelo:(id,k)=>{ui.pk.et=null;return pkTCam(id,c=>pkTModelo(c,k,pkTN(c)));},
  eSimple:id=>{ui.pk.et=null;return pkTCam(id,c=>{if(c.type==='liga'){ponerModelo(c,'iv');return;}delete c.etapas;delete c.campeon;delete c.modelo;delete c.puntos;delete c.desempate;});},
  eMedida:id=>{const r=pkTCam(id,c=>{const n=pkTN(c);if(!c.etapas){c.etapas=c.type==='liga'?[{id:'e1',n:'Fase regular',tipo:'todos',vueltas:c.formato==='iv'?2:1}]:c.formato!=='eliminacion'&&n>=4?[{id:'e1',n:'Fase de grupos',tipo:'todos',vueltas:c.gruposIV?2:1,zonas:Math.max(1,Math.min(c.grupos||2,Math.floor(n/2)))},{id:'e2',n:'Eliminatoria',tipo:'llave',iv:!!c.llavesIV,finalIV:!c.finalUnica,entran:[{e:'e1',desde:1,hasta:Math.max(1,c.pasan||2)}]}]:[{id:'e1',n:'Eliminatoria',tipo:'llave',iv:!!c.llavesIV,finalIV:!c.finalUnica}];c.campeon=c.type==='liga'?'anual':c.etapas[c.etapas.length-1].id;pkTArregla(c,n);}delete c.modelo;});if(!r.mal)ui.pk.et=cdpC(id).etapas[0].id;return r;},
  eArregla:id=>pkTCam(id,c=>{const n=pkTN(c);pkTArregla(c,n);delete c.modelo;if(revisarEtapas(pkTX(c,n)).length){if(c.type==='liga')ponerModelo(c,'iv');else{delete c.etapas;delete c.campeon;}}},'Arreglar el formato'),
  eMas:(id,q)=>{const r=pkTCam(id,c=>{const n=pkTN(c),k=pkTNuevaE(c),u=c.etapas[c.etapas.length-1];c.etapas.push(q==='llave'?{id:k,n:c.etapas.some(e=>e.n==='Playoffs')?'Final':'Playoffs',tipo:'llave',entran:[{e:u.id,desde:1,hasta:u.zonas>1?2:u.tipo==='llave'?2:4}]}:q==='puestos'?{id:k,n:'Tabla partida',tipo:'todos',vueltas:1,puestos:[[1,Math.ceil(n/2)],[Math.ceil(n/2)+1,n]]}:{id:k,n:'Fase '+(c.etapas.length+1),tipo:'todos',vueltas:1});delete c.modelo;pkTArregla(c,n);if(q==='llave'&&c.campeon!=='titulos')c.campeon=k;},'Sumar etapa');if(!r.mal){const E=cdpC(id).etapas;ui.pk.et=E[E.length-1].id;ui.pk.mas=0;}return r;},
  eSaca:(id,i)=>{const r=pkTEt(id,i,(e,c)=>{if(c.etapas.length<2)return cdpMal('Tiene que quedar una etapa.');c.etapas.splice(i,1);pkTArregla(c,pkTN(c));});if(!r.mal)ui.pk.et=null;return r;},
  eSube:(id,i,d)=>pkTEt(id,i,(e,c)=>{const j=+i+ +d;if(!c.etapas[j])return;[c.etapas[i],c.etapas[j]]=[c.etapas[j],c.etapas[i]];pkTArregla(c,pkTN(c));}),
  eNom:(id,i,v)=>pkTEt(id,i,e=>{const n=cdpTx(v,CDP_LIM.torneo);if(!n)return cdpMal('La etapa necesita un nombre.');e.n=n;}),eTit:(id,i,v)=>pkTEt(id,i,(e,c)=>{const n=cdpTx(v,CDP_LIM.torneo);if(n)e.titulo=n;else{delete e.titulo;pkTArregla(c,pkTN(c));}}),
  eCamp:(id,v)=>pkTCam(id,c=>{if(v==='titulos'&&!c.etapas.some(e=>e.titulo))for(const e of c.etapas.filter((e,i)=>e.tipo==='llave'||c.etapas.length===1||!c.etapas.some(q=>q.tipo==='llave')))e.titulo=e.n;c.campeon=v;delete c.modelo;}),
  eTipo:(id,i,v)=>pkTEt(id,i,(e,c)=>{const n=pkTN(c);for(const k of['puestos','nombres','arrastra','fijos','regiones'])delete e[k];if(v==='llave'){e.tipo='llave';for(const k of['vueltas','partidos','zonas','reparto','extra','cruza','suma','soloExtra'])delete e[k];}else{e.tipo='todos';e.vueltas=e.vueltas||1;for(const k of['iv','finalIV','mejor','mejorF','golVis','tercero','cruces','rondas','total','directo','parejas'])delete e[k];}if(v==='puestos'){const m=Math.ceil(n/2);e.puestos=[[1,m],[m+1,n]];delete e.entran;delete e.zonas;delete e.partidos;}pkTArregla(c,n);}),
  // un dato de la etapa
  e:(id,i,k,v)=>pkTEt(id,i,(e,c)=>{const n=pkTN(c);
    if(k==='vueltas'){e.vueltas=pkTInt(v,1,4);delete e.partidos;}else if(k==='partidos'){if(+v)e.partidos=pkTInt(v,1,40);else delete e.partidos;}
    else if(k==='zonas'){const z=pkTInt(v,1,Math.min(32,Math.max(1,Math.floor(cantEtapa(e,pkTX(c,n))/2))));for(const q of['fijos','regiones','nombres'])delete e[q];if(z>1)e.zonas=z;else for(const q of['zonas','extra','cruza','reparto','soloExtra'])delete e[q];if(z>1)delete e.partidos;}
    else if(k==='extra'){if(+v)e.extra=pkTInt(v,1,20);else delete e.extra;}else if(k==='reparto'){e.reparto=v;delete e.fijos;delete e.regiones;}else if(k==='suma'){if(v==='1')delete e.suma;else e.suma=false;}else if(['cruza','golVis','tercero'].includes(k)){if(v==='1')e[k]=true;else delete e[k];}
    else if(k==='serie'||k==='serieF'){const m=k==='serie'?'mejor':'mejorF',q=k==='serie'?'iv':'finalIV';delete e[m];delete e[q];if(v==='2')e[q]=true;else if(+v>2)e[m]=+v;}
    else if(k==='cruces')e.cruces=v;else if(k==='rondas'){if(+v)e.rondas=pkTInt(v,1,8);else delete e.rondas;}else if(k==='total'){if(+v>1)e.total=pkTInt(v,2,Math.min(256,n));else delete e.total;}
    else if(k==='directo'){const L=e.directo||[];e.directo=L.includes(v)?L.filter(x=>x!==v):[...L,v];if(!e.directo.length)delete e.directo;}else if(k==='arrastra'){if(v==='todo')delete e.arrastra;else e.arrastra=v;}
    else if(k==='corte'){const[j,q]=v.split(':').map(Number),a=e.puestos[j],b=e.puestos[j+1];if(!a||!b)return;const x=Math.max(a[0]+1,Math.min(b[1]-2,q));a[1]=x;b[0]=x+1;}
    else if(k==='parteMas'){const L=e.puestos,j=L.reduce((m,p,q)=>p[1]-p[0]>L[m][1]-L[m][0]?q:m,0),[a,b]=L[j];if(b-a<3)return cdpMal('No quedan clubes para otro grupo.');const m=Math.floor((a+b)/2);L.splice(j,1,[a,m],[m+1,b]);delete e.nombres;}
    else if(k==='parteNo'){const L=e.puestos;if(L.length<2)return;const[a]=L.splice(+v,1);if(+v)L[v-1][1]=a[1];else L[0][0]=a[0];delete e.nombres;}
    else if(k==='nombre'){const j=v.indexOf(':'),q=+v.slice(0,j),t=cdpTx(v.slice(j+1),24),N=Array.from({length:(e.puestos||[]).length||e.zonas||1},(_,x)=>(e.nombres||[])[x]||pkTGr(e,x));N[q]=t||pkTGr({...e,nombres:null},q);e.nombres=N;}}),
  entra:(id,i,j,k,v)=>pkTEt(id,i,(e,c)=>{const n=pkTN(c),L=e.entran||(e.entran=[]),x=L[j];if(k==='mas'){const u=c.etapas[i-1];L.push(u?{e:u.id,desde:1,hasta:u.tipo==='llave'?1:u.zonas>1?2:4}:{e:'entrada',desde:1,hasta:Math.ceil(n/2)});pkTArregla(c,n);return;}if(!x)return;
    if(k==='saca'){L.splice(j,1);if(!L.length)delete e.entran;}else if(k==='e'){x.e=v;delete x.mejores;const o=c.etapas.find(q=>q.id===v);if(o&&o.tipo==='llave')x.desde=x.hasta=1;}else if(k==='desde'){x.desde=pkTInt(v,1,n);x.hasta=Math.max(x.hasta||1,x.desde);}else if(k==='hasta'){x.hasta=pkTInt(v,1,n);x.desde=Math.min(x.desde||1,x.hasta);}else if(k==='mejores'){if(+v)x.mejores=pkTInt(v,1,64);else delete x.mejores;}}),
  // imagen, color, importancia y en qué parte del año se juega (las funciones vienen con parche_mas)
  img:(id,k,v)=>cdpComp(id,{[k]:v===''||v==null?null:k==='imp'?+v:v}),tramo:(id,a,b)=>cdpComp(id,{tramo:a==='no'?null:[+a,+b]}),
  irHist:(id,o)=>{pkTAbre(o,'hist');},irCopa:(id,o)=>{pkTAbre(o,'entran');},
  // la lista
  mueve:(id,d)=>cdpHace('Ordenar torneos',P=>{const c=cdpC(id),L=pkTLista(c.p).filter(x=>x.type===c.type&&(c.type==='copa'||(x.tier||1)===(c.tier||1))),i=L.indexOf(c),o=L[i+ +d];if(!o)return;const q=P.H.oc.slice(),a=q.indexOf(id),b=q.indexOf(o.id);[q[a],q[b]]=[q[b],q[a]];if([...P.C.values()].some(x=>(x.sin||[]).some(s=>q.indexOf(s)>q.indexOf(x.id))))return cdpMal('Una de las dos se arma con los que no entraron en la otra: tiene que ir después.');cdpPH('oc',q);}),
  copia:id=>{const r=cdpHace('Duplicar torneo',P=>{const o=cdpC(id);if(P.C.size>=CDP_LIM.torneos)return cdpMal('No entran más torneos.');const n=cdpTx([...o.name].slice(0,CDP_LIM.torneo-2).join('')+' 2',CDP_LIM.torneo);let x;
      if(o.type==='copa'){x={...clone(o),id:cdpIdC('copa'),name:n};delete x.tit;cdpMasUno('c',x);}
      else{const r=cdpLigaMas({p:o.p,name:n});if(r.mal)return r;x=cdpC(r.id);const m=Math.round(o.teams.reduce((s,i)=>s+cdpT(i).lv,0)/Math.max(1,o.teams.length));for(const i of x.teams.slice())cdpClubSaca(i,true);const q=cdpCantidad(x.id,o.teams.length,m);if(q.mal)return q;const e=o.etapas&&clone(o.etapas);if(e)for(const k of e){delete k.fijos;delete k.regiones;}for(const k of['tier','formato','modelo','campeon','puntos','desempate','descenso','promTemp'])cdpPC(x,k,clone0(o[k]));if(e)cdpPC(x,'etapas',e);}
      const oc=P.H.oc.filter(i=>i!==x.id);oc.splice(oc.indexOf(id)+1,0,x.id);cdpPH('oc',oc);return cdpOk({id:x.id});});if(!r.mal){ui.pk.tor=r.id;ui.pk.dice='Listo, es una copia: cambiale el nombre.';}return r;},
  saca:id=>{const K=ui.pk;if(K.seg!=='tor'){K.seg='tor';K.nseg=1;return;}K.seg='';const r=cdpCompSaca(id);if(!r.mal)K.tor=null;return r;},
  nuevo:(id,q)=>{const K=ui.pk,p=K.paisT,L=cdpLigas().filter(l=>p==='INT'?(l.tier||1)===1:l.p===p).sort((a,b)=>(a.tier||1)-(b.tier||1)),u=L[L.length-1],C=cdpCopas().filter(c=>c.p===p&&!c.efecto);let r;
    if(q==='liga')r=cdpLigaMas({p,name:L.length?'':'Primera división'});else if(q==='abajo')r=cdpLigaMas({arriba:u.id,name:['','Primera','Segunda','Tercera','Cuarta','Quinta','Sexta','Séptima','Octava','Novena'][Math.min(9,(u.tier||1)+1)]+' división'});
    else if(q==='repe'){const a=L.find(l=>l.baja);r=a?PKT.repe(a.id,'reducido'):cdpMal('Primero hace falta una liga con descenso.');}
    else r=cdpHace('Copa nueva',P=>{if(P.C.size>=CDP_LIM.torneos)return cdpMal('No entran más torneos.');const c={...clone(COPA0),id:cdpIdC('copa'),p,cuando:'durante',efecto:null},de=(l,n)=>({liga:l.id,desde:1,hasta:Math.max(1,Math.min(n,pkTTeams(l).length))});
      if(q==='super'){const o=C[0];if(p==='INT'){if(C.length<2)return cdpMal('Una supercopa internacional se juega entre los campeones de dos copas. Armá esas copas primero.');c.fuentes=C.slice(0,2).map(x=>({copa:x.id,desde:1,hasta:1}));}else{if(!L.length)return cdpMal('Primero hace falta una liga.');c.fuentes=o?[de(L[0],1),{copa:o.id,desde:1,hasta:1,sino:L[0].id}]:[de(L[0],2)];}c.name='Supercopa'+(p==='INT'?'':' '+pkTDe(pkTP(p)));}
      else if(p==='INT'){if(!L.length)return cdpMal('Primero hace falta una liga.');const ls=L.slice().sort((a,b)=>Math.max(...b.teams.map(t=>cdpT(t).lv))-Math.max(...a.teams.map(t=>cdpT(t).lv))),G=q==='grupos',m=G?32:16,t=ls.slice(0,m),b=Math.floor(m/t.length),x=m-b*t.length;c.fuentes=t.map((l,i)=>de(l,b+(i<x?1:0)));c.name='Copa internacional';if(G)Object.assign(c,{formato:'grupos',grupos:8,pasan:2,gruposIV:true,llavesIV:true});}
      else{if(!L.length)return cdpMal('Primero hace falta una liga.');c.fuentes=L.slice(0,3).map((l,i)=>de(l,[16,10,6][i]));c.name='Copa '+pkTDe(pkTP(p));}
      if(conGrupos(c)){const n=pkTN(c);if(n<8)c.formato='eliminacion';else{c.grupos=Math.max(2,Math.min(8,Math.round(n/4)));}}c.name=cdpTx(c.name,CDP_LIM.torneo);cdpMasUno('c',c);const t=pkTTope(c);return t?cdpMal(t):cdpOk({id:c.id});});
    if(!r.mal){K.tor=r.id;K.mas=0;}return r;}
};
const clone0=x=>x===undefined?undefined:clone(x),pkTGr=(e,i)=>(e.nombres||[])[i]||(e.puestos?`Grupo ${i+1}`:'Grupo '+String.fromCharCode(65+i));
// los puestos de una liga que van a una copa
function pkTZona(c,id,n){const s=new Set();for(const f of c.fuentes||[])if(f.liga===id)for(let i=f.desde;i<=Math.min(99,f.hasta);i++){const p=f.abajo?n+1-i:i;if(p>0&&p<=n)s.add(p);}return s;}
// lo que se elige en un buscador
const PKT_BUS={
  equipo:(id,t)=>{const r=pkTCam(id,c=>{if((c.fuentes||[]).some(f=>f.equipo===t))return cdpMal('Ese club ya tiene su lugar.');(c.fuentes=c.fuentes||[]).push({equipo:t});},'Sumar cupo');if(!r.mal)ui.pk.cu=cdpC(id).fuentes.length-1;return r;},
  equipoX:(id,t)=>pkTCam(id,c=>{c.fuentes[ui.pk.cu]={equipo:t};},'Cambiar cupo'),
  lista:(id,t)=>{const K=ui.pk,r=pkTCam(id,c=>{const f=K.cu!=null&&(c.fuentes||[])[K.cu];if(f&&f.lista){if(f.lista.includes(t))return cdpMal('Ese club ya está en la lista.');f.lista.push(t);}else(c.fuentes=c.fuentes||[]).push({lista:[t],cuantos:1});},'Sumar cupo');if(!r.mal&&!(K.cu!=null))K.cu=cdpC(id).fuentes.length-1;return r;},
  ini:(id,t)=>pkTCam(id,c=>{const L=c.inicio||[];if(L.includes(t))return cdpMal('Ese club ya está.');const i=L.indexOf(ui.pk.bq.x);if(i>=0)L[i]=t;else L.push(t);c.inicio=L;}),
  champ:(id,t)=>PKT.anio(id,ui.pk.bq.x,t),
  traer:(id,t)=>cdpHace('Mover club',()=>{const a=cdpLigaDe(t);if(a&&a.teams.length<=2)return cdpMal(`${a.name} se quedaría sin clubes.`);const r=cdpMueve(t,id);if(r&&r.mal)return r;const x=pkTTope(cdpC(id));if(x)return cdpMal(x);ui.pk.cl=t;}),
  cambio:(id,t)=>cdpHace('Cambiar un club por otro',P=>{const a=ui.pk.bq.x,l=cdpC(id),o=cdpLigaDe(t),i=l.teams.indexOf(a);if(i<0||o===l)return;const A=cdpT(a),B=cdpT(t);cdpPC(l,'teams',l.teams.map(x=>x===a?t:x));if(o){cdpPC(o,'teams',o.teams.map(x=>x===t?a:x));if(P.H.paises[o.p])cdpPE(A,'p',o.p);}cdpPE(B,'p',l.p);ui.pk.cl=t;})
};

/* ---- piezas de pantalla ---- */
const pkTI={izq:'<path d="M15 5l-7 7 7 7"/>',der:'<path d="M9 5l7 7-7 7"/>',sub:'<path d="M12 19V6M6 12l6-6 6 6"/>',baj:'<path d="M12 5v13M6 12l6 6 6-6"/>',mas:'<path d="M12 5v14M5 12h14"/>',no:'<path d="M6 6l12 12M18 6L6 18"/>',ok:'<path d="M5 12.500l4.500 4.500L19 7.500"/>'};
const pkTIc=(a,v,i,l,dis)=>`<button class="pkt-i" data-act="${a}" data-v="${esc(v)}" aria-label="${esc(l)}"${dis?' disabled':''}>${ICO(pkTI[i],20)}</button>`;
// número con menos y más: se puede tocar o escribir
const pkTNum=(l,v,a,b,fn,u='')=>`<div class="pkt-n"><span>${l}</span><div><button data-act="pkTDo" data-v="${esc(fn+'|'+Math.max(a,v-1))}" aria-label="${esc(l)}: menos"${v<=a?' disabled':''}>−</button><input type="number" inputmode="numeric" data-pkt="${esc(fn)}" value="${v}" min="${a}" max="${b}" aria-label="${esc(l)}"><button data-act="pkTDo" data-v="${esc(fn+'|'+Math.min(b,v+1))}" aria-label="${esc(l)}: más"${v>=b?' disabled':''}>+</button></div>${u?`<small>${u}</small>`:''}</div>`;
const pkTSeg=(l,ops,cur,fn)=>`<div class="pkt-g">${l?`<span>${l}</span>`:''}<div class="seg pk-sg" role="group"${l?` aria-label="${esc(l)}"`:''}>${ops.map(([v,t])=>`<button data-act="pkTDo" data-v="${esc(fn+'|'+v)}" aria-pressed="${String(v)===String(cur)}">${t}</button>`).join('')}</div></div>`;
const pkTSel=(l,ops,cur,fn)=>`<label class="pk-se"><span>${l}</span><select data-pkt="${esc(fn)}">${ops.map(([v,t])=>`<option value="${esc(v)}"${v===cur?' selected':''}>${esc(t)}</option>`).join('')}</select></label>`;
const pkTTxt=(l,v,m,fn,ph='')=>`<label class="pk-in"><span>${l}</span><input type="text" data-pkt="${esc(fn)}" value="${esc(v||'')}" maxlength="${m}" placeholder="${esc(ph)}" autocomplete="off"></label>`;
const pkTFi=(act,v,t,x,{on,ch,der,mal,izq='',cl=''}={})=>`<button class="pk-f${cl?' '+cl:''}" data-act="${act}" data-v="${esc(v)}"${on!=null?` aria-pressed="${!!on}"`:''}>${izq}<span class="no"><b>${esc(t)}</b>${x?`<small${mal?` class="${mal}"`:''}>${esc(x)}</small>`:''}</span>${der||''}${ch?`<i class="pk-la">${ICO(pkTI[ch===1?'der':ch],18)}</i>`:''}</button>`;
const pkTOj=(c,s)=>pkTMira(c).filter(x=>x.s===s).map(x=>`<div class="pkt-o${x.g==='mal'?' mal':''}" role="status"><p>${esc(x.t)}</p>${x.a?`<button class="btn chico" data-act="pkTDo" data-v="${esc(x.a[1])}">${esc(x.a[0])}</button>`:''}</div>`).join('');
const pkTErr=()=>ui.pk.err?`<p class="bv-error" role="alert">${esc(ui.pk.err)}</p>`:'';
const pkTSc=(k,h)=>`<div class="pkt-s" data-sc="${k}">${h}</div>`;
const pkTPan=(t,der,h)=>`<section class="mc-p pk-de"><div class="pkt-h"><h2>${t}</h2>${der||''}</div>${h}</section>`;
const pkTKit=t=>kitCam(cdpKit(t),{w:30,borde:1});
const pkTBt=(v,t,cl='')=>`<button class="btn chico${cl?' '+cl:''}" data-act="pkTDo" data-v="${esc(v)}">${t}</button>`;
// las ligas para un select: primero las del país, y si es internacional todas, con el país adelante
function pkTLigas(p,ya){const L=cdpLigas().sort((a,b)=>(b.p===p)-(a.p===p)||pkTP(a.p).localeCompare(pkTP(b.p))||(a.tier||1)-(b.tier||1)),z=cdpC(ya);return(p==='INT'?L:L.filter(l=>l.p===p||l===z)).map(l=>[l.id,pkTNom(l,p)]);}
// buscador de clubes. u: para qué (PKT_BUS); x: sobre qué
function pkTRes(){
  const K=ui.pk,B=K.bq,c=cdpC(K.tor),q=(K.q||'').trim(),no=new Set(B.u==='ini'?c.inicio||[]:B.u==='traer'||B.u==='cambio'?c.teams:B.u==='equipo'||B.u==='equipoX'?(c.fuentes||[]).map(f=>f.equipo):B.u==='lista'&&K.cu!=null&&c.fuentes[K.cu]?c.fuentes[K.cu].lista||[]:[]);
  const cer=c.type==='copa'&&c.p!=='INT'||B.u==='traer'||B.u==='cambio'?t=>t.p===c.p:()=>true,L=(q?cdpBusca(q,60).map(x=>cdpT(x.id||x)):B.u==='champ'&&c.type==='liga'?[...c.teams.map(cdpT)]:cdpClubes().filter(cer).sort((a,b)=>b.lv-a.lv)).filter(t=>t&&!no.has(t.id)&&!(t.filial&&B.u!=='traer'&&B.u!=='champ')).slice(0,40);
  return(B.u==='champ'&&q?pkTFi('pkTEl','~',`Usar “${q}”`,'Un club que no está en el paquete'):'')+(L.length?L.map(t=>{const l=cdpLigaDe(t.id);return pkTFi('pkTEl',t.id,t.n,l?pkTNom(l,c.p):'Sin liga',{izq:pkTKit(t)});}).join(''):`<p class="pk-no pkt-v">${q?'No hay ningún club con ese nombre.':'No quedan clubes para elegir.'}</p>`);}
const pkTBus=t=>`<label class="pk-in"><span>${t}</span><input type="search" data-pktb="1" value="${esc(ui.pk.q||'')}" placeholder="Buscar por nombre" autocomplete="off"></label><div class="pk-li" id="pktRes" data-sc="bus">${pkTRes()}</div>`;

/* ---- la solapa Torneos: la lista, y a la derecha el elegido en pocas palabras ---- */
const pkTComo=c=>{const m=MODELOS.find(x=>x[0]===pkTMod(c,pkTN(c)));return m?m[1]:c.etapas?`${pkTPl(c.etapas.length,'etapa')} a medida`:{grupos:'Grupos y llaves',todos:'Solo grupos'}[c.formato]||'Eliminación directa';};
const pkTPri=c=>{const x=pkTMira(c).find(x=>x.g==='mal');return x?x.t:'';};
function pkTRes1(c){ // [solapa, nombre, resumen]
  const n=pkTN(c),H=CDP.p.H,ch=(H.campeones||{})[c.id]||[],u=ch[ch.length-1],his=u?`${pkTPl(ch.length,'campeón','campeones')}. El último, ${(cdpT(u[1])||{n:u[1]}).n}`:'Todavía sin campeones de antes';
  if(c.type==='copa'){const F=c.fuentes||[];return[['base','Lo básico',(c.efecto?`Reparte ${pkTPl(c.efecto.plazas,'lugar','lugares')} en ${(cdpC(c.efecto.arriba)||{name:'una liga'}).name}`:c.cuando==='durante'?'Durante el año':'Al terminar las ligas')+(c.cada?`, cada ${c.cada.n} años`:'')],['entran','Quiénes entran',`${pkTPl(n,'club','clubes')}, ${pkTPl(F.length,'cupo')}`],['juega','Cómo se juega',pkTComo(c)],['hist','Historia',his]];}
  const b=c.baja,lo=b&&cdpC(b.a),cs=[...new Set(cdpCopas().filter(x=>!x.efecto&&x.fuentes.some(f=>f.liga===c.id)).map(x=>x.name))];
  return[['base','Lo básico',`División ${c.tier||1}, ${(c.puntos||[3])[0]} puntos por ganar`],['juega','Cómo se juega',pkTComo(c)],['baja','Ascensos y descensos',lo?`Bajan ${b.n} y suben ${b.up??b.n}`:'No baja nadie'],['copas','Clasificación a copas',cs.length?lista(cs.slice(0,2))+(cs.length>2?` y ${cs.length-2} más`:''):'A ninguna'],['clubes','Clubes',`${n}, en el orden del año pasado`],['hist','Historia',his]];}
const pkTImg=()=>typeof cdpMasTorneo==='function';
function vPkT(){
  pkTOrdena();const K=ui.pk,H=CDP.p.H,con=new Set([...CDP.p.C.values()].map(c=>c.p)),ps=['INT',...Object.keys(H.paises).sort((a,b)=>con.has(b)-con.has(a)||String(H.paises[a]).localeCompare(H.paises[b]))],p=ps.includes(K.paisT)?K.paisT:K.paisT=con.has(pkPais())?pkPais():ps[1];
  const T=pkTLista(p),c=T.find(x=>x.id===K.tor)||T[0];K.tor=c&&c.id;const L=T.filter(x=>x.type==='liga'),ra=(v,t,x)=>`<button class="pk-ra" data-act="pkTDo" data-v="nuevo|${v}"><b>${t}</b><span>${x}</span></button>`;
  const des=`<button class="btn chico" data-act="pkTDes"${CDP.p.un.length?'':' disabled'}>Deshacer</button>`,nue=K.mas||!c;
  const i=c?T.filter(x=>x.type===c.type&&(c.type==='copa'||x.tier===c.tier)):[],k=i.indexOf(c);
  return`<div class="pk-2 pk-cu"><section class="mc-p pk-cl"><div class="pk-fi"><label class="pk-se"><span>País</span><select data-pkt="@pais">${ps.map(q=>`<option value="${q}"${q===p?' selected':''}>${esc(pkTP(q))}${con.has(q)||q==='INT'?'':' (sin torneos)'}</option>`).join('')}</select></label><button class="btn chico" data-act="pkTMas"${c?'':' disabled'}>${nue&&c?'Cancelar':'Nuevo torneo'}</button></div><div class="pk-li" data-sc="tor-${esc(p)}">${T.map(x=>{const m=pkTPri(x);return pkTFi('pkTVer',x.id,x.name,m||(x.type==='liga'?`${pkTPl(x.teams.length,'club','clubes')}, ${pkTComo(x)}`:x.efecto?`Lugares en ${(cdpC(x.efecto.arriba)||{name:''}).name}`:`${pkTPl(pkTN(x),'club','clubes')}, ${pkTComo(x)}`),{on:x===c&&!K.mas,mal:m?'mal':''});}).join('')||`<p class="pk-no pkt-v">${p==='INT'?'Todavía no hay copas entre países.':'Este país todavía no tiene torneos.'}</p>`}</div></section>
${nue?pkTPan('Nuevo torneo',c?'':des,`${pkTErr()}${pkTSc('mas',`<div class="pk-rs">${p==='INT'?ra('grupos','Copa con grupos','Hasta 32 clubes de las mejores ligas')+ra('copa','Copa por eliminación','Hasta 16 clubes, mano a mano')+ra('super','Supercopa','Los campeones de dos copas'):ra('liga','Una liga','Con 10 clubes nuevos')+(L.length?ra('abajo','Una división más abajo','Con ascensos y descensos')+ra('copa','Una copa','Con clubes de todas las divisiones')+ra('super','Una supercopa','Un partido entre los dos campeones')+ra('repe','Un reducido','Varios de abajo pelean por subir'):'')}</div>`)}`)
  :pkTPan(c.type==='liga'?'La liga':'La copa',des,`${pkTTxt('Nombre',c.name,CDP_LIM.torneo,'nombre')}${pkTErr()}${K.dice?`<p class="pk-no" role="status">${esc(K.dice)}</p>`:''}<div class="pk-li" data-sc="res-${esc(c.id)}">${pkTRes1(c).concat(pkTImg()?[['img','Imagen e importancia',c.logo?'Con imagen propia':'La copa dibujada del juego']]:[]).map(([s,t,x])=>{const m=pkTMira(c).find(q=>q.s===s);return pkTFi('pkTSec',s,t,m?m.t:x,{ch:1,mal:m?m.g:''});}).join('')}<div class="pkt-4">${pkTBt('copia','Duplicar')}<button class="btn chico" data-act="pkTDo" data-v="mueve|-1"${k<1?' disabled':''}>Subir en la lista</button><button class="btn chico" data-act="pkTDo" data-v="mueve|1"${k>i.length-2?' disabled':''}>Bajar en la lista</button><button class="btn chico riesgo" data-act="pkTDo" data-v="saca">${K.seg==='tor'?'¿Seguro? Tocá de nuevo':'Sacar torneo'}</button></div></div>`)}</div>`;
}

/* ---- un torneo ---- */
const PKT_S={liga:[['base','Lo básico'],['juega','Cómo se juega'],['baja','Ascensos'],['copas','Copas'],['clubes','Clubes'],['hist','Historia']],copa:[['base','Lo básico'],['entran','Quiénes entran'],['juega','Cómo se juega'],['hist','Historia']]};
function pkTAbre(id,s){const K=ui.pk,c=cdpC(id);if(!c)return;for(const k in PKT_SC)if(!/^(tor|res)-/.test(k))delete PKT_SC[k];Object.assign(K,{v:'torneo',tab:'torneos',tor:id,paisT:c.p,ts:s||'base',mas:0,cu:null,et:null,po:null,cl:null,an:null,bq:null,q:'',pv:0,mp:null,ab:'',seg:'',entra:1});}
function vPkTorneo(){
  pkTOrdena();const K=ui.pk,c=cdpC(K.tor);if(!c){K.v='crear';K.tab='torneos';return vPkCrear();}const T=PKT_S[c.type].concat(pkTImg()?[['img','Imagen']]:[]);if(!T.some(x=>x[0]===K.ts))K.ts='base';const mal=new Map(pkTMira(c).map(x=>[x.s,x.g]).reverse());
  const h=`<div class="pkc pkl pkt"><header class="pk-cab">${CASA_BTN('mcAtras','','Volver a los torneos').replace('data-act="mcAtras"','data-act="pkTVol"')}<h1>${esc(c.name)}</h1><div class="acciones"><button class="btn" data-act="pkTDes"${CDP.p.un.length?'':' disabled'}>Deshacer</button><button class="btn prim" data-act="pkTVol">Listo</button></div></header>
<nav class="tabs">${T.map(([k,t])=>`<button data-act="pkTSec" data-v="${k}" aria-current="${K.ts===k}">${t}${mal.has(k)?`<i class="pkt-p ${mal.get(k)}" title="Hay algo para mirar"></i>`:''}</button>`).join('')}</nav>
<div class="pk-2${K.entra?' pkt-ap':''}">${({base:pkTBase,entran:pkTEntran,juega:pkTJuega,baja:pkTBaja,copas:pkTCopas,clubes:pkTClubes,hist:pkTHist,img:pkTImagen}[K.ts])(c)}</div></div>`;K.entra=0;return h;
}
/* Imagen e importancia */
function pkTImagen(c){
  const M=cdpMasTorneo(c.id)||{},mt=typeof MS_METAL==='object'&&MS_METAL[M.metal],cp=typeof LL_COPA==='string'?(mt?MS_ORO.reduce((s,x,i)=>s.split(x).join(mt[i]),LL_COPA):LL_COPA):'',im=M.imp||(M.auto||{}).imp||3;
  return pkTPan('Cómo se ve','',pkTErr()+pkTSc('im',`<div class="pkt-lg"><div class="lg">${M.logo?`<img src="${esc(M.logo)}" alt="Logo de ${esc(c.name)}">`:cp}</div><div><button class="btn chico" data-act="pkTFoto">${M.logo?'Cambiar imagen':'Usar una imagen'}</button>${M.logo?pkTBt('img|logo|','Sin imagen'):''}</div></div>${M.logo?'':pkTSeg('La copa',CDP_METAL.map(([v,t])=>[v,t]),M.metal||'oro','img|metal')}<div class="pkt-co"><label class="pk-co"><input type="color" data-pkt="img|col" value="${esc(M.col||'#F2C230')}"><span>Color del torneo</span></label>${M.col?pkTBt('img|col|','El de siempre'):''}</div>`))
  +pkTPan('Importancia',M.imp?pkTBt('img|imp|','Que lo decida el juego'):'',pkTSc('pe',`<div class="pkt-lk">${CDP_IMP.slice().reverse().map(([v,t])=>pkTFi('pkTDo','img|imp|'+v,t,'',{on:+v===+im,cl:'pkt-t',der:+v===+im?`<i class="pk-la">${ICO(pkTI.ok,18)}</i>`:''})).join('')}</div><p class="pk-no">Cambia los premios, la gente en la cancha y cuánto vale ganarlo.</p>`));
}
const pkTSN=[['1','Sí'],['0','No']];
/* Lo básico */
function pkTBase(c){
  const H=CDP.p.H,PA=Object.entries(H.paises).sort((a,b)=>String(a[1]).localeCompare(b[1])),pu=c.puntos||[3,1,0];
  const nom=pkTTxt('Nombre',c.name,CDP_LIM.torneo,'nombre'),pts=`<div class="pkt-n3">${['Ganar','Empatar','Perder'].map((t,i)=>pkTNum(t,pu[i],i?0:1,10,'puntos|'+i)).join('')}</div>${pkTSel('Si terminan iguales en puntos',[['dg','Diferencia de gol'],['victorias','El que ganó más partidos'],['entre','Los partidos entre ellos']],c.desempate||'dg','pon|desempate')}`;
  if(c.type==='liga')return pkTPan('La liga','',pkTErr()+pkTSc('a',`${nom}${pkTSel('País',PA,c.p,'pais')}${pkTNum('División',c.tier||1,1,9,'pon|tier','1 es la más alta')}${pkTNum('Clubes',c.teams.length,2,CDP_LIM.liga,'clubesN','Suma nuevos o saca los últimos')}`))+pkTPan('Los puntos','',pkTSc('b',pts));
  const L=cdpLigas().filter(l=>c.p==='INT'||l.p===c.p||c.efecto&&[c.efecto.arriba,c.efecto.abajo].includes(l.id)).map(l=>[l.id,pkTNom(l,c.p)]),C=cdpCopas().filter(x=>x.id!==c.id&&!x.efecto&&!(c.sin||[]).includes(x.id)&&(x.p===c.p||x.p==='INT'||c.p==='INT')).map(x=>[x.id,x.name]),e=c.efecto,cd=c.cada,tr=c.tramo,ti=!tr?'no|0':['0,50','50,100'].includes(tr.join())?tr.join('|'):'x|x';
  return pkTPan('La copa','',pkTErr()+pkTSc('a',`${nom}${pkTSel('De dónde es',[['INT','Internacional, de varios países'],...PA],c.p,'pais')}${pkTSeg('Qué se gana',[['titulo','Un título'],['lugar','Lugares en una liga']],e?'lugar':'titulo','gana')}${e?`${pkTSel('Se ganan lugares en',L,e.arriba,'efecto|arriba')}${pkTSel('Los demás juegan en',L,e.abajo,'efecto|abajo')}${pkTNum('Lugares',e.plazas,1,20,'efecto|plazas')}`:''}`))
  +pkTPan('Cuándo se juega','',pkTSc('b',`${pkTOj(c,'base')}${e?'<p class="pk-no">Al terminar las ligas, cuando ya se sabe quién bajó y quién subió.</p>':`${pkTSeg('',[['durante','Durante el año'],['despues','Al terminar las ligas']],c.cuando==='durante'?'durante':'despues','pon|cuando')}<p class="pk-no">${c.cuando==='durante'?'Entran según la tabla del año anterior.':'Entran según la tabla de ese mismo año.'}</p>${c.cuando==='durante'&&pkTImg()?pkTSel('En qué parte del año',[['no|0','Repartida en todo el año'],['0|50','En la primera mitad'],['50|100','En la segunda mitad'],...(ti==='x|x'?[['x|x',`Del ${tr[0]} % al ${tr[1]} % de las fechas`]]:[])],ti,'tramoS'):''}${pkTSeg('',[['no|0','Todos los años'],['n|'+(cd?cd.n:2),'Cada varios años']],cd?'n|'+cd.n:'no|0','cada')}${cd?pkTNum('Cada cuántos años',cd.n,2,10,'cada|n')+pkTNum('La primera es en',cd.desde,1950,2150,'cada|desde'):''}`}
<h3>No la juegan los que están en</h3>${(c.sin||[]).map(x=>`<div class="pkt-x"><span>${esc((cdpC(x)||{name:'?'}).name)}</span>${pkTIc('pkTDo','sin|'+x,'no','Sacar')}</div>`).join('')}${C.length?pkTSel('Sumar una copa',[['','Elegí una copa'],...C],'','sin'):'<p class="pk-no">No hay otras copas para elegir.</p>'}${c.etapas?`<h3>Los puntos</h3>${pts}`:''}`));
}
PKT.tramoS=(id,v)=>v[0]==='x'?undefined:PKT.tramo(id,...v.split('|'));
/* Quiénes entran a una copa */
function pkTEntran(c){
  const K=ui.pk,F=c.fuentes||[],f=K.cu!=null?F[K.cu]:null,hoy=pkTHoy(c),n=pkTN(c);if(K.cu!=null&&!f)K.cu=null;const B=K.bq,es=pkTMira(c).filter(x=>x.s==='entran');
  const izq=`<section class="mc-p pk-cl"><div class="pkt-h"><h2>${pkTPl(n,'club','clubes')}</h2><button class="btn chico" data-act="pkTPone" data-v="mas|${K.mas?0:1}">${K.mas?'Cancelar':'Sumar un cupo'}</button></div><div class="pk-li" data-sc="cupos">${F.map((x,i)=>{const[t,s]=pkTCupo(x,c.p),k=pkTCan(x);return pkTFi('pkTPone','cu|'+i,t,s,{on:i===K.cu&&!K.mas,izq:x.equipo&&cdpT(x.equipo)?pkTKit(cdpT(x.equipo)):'',der:`<em class="pkt-c num">${k}</em>`});}).join('')||'<p class="pk-no pkt-v">Todavía no entra nadie. Sumá el primer cupo.</p>'}${pkTFi('pkTPone','cu|-',c.inicio?'El primer año, elegidos a mano':'Quiénes la juegan el primer año',es.length?es[0].t:hoy.length?hoy.slice(0,3).map(t=>cdpT(t).n).join(', ')+(hoy.length>3?'…':''):'Nadie todavía',{on:!K.mas&&K.cu==null,mal:es.length?es[0].g:'',cl:'pkt-u'})}</div></section>`;
  if(B&&['equipo','equipoX','lista','ini'].includes(B.u))return izq+pkTPan({ini:B.x?`En lugar de ${esc((cdpT(B.x)||{n:''}).n)}`:'Sumar un club',lista:'Sumar a la lista'}[B.u]||'Elegí el club',`<button class="btn chico" data-act="pkTPone" data-v="bq|0">Volver</button>`,pkTErr()+pkTBus('Club'));
  if(K.mas){const ra=(v,t,x)=>`<button class="pk-ra" data-act="${v[0]==='@'?'pkTBu':'pkTDo'}" data-v="${v[0]==='@'?v.slice(1):'cupoMas|'+v}"><b>${t}</b><span>${x}</span></button>`;
    return izq+pkTPan('¿De dónde salen?','',pkTErr()+pkTSc('mas',`<div class="pk-rs">${ra('liga','De una liga','Por el puesto en la tabla')}${ra('copa','De otra copa','El campeón o el finalista')}${ra('@equipo','Un club fijo','Entra siempre')}${ra('ultimas','Los últimos campeones','De esta copa o de otra')}${ra('paises','Los mejores de varios países','Con un tope por país')}${ra('@lista','Algunos de una lista','Elegís los clubes y cuántos van')}</div>`));}
  if(f){
    const i=K.cu,de='cupo|'+i+'|',l=f.liga&&cdpC(f.liga),t=l?pkTTeams(l).length:0;let h='';
    if(f.liga){const q=f.hasta-f.desde+1,T=l?pkTTeams(l):[],nm=(f.abajo?T.slice().reverse():T).slice(f.desde-1,f.hasta).map(x=>cdpT(x).n);
      h=`${pkTSel('Liga',pkTLigas(c.p,f.liga),f.liga,de+'liga')}${pkTSeg('',[['0','Los de arriba'],['1','Los últimos']],f.abajo?'1':'0',de+'abajo')}${f.abajo&&f.desde===1?pkTNum('Cuántos',q,1,Math.max(1,t),de+'can'):`<div class="pkt-n2">${pkTNum('Del puesto',f.desde,1,Math.max(1,t),de+'desde')}${pkTNum('Al puesto',f.hasta,1,Math.max(1,t),de+'hasta')}</div>`}<p class="pk-no">${nm.length?`Hoy serían ${esc(lista(nm.slice(0,6)))}${nm.length>6?` y ${nm.length-6} más`:''}.`:'Esos puestos no existen en esta liga.'}</p>`;}
    else if(f.ultimas)h=`${pkTSel('Copa',cdpCopas().filter(x=>!x.efecto).map(x=>[x.id,x.id===c.id?`${x.name} (esta misma)`:x.name]),f.copa,de+'copa')}${pkTNum('Campeones de cuántos años',f.ultimas,1,20,de+'ultimas')}<p class="pk-no">Si uno ganó dos veces, entra una sola. Los de antes de empezar se cargan en Historia.</p>`;
    else if(f.copa){const q=f.desde+'-'+f.hasta,m=['1-1','2-2','1-2'].includes(q);h=`${pkTSel('Copa',cdpCopas().filter(x=>!x.efecto||x.id===f.copa).map(x=>[x.id,x.id===c.id?`${x.name} (esta misma)`:x.name]),f.copa,de+'copa')}${pkTSeg('',[['1-1','El campeón'],['2-2','El finalista'],['1-2','Los dos'],[m?'1-4':q,'Más']],q,de+'quien')}${m?'':`<div class="pkt-n2">${pkTNum('Del puesto',f.desde,1,99,de+'desde')}${pkTNum('Al puesto',f.hasta,1,99,de+'hasta')}</div>`}${pkTSel('Si ya entró por otro lado, va',[['','El que sigue en esa copa'],...pkTLigas(c.p,f.sino).map(([k,n])=>[k,'El que sigue en '+n])],f.sino||'',de+'sino')}<p class="pk-no">${c.cuando==='durante'?'Es el campeón del año anterior.':'Es el campeón de ese mismo año.'}</p>`;}
    else if(f.equipo){const e=cdpT(f.equipo);h=e?`<div class="pkt-cl">${kitCam(cdpKit(e),{w:64,borde:1})}<div><b>${esc(e.n)}</b><small>${esc((cdpLigaDe(e.id)||{name:'Sin liga'}).name)}</small></div></div><p class="pk-no">Juega esta copa todos los años, termine como termine.</p><button class="btn" data-act="pkTBu" data-v="equipoX">Elegir otro club</button>`:'';}
    else if(f.lista)h=`${pkTNum('Cuántos entran',Math.min(f.cuantos,f.lista.length),1,f.lista.length,de+'cuantos','Los que lleguen mejor')}<div class="pkt-lk">${f.lista.map(x=>cdpT(x)).filter(Boolean).map(x=>`<div class="pkt-x">${pkTKit(x)}<span>${esc(x.n)}</span>${pkTIc('pkTDo',de+'listaNo|'+x.id,'no','Sacar a '+x.n)}</div>`).join('')}</div><button class="btn chico" data-act="pkTBu" data-v="lista">Sumar otro club</button>`;
    else if(f.paises){const H=CDP.p.H,con=new Set(cdpClubes().map(x=>x.p)),Z=H.continentes||[];h=`${pkTNum('Cuántos entran',f.cuantos,1,128,de+'cuantos','Cuenta a los de esos países que ya entraron')}${pkTNum('Hasta cuántos por país',f.tope||0,0,64,de+'tope',f.tope?'':'0 es sin tope')}${Z.length?`<div class="pkt-ch">${Z.map(([z,p],k)=>`<button class="chip" data-act="pkTDo" data-v="${de}conti|${k}" aria-pressed="${p.length>0&&p.every(x=>f.paises.includes(x))}">${esc(z)}</button>`).join('')}</div>`:''}<div class="pkt-lk">${Object.entries(H.paises).filter(([k])=>con.has(k)||f.paises.includes(k)).sort((a,b)=>String(a[1]).localeCompare(b[1])).map(([k,x])=>pkTFi('pkTDo',de+'pais|'+k,x,'',{on:f.paises.includes(k),cl:'pkt-t',der:f.paises.includes(k)?`<i class="pk-la">${ICO(pkTI.ok,18)}</i>`:''})).join('')}</div>`;}
    return izq+pkTPan('Este cupo',F.length<2?'':`<div class="pkt-hb">${pkTIc('pkTDo',de+'sube|-1','sub','Subir en la lista',!i)}${pkTIc('pkTDo',de+'sube|1','baj','Bajar en la lista',i>F.length-2)}</div>`,pkTErr()+pkTSc('cupo-'+i,h+`<button class="btn chico riesgo pkt-f" data-act="pkTDo" data-v="cupoSaca|${i}">Sacar este cupo</button>`));
  }
  const man=c.inicio;
  return izq+pkTPan(man?'Elegidos a mano':'El primer año',c.cuando!=='durante'||hoy.length<2?'':man?pkTBt('iniNo','Que sea automático'):pkTBt('iniSi','Elegirlos a mano'),`${pkTErr()}${pkTSc('hoy',`${pkTOj(c,'entran')}${c.cuando!=='durante'&&hoy.length?'<p class="pk-no">Si las ligas terminaran como el año pasado, serían estos.</p>':''}<div class="pkt-lk">${hoy.map((t,i)=>{const x=cdpT(t);return man?`<div class="pkt-x">${pkTKit(x)}<span>${esc(x.n)}</span><button class="btn chico liso" data-act="pkTBu" data-v="ini|${esc(t)}">Cambiar</button>${pkTIc('pkTDo','iniSaca|'+t,'no','Sacar a '+x.n)}</div>`:`<div class="pkt-x">${pkTKit(x)}<span>${esc(x.n)}</span><small>${esc(c.p==='INT'?pkTP(x.p):(cdpLigaDe(t)||{name:'Sin liga'}).name)}</small></div>`;}).join('')}</div>${man?'<button class="btn chico" data-act="pkTBu" data-v="ini">Sumar un club</button>':''}`)}`);
}
/* Cómo se juega: el formato a la izquierda y lo que sale de eso a la derecha. Con etapas, la lista y la elegida */
const pkTFe=n=>pkTPl(n,'fecha');
function pkTCamino(c,n){ // los pasos, uno por renglón: [título, detalle]
  if(n<2)return[];if(pkTEtOk(c,n)){const X=pkTX(c,n);return c.etapas.map((e,i)=>[e.n,detalleEtapa(e,X),i]);}
  if(c.type==='liga')return[['Todos contra todos',`${c.formato==='iv'?'Ida y vuelta':'Solo ida'}, ${pkTFe(pkTFechas(c))}`]];
  const P=plan({...c,etapas:null},n),o=[];if(P.G){const t=tamGrupos(n,P.G),mi=Math.min(...t),mx=Math.max(...t),g=P.slots.filter(s=>s.k==='g').length;o.push([P.G===1?'Un solo grupo':`${P.G} grupos`,`${mi===mx?`De ${mi} clubes`:`De ${mi} y de ${mx} clubes`}, ${c.gruposIV?'ida y vuelta':'solo ida'}, ${pkTFe(g)}`]);if(c.formato==='todos')o.push(['El campeón',P.G===1?'El que termina primero':'El mejor de los primeros de grupo']);}
  let q=P.Q;for(let r=0;r<P.R;r++){const z=1<<(P.R-r),li=r?0:z-q,f=r===P.R-1;o.push([pkTRonda(z),`${f?(c.finalUnica?'Un partido en cancha neutral':c.llavesIV?'Ida y vuelta':'Un partido'):`${pkTPl((z/2)-li,'cruce')}, ${c.llavesIV?'ida y vuelta':'un partido'}`}${li?`. ${li===1?'Uno pasa':li+' pasan'} sin jugar`:''}`]);}return o;}
function pkTQueda(c,n){
  const L=pkTCamino(c,n),et=c.etapas&&pkTEtOk(c,n);return`${pkTOj(c,'juega')}${L.length?`<div class="pkt-lk">${L.map(([t,x,i])=>et?pkTFi('pkTPone','et|'+c.etapas[i].id,t,x,{ch:1,cl:'pkt-pa'}):`<div class="pkt-pa"><b>${esc(t)}</b><small>${esc(x)}</small></div>`).join('')}</div><p class="pk-no">${pkTPl(n,'club','clubes')} y ${pkTFe(pkTFechas(c,n))} en total.</p>`:`<p class="pk-no">Cuando tenga clubes vas a ver acá cómo se juega.</p>`}`;}
function pkTJuega(c){
  const K=ui.pk,n=pkTN(c),E=c.etapas||[],i=E.findIndex(e=>e.id===K.et);if(K.et&&i<0&&(K.et!=='+'||!E.length))K.et=null;
  if(c.etapas&&K.et){ // la lista de etapas
    const X=pkTX(c,n),ok=pkTEtOk(c,n),izq=`<section class="mc-p pk-cl"><div class="pkt-h"><h2>Las etapas</h2><button class="btn chico" data-act="pkTPone" data-v="et|">Otro formato</button></div><div class="pk-li" data-sc="etapas">${E.map((e,k)=>pkTFi('pkTPone','et|'+e.id,`${k+1}. ${e.n}`,ok?detalleEtapa(e,X):'',{on:e.id===K.et})).join('')}${pkTFi('pkTPone','et|+','Sumar una etapa','',{on:K.et==='+',izq:`<i class="pk-la">${ICO(pkTI.mas,20)}</i>`})}<div class="pkt-m">${pkTSel('El campeón es',[['anual','El primero de la tabla del año'],['titulos','Uno por cada etapa que da título'],...E.map(e=>[e.id,(e.tipo==='llave'?'El que gana ':'El primero de ')+e.n])],c.campeon||'anual','eCamp')}</div></div></section>`;
    if(i<0){const ra=(v,t,x)=>`<button class="pk-ra" data-act="pkTDo" data-v="eMas|${v}"><b>${t}</b><span>${x}</span></button>`;return izq+pkTPan('Sumar una etapa','',pkTErr()+pkTSc('mas',`${pkTOj(c,'juega')}<div class="pk-rs">${ra('todos','Todos contra todos','Una tabla, o varios grupos')}${ra('llave','Eliminatoria','Cruces, playoffs o una final')}${ra('puestos','Tabla partida','Los de arriba por un lado y los de abajo por otro')}</div>`));}
    return izq+pkTEtapa(c,E[i],i,n,X);
  }
  const mod=pkTMod(c,n),bt=`<button class="btn chico" data-act="${c.etapas?'pkTPone':'pkTDo'}" data-v="${c.etapas?'et|'+E[0].id:'eMedida'}">${c.etapas?'Cambiar las etapas':'Armarlo por etapas'}</button>`,der=pkTPan('Cómo queda',n>1?bt:'',pkTErr()+pkTSc('queda',pkTQueda(c,n)));
  const fm=(k,a,b)=>pkTFi('pkTDo','modelo|'+k,a,b,{on:k===mod,cl:'pkt-mo'}),M=MODELOS.filter(m=>n>=m[4]||m[0]===mod),med=mod==='medida'?pkTFi('pkTPone','et|'+E[0].id,'A medida','Lo armaste vos, etapa por etapa',{on:1,cl:'pkt-mo'}):'';
  if(c.type==='liga')return`<section class="mc-p pk-cl"><div class="pkt-h"><h2>El formato</h2></div><div class="pk-li" data-sc="modelos">${med}${M.map(([k,a,b])=>fm(k,a,b)).join('')}</div></section>`+der;
  const gr=conGrupos(c)&&!c.etapas,ko=!c.etapas&&c.formato!=='todos',mx=Math.max(1,Math.min(32,Math.floor(n/2)));
  return pkTPan('El formato','',pkTSc('for',`${pkTSeg('',[['eliminacion','Eliminación'],['grupos','Grupos y llaves'],['todos','Solo grupos']],c.etapas?'':c.formato||'eliminacion','pon|formato')}${gr?`<div class="pkt-n2">${pkTNum('Grupos',c.grupos||1,1,mx,'pon|grupos')}${c.formato==='grupos'?pkTNum('Pasan de cada uno',c.pasan||1,1,16,'pon|pasan'):''}</div>${pkTSeg('Partidos de grupo',[['0','Solo ida'],['1','Ida y vuelta']],c.gruposIV?1:0,'pon|gruposIV')}`:''}${ko?`${pkTSeg('Llaves',[['0','Un partido'],['1','Ida y vuelta']],c.llavesIV?1:0,'pon|llavesIV')}${pkTSeg('Final',[['1','Única, neutral'],['0','Como las llaves']],c.finalUnica===false?0:1,'pon|finalUnica')}${pkTSeg('Cruces',[['posicion','El mejor con el peor'],['sorteo','Por sorteo']],c.cruces==='sorteo'?'sorteo':'posicion','pon|cruces')}`:''}${c.etapas?'':pkTSeg('Cabezas de serie',[['puesto','Por su puesto'],['lista','Por el orden de los cupos']],c.orden==='lista'?'lista':'puesto','pon|orden')}<h3>Formatos ya armados</h3><div class="pkt-lk">${med}${M.filter(m=>!['iv','i','elim'].includes(m[0])).map(([k,a,b])=>fm(k,a,b)).join('')}</div>`))+der;
}
// de dónde salen los que juegan una etapa
const pkTDonde=(c,i)=>[...c.etapas.slice(0,i).map(e=>[e.id,e.n+(e.zonas>1?' (cada grupo)':'')]),...(i&&c.etapas.slice(0,i).some(e=>e.tipo==='todos'&&e.suma!==false)?[['anual','La tabla del año']]:[]),['entrada',c.type==='liga'?'La tabla del año pasado':'Los que entran a la copa']];
function pkTEtapa(c,e,i,n,X){
  const K=ui.pk,E=c.etapas,de=`e|${i}|`,ti=e.puestos?'puestos':e.tipo,z=e.zonas||1,se=[['1','Un partido'],['2','Ida y vuelta'],['3','Al mejor de 3'],['5','Al mejor de 5'],['7','Al mejor de 7']];let h='',m='';
  if(e.puestos)h=`<h3>Cómo se parte</h3>${e.puestos.map(([a,b],k)=>`<div class="pkt-x"><span>Del ${pkTO(a)} al ${pkTO(b)}</span>${k<e.puestos.length-1?`<div class="pkt-hb">${pkTIc('pkTDo',de+`corte|${k}:${b-1}`,'sub','Cortar un puesto antes',b-a<2)}${pkTIc('pkTDo',de+`corte|${k}:${b+1}`,'baj','Cortar un puesto después',e.puestos[k+1][1]-b<3)}</div>`:''}${e.puestos.length>1?pkTIc('pkTDo',de+'parteNo|'+k,'no','Sacar este grupo'):''}</div>`).join('')}${pkTBt(de+'parteMas','Partir en uno más')}${pkTSel('Los puntos que traían',[['todo','Valen enteros'],['mitad','Vale la mitad'],['nada','Empiezan de cero']],e.arrastra||'todo',de+'arrastra')}`;
  if(e.tipo==='todos')h+=`${e.puestos?'':pkTNum('Grupos',z,1,Math.max(1,Math.min(32,Math.floor(cantEtapa(e,X)/2))),de+'zonas')}${pkTSeg('Se enfrentan',[['1','1 vez'],['2','2'],['3','3'],['4','4']],e.partidos?'':e.vueltas||1,de+'vueltas')}`;
  if(e.tipo==='llave')h+=`${pkTSel('Cada cruce',se,String(e.mejor||(e.iv?2:1)),de+'serie')}${pkTSel('La final',se,String(e.mejorF||(e.finalIV?2:1)),de+'serieF')}${pkTSel('Se cruzan',[['posicion','El mejor con el peor'],['sorteo','Por sorteo'],['zona','Los del mismo grupo, hasta la final']],e.cruces||'posicion',de+'cruces')}`;
  if(!e.puestos){const D=pkTDonde(c,i);h+=`<h3>Quiénes la juegan</h3>${(e.entran||[]).map((x,j)=>{const q=`entra|${i}|${j}|`,o=E.find(y=>y.id===x.e),t=!o?n:o.tipo==='llave'?cantEtapa(o,X):Math.max(1,...gruposDe(o,X)),ll=o&&o.tipo==='llave'&&!o.rondas&&(x.hasta||1)<3;
    return`<div class="pkt-en"><div class="pkt-r">${pkTSel('Vienen de',D,x.e,q+'e')}${pkTIc('pkTDo',q+'saca','no','Sacar')}</div>${ll?pkTSeg('',[['1','El que gana'],['2','El que pierde la final']],x.desde===x.hasta?x.desde||1:'',q+'solo'):''}<div class="pkt-n2">${pkTNum('Del puesto',x.desde||1,1,t,q+'desde')}${pkTNum('Al puesto',x.hasta||x.desde||1,1,t,q+'hasta')}</div>${o&&o.zonas>1?pkTNum('Solo los mejores',x.mejores||0,0,Math.min(64,o.zonas*t),q+'mejores',x.mejores?`Los ${x.mejores} mejores de esos puestos`:'0 es que pasan todos'):''}</div>`;}).join('')||`<p class="pk-no">${e.total?`Los ${e.total} primeros de la tabla del año.`:'Todos.'}</p>`}${pkTBt(`entra|${i}|0|mas`,(e.entran||[]).length?'Sumar otros':'Que entren solo algunos')}`;}
  // lo que se usa menos
  if(e.tipo==='todos'&&!e.puestos)m+=`${pkTNum('Partidos de cada uno',e.partidos||0,0,40,de+'partidos',e.partidos?'No juegan todos contra todos':'0 es contra todos')}${z>1?`${pkTSeg('Los grupos se arman',[['sorteo','Por sorteo'],['orden','Por puesto']],e.reparto||'sorteo',de+'reparto')}${pkTNum('Fechas con otro grupo',e.extra||0,0,20,de+'extra')}${gruposDe(e,X).some(q=>q%2)?pkTSeg('El que queda libre',[['0','Descansa'],['1','Juega igual']],e.cruza?1:0,de+'cruza'):''}`:''}${pkTSeg('Suma para la tabla del año',pkTSN,e.suma===false?0:1,de+'suma')}`;
  if(e.puestos||z>1)m+=Array.from({length:Math.min(12,e.puestos?e.puestos.length:z)},(_,k)=>`<label class="pk-in"><span>Nombre del grupo ${k+1}</span><input type="text" maxlength="24" value="${esc(pkTGr(e,k))}" data-pkt="${de}nombre|${k}:" autocomplete="off"></label>`).join('');
  if(e.tipo==='llave'){const R=rondasLl(cantEtapa(e,X)),D=E.slice(0,i);m+=`${pkTSeg('Tercer puesto',[['1','Se juega'],['0','No se juega']],e.tercero?1:0,de+'tercero')}${pkTSeg('Vale el gol de visitante',pkTSN,e.golVis?1:0,de+'golVis')}${R>1?pkTNum('Rondas que se juegan',e.rondas||0,0,R,de+'rondas',e.rondas?'Quedan varios ganadores':'0 es hasta que gane uno'):''}${i?pkTNum('Completar hasta',e.total||0,0,Math.min(256,n),de+'total',e.total?'Con los de la tabla del año':'0 es no completar'):''}${D.length?`<h3>Gana sin jugar el que ganó todas estas</h3>${D.map(q=>pkTFi('pkTDo',de+'directo|'+q.id,q.n,'',{on:(e.directo||[]).includes(q.id),cl:'pkt-t',der:(e.directo||[]).includes(q.id)?`<i class="pk-la">${ICO(pkTI.ok,18)}</i>`:''})).join('')}`:''}`;}
  m+=pkTTxt('Título que da ganarla',e.titulo,CDP_LIM.torneo,'eTit|'+i,'Ninguno');
  return pkTPan('Etapa '+(i+1),`<div class="pkt-hb">${pkTIc('pkTDo',`eSube|${i}|-1`,'sub','Que se juegue antes',!i)}${pkTIc('pkTDo',`eSube|${i}|1`,'baj','Que se juegue después',i>E.length-2)}${pkTIc('pkTDo','eSaca|'+i,'no','Sacar esta etapa',E.length<2)}</div>`,pkTErr()+pkTSc('et-'+e.id,`${pkTOj(c,'juega')}${pkTTxt('Nombre',e.n,CDP_LIM.torneo,'eNom|'+i)}${pkTSel('Qué es',[['todos','Todos contra todos'],['llave','Eliminatoria'],...(i?[['puestos','Tabla partida']]:[])],ti,'eTipo|'+i)}${h}<button class="pkt-d" data-act="pkTPone" data-v="ab|${K.ab?'':'mas'}" aria-expanded="${!!K.ab}"><b>Más opciones</b>${ICO(K.ab?'<path d="M6 15l6-6 6 6"/>':'<path d="M6 9l6 6 6-6"/>',18)}</button>${K.ab?`<div class="pkt-ms">${m}</div>`:''}`));
}
PKT.entra=(f=>(id,i,j,k,v)=>k==='solo'?pkTEt(id,i,e=>{const x=(e.entran||[])[j];if(x)x.desde=x.hasta=+v;}):f(id,i,j,k,v))(PKT.entra);
/* Ascensos y descensos */
function pkTBaja(c){
  const K=ui.pk,b=c.baja,lo=b&&cdpC(b.a),L=cdpLigas().filter(l=>l!==c&&(l.p===c.p||l===lo)).sort((a,b)=>(a.tier||1)-(b.tier||1)),d=c.descenso||'anual',R=pkTReps(c),q=pkTProy(c),ar=cdpLigas().filter(l=>l.baja&&l.baja.a===c.id),k=c.promTemp||3,H=CDP.p.H,pv=(H.previas||{})[c.id];
  const izq=pkTPan('Los que bajan','',(K.pv?'':pkTErr())+pkTSc('a',`${pkTSel('Los últimos bajan a',[['','No baja nadie'],...L.map(l=>[l.id,pkTNom(l,c.p)])],b?b.a:'','bajaA')}${b?`<div class="pkt-n2">${pkTNum('Bajan',b.n,0,Math.max(0,Math.min(20,c.teams.length-2)),'baja|n')}${pkTNum('Suben',b.up??b.n,0,20,'baja|up')}</div>${pkTSel('Quién baja',[['anual','Los últimos de la tabla'],['promedio','Los de peor promedio'],['mixto','Uno por promedio y el resto por la tabla']],d,'pon|descenso')}${d!=='anual'?`${pkTNum('Años del promedio',k,1,10,'pon|promTemp')}${k>1?`<button class="btn chico" data-act="pkTPone" data-v="pv|${K.pv?0:1}">${K.pv?'Volver al repechaje':'Puntos de años anteriores'}</button>`:''}`:''}`:`<p class="pk-no">${L.length?'':'Para que haya descensos hace falta otra liga del país. Creala en Nuevo torneo, Una división más abajo.'}</p>`}${ar.length?`<p class="pk-no">Los de arriba suben a ${esc(lista(ar.map(l=>l.name)))}. Cuántos, se cambia desde allá.</p>`:''}`));
  if(K.pv&&b&&d!=='anual'&&k>1){const Y=Array.from({length:k-1},(_,i)=>H.anio-1-i),y=Y.includes(K.py)?K.py:Y[0];return izq+pkTPan('Puntos de antes',pv?pkTBt('previaNo','Borrar todo'):'',pkTErr()+pkTSc('pv',`${Y.length>1?`<div class="pkt-ch">${Y.map(x=>`<button class="chip" data-act="pkTPone" data-v="py|${x}" aria-pressed="${x===y}">${x}</button>`).join('')}</div>`:`<p class="pk-no">Año ${y}</p>`}<div class="pkt-pv"><span></span><small>Puntos</small><small>Partidos</small>${c.teams.map(t=>{const x=pv&&pv[y]&&pv[y][t];return`<span>${esc(cdpT(t).n)}</span>${[0,1].map(j=>`<input type="number" inputmode="numeric" min="0" value="${x?x[j]:''}" placeholder="–" data-pkt="previa|${y}|${esc(t)}|${j}" aria-label="${esc(cdpT(t).n)}: ${j?'partidos':'puntos'}">`).join('')}`;}).join('')}</div>`));}
  return izq+pkTPan('El repechaje','',pkTSc('b',`${pkTOj(c,'baja')}${q&&!pkTMira(c).some(x=>x.s==='baja')?`<p class="pk-no">El año que viene ${esc(c.name)} sigue con ${q.n} clubes y ${esc(q.lo.name)} con ${q.abajo}.</p>`:''}${R.length?`<div class="pkt-lk">${R.map(x=>pkTFi('pkTDo','irCopa|'+x.id,x.name,`${pkTPl(pkTN(x),'club','clubes')} por ${pkTPl(x.efecto.plazas,'lugar','lugares')}`,{ch:1})).join('')}</div>`:''}${b?`<h3>Sumar un repechaje</h3><div class="pk-rs">${[['cruce','Uno de arriba contra uno de abajo','El que gana juega en la de arriba'],['doble','Dos cruces','Dos de arriba contra dos de abajo'],['reducido','Un reducido','Cuatro de abajo pelean por un lugar']].map(([v,t,x])=>`<button class="pk-ra" data-act="pkTDo" data-v="repe|${v}"><b>${t}</b><span>${x}</span></button>`).join('')}</div>`:'<p class="pk-no">Acá se arman los cruces entre los de arriba y los de abajo por un lugar.</p>'}`));
}
/* Las copas, vistas desde la tabla: cada puesto con el color de la copa a la que va */
const PKT_CO=['var(--cu-a)','var(--cu-n)','var(--cu-v)','var(--cu-o)','var(--cu-r)','var(--cu-g)'];
function pkTCopas(c){
  const K=ui.pk,T=pkTTeams(c),n=T.length,Z=cdpCopas().filter(x=>!x.efecto||[x.efecto.arriba,x.efecto.abajo].includes(c.id)).filter(x=>x.p===c.p||x.p==='INT'||x.fuentes.some(f=>f.liga===c.id)).map(x=>[x,pkTZona(x,c.id,n)]),van=Z.filter(x=>x[1].size).sort((a,b)=>Math.min(...a[1])-Math.min(...b[1])||a[1].size-b[1].size),col=new Map(van.map(([x],i)=>[x.id,PKT_CO[i%6]])),b=c.baja&&cdpC(c.baja.a),D=b&&(c.descenso||'anual')==='anual'?c.baja.n:0;
  const po=K.po&&K.po<=n?K.po:null,ha=po?Math.max(po,Math.min(n,K.ph||po)):null;
  const izq=`<section class="mc-p pk-cl"><div class="pkt-h"><h2>La tabla</h2><small>Tocá un puesto</small></div><div class="pk-li" data-sc="tabla">${T.map((t,i)=>{const p=i+1,q=van.filter(x=>x[1].has(p)),de=p>n-D,s=q.map(x=>x[0].name).concat(de?['Baja a '+b.name]:[]);return`<button class="pk-f pkt-ta" data-act="pkTPone" data-v="po|${p}" aria-pressed="${po!=null&&p>=po&&p<=ha}"><i class="num" style="--z:${de?'var(--desc)':q.length?col.get(q[0][0].id):'transparent'}">${p}</i><span class="no"><b>${esc(cdpT(t).n)}</b><small>${s.length?esc(s.join(', ')):'A ninguna copa'}</small></span>${q.slice(1).map(x=>`<u style="background:${col.get(x[0].id)}"></u>`).join('')}</button>`;}).join('')}</div></section>`;
  if(!po)return izq+pkTPan('Las copas','',pkTErr()+pkTSc('co',Z.length?`<div class="pkt-lk">${Z.sort((a,b)=>!!b[1].size-!!a[1].size).slice(0,40).map(([x,s])=>{const P=[...s].sort((a,b)=>a-b),R=[];for(const p of P){const u=R[R.length-1];if(u&&u[1]===p-1)u[1]=p;else R.push([p,p]);}return pkTFi('pkTDo','irCopa|'+x.id,x.name,R.length?lista(R.map(([a,b])=>pkTRan(a,b))).replace(/ y (Los|El|Del)/g,(m,a)=>' y '+a.toLowerCase()):'No va nadie de esta liga',{ch:1,izq:`<i class="pkt-z" style="background:${col.get(x.id)||'transparent'}"></i>`});}).join('')}</div>`:'<p class="pk-no">Todavía no hay copas. Creá una en Nuevo torneo y volvé para elegir quién va.</p>'));
  return izq+pkTPan(po===ha?`El ${pkTO(po)}`:`Del ${pkTO(po)} al ${pkTO(ha)}`,'<button class="btn chico" data-act="pkTPone" data-v="po|">Volver</button>',pkTErr()+pkTSc('po',`${pkTNum('Hasta el puesto',ha,po,n,'@ph')}<h3>${po===ha?'Va a':'Van a'}</h3>${Z.length?`<div class="pkt-lk">${Z.map(([x,s])=>{let to=true;for(let i=po;i<=ha;i++)if(!s.has(i))to=false;return pkTFi('pkTDo',`zona|${x.id}|${po}|${ha}|${to?0:1}`,x.name,x.efecto?'Repechaje':x.p==='INT'?'Internacional':`${pkTPl(s.size,'club','clubes')} de esta liga`,{on:to,cl:'pkt-t',izq:`<i class="pkt-z" style="background:${col.get(x.id)||'transparent'}"></i>`,der:to?`<i class="pk-la">${ICO(pkTI.ok,18)}</i>`:''});}).join('')}</div>`:'<p class="pk-no">Todavía no hay copas para elegir.</p>'}`));
}
/* Los clubes de la liga */
function pkTClubes(c){
  const K=ui.pk,cl=c.teams.includes(K.cl)?K.cl:null,B=K.bq,i=c.teams.indexOf(cl),t=cl&&cdpT(cl);
  const izq=`<section class="mc-p pk-cl"><div class="pkt-h"><h2>${pkTPl(c.teams.length,'club','clubes')}</h2><button class="btn chico" data-act="pkTPone" data-v="cl|">Sumar un club</button></div><div class="pk-li" data-sc="clubes">${c.teams.map((x,k)=>{const q=cdpT(x);return q?pkTFi('pkTPone','cl|'+x,q.n,'',{on:x===cl,izq:`<i class="pkt-k num">${k+1}</i>${pkTKit(q)}`,der:`<span class="nv ${nvC(Math.round(q.lv))}">${Math.round(q.lv)}</span>`}):'';}).join('')}</div></section>`;
  if(B&&(B.u==='traer'||B.u==='cambio'))return izq+pkTPan(B.u==='traer'?'Traer un club':'Cambiarlo por',`<button class="btn chico" data-act="pkTPone" data-v="${B.u==='cambio'?'cl|'+esc(cl):'bq|0'}">Volver</button>`,pkTErr()+pkTBus(B.u==='traer'?'Deja su liga y pasa a esta':'Se cambian de lugar'));
  if(!t)return izq+pkTPan('Sumar un club','',pkTErr()+pkTSc('mc',`${K.dice?`<p class="pk-no" role="status">${esc(K.dice)}</p>`:''}${pkTOj(c,'clubes')}<div class="pk-rs"><button class="pk-ra" data-act="pkTDo" data-v="clubNuevo"><b>Uno nuevo</b><span>Con nombre y colores inventados</span></button><button class="pk-ra" data-act="pkTBu" data-v="traer"><b>Traer uno que ya está</b><span>De otra liga o sin liga</span></button><button class="pk-ra" data-act="pkTDo" data-v="porNivel"><b>Ordenarlos por nivel</b><span>El mejor queda primero</span></button></div><p class="pk-no">El orden es la tabla del año pasado. De ahí salen los que entran a las copas el primer año.</p>`));
  const ps=K.mp&&cdpLigas().some(l=>l.p===K.mp)?K.mp:c.p,PA=[...new Set(cdpLigas().map(l=>l.p))].sort((a,b)=>pkTP(a).localeCompare(pkTP(b))).map(p=>[p,pkTP(p)]);
  return izq+pkTPan('El club',`<div class="pkt-hb">${pkTIc('pkTDo',`clubOrden|${cl}|${i}`,'sub','Subir un puesto',!i)}${pkTIc('pkTDo',`clubOrden|${cl}|${i+2}`,'baj','Bajar un puesto',i>c.teams.length-2)}</div>`,pkTErr()+pkTSc('cl',`<div class="pkt-cl">${kitCam(cdpKit(t),{w:52,borde:1})}<div><b>${esc(t.n)}</b><small>Nivel ${Math.round(t.lv)}</small></div></div>${pkTNum('Puesto del año pasado',i+1,1,c.teams.length,`clubOrden|${cl}`)}<h3>Mandarlo a otra liga</h3><div class="pkt-n2">${pkTSel('País',PA,ps,'@mp')}${pkTSel('Liga',[['','Elegí una'],...cdpLigas().filter(l=>l.p===ps&&l!==c).sort((a,b)=>(a.tier||1)-(b.tier||1)).map(l=>[l.id,l.name]),['-','Dejarlo sin liga']],'',`clubVa|${cl}`)}</div><button class="btn chico" data-act="pkTBu" data-v="cambio|${esc(cl)}">Cambiarlo por uno de otra liga</button>`));
}
/* Los campeones de antes */
function pkTHist(c){
  const K=ui.pk,H=CDP.p.H,L=((H.campeones||{})[c.id]||[]).slice().sort((a,b)=>b[0]-a[0]),us=new Set(L.map(x=>x[0]));let nu=H.anio-1;while(us.has(nu))nu--;const g={};L.forEach(x=>{const n=(cdpT(x[1])||{n:x[1]}).n;g[n]=(g[n]||0)+1;});const T=Object.entries(g).sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0])),B=K.bq&&K.bq.u==='champ'?K.bq:null,y=K.an,x=L.find(q=>q[0]===y);
  const izq=`<section class="mc-p pk-cl"><div class="pkt-h"><h2>Campeones</h2><button class="btn chico" data-act="pkTBu" data-v="champ|${nu}">Sumar ${nu}</button></div><div class="pk-li" data-sc="hist">${L.map(([a,t])=>{const q=cdpT(t);return pkTFi('pkTPone','an|'+a,q?q.n:t,'',{on:B?+B.x===a:a===y,izq:`<i class="pkt-y num">${a}</i>${q?pkTKit(q):'<i class="pkt-sin"></i>'}`});}).join('')||'<p class="pk-no pkt-v">Todavía no hay ninguno. Los que cargues suman en el palmarés del juego.</p>'}</div></section>`;
  if(B)return izq+pkTPan(`Campeón ${esc(B.x)}`,`<button class="btn chico" data-act="pkTPone" data-v="${us.has(+B.x)?'an|'+esc(B.x):'bq|0'}">Volver</button>`,pkTErr()+pkTBus('Club, o el nombre de uno que ya no existe'));
  if(x)return izq+pkTPan('Este título','',pkTErr()+pkTSc('an',`${pkTNum('Año',y,1850,H.anio-1,'anioCambia|'+y)}<div class="pkt-cl">${cdpT(x[1])?kitCam(cdpKit(cdpT(x[1])),{w:52,borde:1}):''}<div><b>${esc((cdpT(x[1])||{n:x[1]}).n)}</b><small>${cdpT(x[1])?'Está en el paquete':'No está en el paquete'}</small></div></div><button class="btn" data-act="pkTBu" data-v="champ|${y}">Cambiar el campeón</button><button class="btn chico riesgo pkt-f" data-act="pkTDo" data-v="anio|${y}|">Sacar este año</button>`));
  return izq+pkTPan('Los más ganadores','',pkTErr()+pkTSc('ga',T.length?`<div class="pkt-lk">${T.slice(0,30).map(([n,k])=>`<div class="pkt-x"><span>${esc(n)}</span><em class="pkt-c num">${k}</em></div>`).join('')}</div>`:`<p class="pk-no">El último campeón cuenta: si una copa lleva al campeón de esta, el primer año entra el de ${H.anio-1}.</p>`));
}

/* ---- toques ---- */
function pkTAct(a,v){
  const K=ui.pk;if(!K)return;if(!CDP.p){pkEntra();return;}pkTGua();K.err='';const seg=K.seg;K.seg='';if(a!=='pkTDo')K.dice='';v=v==null?'':String(v);
  const da=r=>{PKT_M.k='';if(r&&r.mal)K.err=r.mal;pkTOrdena();if(K.v==='torneo'&&!cdpC(K.tor)){K.v='crear';K.tab='torneos';}};
  if(a==='pkTVer'){K.tor=v;K.mas=0;}else if(a==='pkTMas')K.mas=!K.mas;else if(a==='pkTVol'){K.v='crear';K.tab='torneos';K.bq=null;K.mas=0;}
  else if(a==='pkTSec')pkTAbre(K.tor,v);
  else if(a==='pkTDes')return cdpDeshacer().then(r=>{da(r);K.rev=null;render();pkTTras();});
  else if(a==='pkTFoto')pkArch('image/png,image/jpeg,image/webp',f=>{K.dice='';cdpLogo(K.tor,f).then(r=>{da(r);render();pkTTras();});});
  else if(a==='pkTPone'){const i=v.indexOf('|'),k=v.slice(0,i),x=v.slice(i+1);K.bq=null;K.q='';if(k==='cu'){K.cu=x==='-'?null:+x;K.mas=0;}else if(k==='po'){const p=+x||null;if(p&&K.po&&p>K.po&&(K.ph||K.po)===K.po)K.ph=p;else{K.po=p;K.ph=p;}}else if(k==='an'||k==='py'||k==='pv'||k==='mas'){K[k]=+x||0;if(k==='mas')K.cu=null;}else if(k==='et'){K.et=x||null;K.ab='';}else if(k==='cl')K.cl=x||null;else if(k==='ab')K.ab=x;}
  else if(a==='pkTBu'){const[u,x]=v.split('|');K.q='';K.bq={u,x};K.mas=0;if(u==='equipo')K.cu=null;}
  else if(a==='pkTEl'){const u=K.bq&&K.bq.u,f=PKT_BUS[u];if(!f)return;const t=v==='~'?cdpTx(K.q,CDP_LIM.club):v;if(!t)return;const r=f(K.tor,t);da(r);if(!(r&&r.mal)){K.q='';if(u!=='lista')K.bq=null;}}
  else if(a==='pkTDo'){const p=v.split('|'),f=PKT[p[0]];if(p[0]==='@ph'){K.ph=+p[1];return;}if(!f)return;if(p[0]==='saca')K.seg=seg;K.dice='';da(f(K.tor,...p.slice(1)));K.rev=null;}
}
// las listas quedan donde estaban, y lo elegido siempre a la vista
const PKT_SC={};
function pkTGua(){document.querySelectorAll('[data-sc]').forEach(e=>{PKT_SC[e.dataset.sc]=e.scrollTop;});}
function pkTTras(){const K=ui.pk;if(!K)return;document.querySelectorAll('[data-sc]').forEach(e=>{const k=e.dataset.sc,y=PKT_SC[k],s=/^(tor-|cupos|etapas|clubes|hist|modelos)/.test(k)&&e.querySelector('.pk-f[aria-pressed=true]');if(y)e.scrollTop=y;if(s){const r=s.getBoundingClientRect(),q=e.getBoundingClientRect();if(r.top<q.top)e.scrollTop-=q.top-r.top;else if(r.bottom>q.bottom)e.scrollTop+=r.bottom-q.bottom;}});const t=document.querySelector('.pkt .tabs [aria-current=true]');if(t){const n=t.parentElement,r=t.getBoundingClientRect(),q=n.getBoundingClientRect();if(r.right>q.right)n.scrollLeft+=r.right-q.right+30;else if(r.left<q.left)n.scrollLeft-=q.left-r.left+30;}}
// al escribir en un campo y tocar un botón, primero llega el cambio y después el toque: se espera al dedo para volver a dibujar
let PKT_DED=0;for(const[e,x]of[['pointerdown',1],['pointerup',0],['pointercancel',0]])document.addEventListener(e,()=>{PKT_DED=x;},true);
document.addEventListener('change',e=>{
  const k=e.target.dataset&&e.target.dataset.pkt,K=ui.pk;if(!k||!K||!CDP.p)return;const v=e.target.value;K.err='';K.seg='';K.rev=null;pkTGua();
  if(k==='@pais'){K.paisT=v;K.tor=null;K.mas=0;K.dice='';}else if(k==='@mp')K.mp=v;else if(k==='@ph')K.ph=+v;
  else{const p=k.split('|'),f=PKT[p[0]];if(!f||e.target.type==='number'&&v==='')return;if(p[p.length-1].endsWith(':'))p[p.length-1]+=v;else p.push(v);const r=f(K.tor,...p.slice(1));PKT_M.k='';if(r&&r.mal)K.err=r.mal;pkTOrdena();}
  const pinta=()=>{if(PKT_DED)return void setTimeout(pinta,40);if(ui.pk!==K)return;const f=document.activeElement,q=f&&f.dataset&&f.dataset.pkt;pkTGua();render();pkTTras();if(q){const n=[...document.querySelectorAll('[data-pkt]')].find(x=>x.dataset.pkt===q);if(n&&n.tagName==='INPUT')n.focus({preventScroll:true});}};
  if(e.target.tagName==='SELECT'){render();pkTTras();}else setTimeout(pinta,30);
});
document.addEventListener('input',e=>{if(!e.target.dataset||!e.target.dataset.pktb||!ui.pk||!ui.pk.bq)return;ui.pk.q=e.target.value;const r=document.getElementById('pktRes');if(r){r.innerHTML=pkTRes();r.scrollTop=0;}});
