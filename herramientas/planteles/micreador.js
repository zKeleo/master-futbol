/* ---------- el creador de paquetes ----------
   Arma paquetes propios adentro del juego. Un proyecto vive aparte de las partidas, en su propia base del teléfono (IndexedDB 'master-futbol-creador'):
   cada club y cada torneo es una ficha suelta, así un cambio guarda solo lo que tocó y se escribe en el momento. CDP.p es el proyecto abierto:
   H los datos generales, E los clubes, C los torneos, un los pasos para deshacer. Un club o un torneo se escribe igual que en el paquete.
   Regla: nada se modifica directo, todo pasa por cdpHace, que anota cómo estaba (para deshacer) y guarda. Las listas se reemplazan, no se tocan por dentro.
   Las funciones que cambian algo devuelven {ok:true,…} o {mal:'por qué no'}, ya en castellano para mostrar. Acá no hay pantallas. */
const CDP_LIM={proyectos:20,equipos:3000,torneos:600,liga:64,plantel:40,paises:250,club:32,torneo:40,jugador:32,ciudad:30,estadio:40,pais:24,clasico:40,nombre:40,autor:30,desc:200,pasos:40,foto:15e6,escudo:4e4,csv:4e6,largo:19};
/* qué pide una compra. '' es libre. Para cobrar una parte, poner la clave de la tienda (por ejemplo 'edi', el Editor): lo decide el dueño */
const CDP_PAGO={nivelClub:'',nivelJugador:'',edadJugador:''},cdpPuede=q=>!CDP_PAGO[q]||tiTiene(CDP_PAGO[q]);
const CDP_REGLAS={v:1,t:['Todo lo que subo es mío o tengo permiso para usarlo: nombres, escudos y fotos.','No hay nada ofensivo, violento ni que discrimine.','No hay nada sexual.','No puse datos de personas que no son públicas: ni nombres completos, ni teléfonos, ni direcciones, ni fotos.','Soy el responsable de lo que comparto. Si alguien reclama con razón, lo saco.']};
const CDP={p:null,q:null,arch:null,falla:'',pend:new Set(),creando:null,alFallar:null,alGuardar:null};
const CDP_KC='id type name p tier formato baja teams etapas campeon modelo puntos desempate descenso promTemp tit grupos pasan gruposIV llavesIV finalUnica cruces orden cuando fuentes efecto sin inicio cada'.split(' ');
const cdpOk=x=>({ok:true,...x}),cdpMal=t=>({mal:t}),cdpAl=a=>a[Math.floor(Math.random()*a.length)],cdpEnt=(v,a,b,d)=>{v=Math.round(+v);return Number.isFinite(v)?Math.max(a,Math.min(b,v)):d;};
// un texto escrito por alguien: sin código, sin letras invisibles ni las que dan vuelta el renglón, y con un largo máximo
const CDP_NADA=/[\u00ad\u034f\u061c\u17b4\u17b5\u180b-\u180f\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff\ufff0-\ufffc\p{Cs}\u{e0000}-\u{e0fff}]/gu,CDP_HUECO=/[\u0080-\u009f\u115f\u1160\u2800\u3164\uffa0\s]+/g;
// (casi todos los textos son letras comunes: esos pasan derecho)
const CDP_COMUN=/^[ !#-;=?-_a-~\u00a1-\u00ac\u00ae-\u024f]*$/,cdpTx=(s,n=60)=>(s=String(s??'')).length<=n&&CDP_COMUN.test(s)?s.replace(/ {2,}/g,' ').trim():[...segTx(s.slice(0,4000).normalize('NFC')).replace(CDP_NADA,'').replace(CDP_HUECO,' ').replace(/(\p{M}{2})\p{M}+/gu,'$1').trim()].slice(0,n).join('').trim();
const cdpN=s=>String(s??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
const cdpAire=()=>new Promise(ok=>{const m=new MessageChannel();m.port1.onmessage=()=>{m.port1.close();ok();};m.port2.postMessage(0);});
// deja dibujar la pantalla antes de un trabajo que no se puede partir (con el juego en segundo plano no hay dibujo: por eso el tope)
const cdpPinta=()=>new Promise(ok=>{const t=setTimeout(ok,120);requestAnimationFrame(()=>requestAnimationFrame(()=>{clearTimeout(t);ok();}));});
// recorre una lista larga de a pedacitos, para que la pantalla no se trabe. av(0 a 1) avisa por dónde va
async function cdpDeA(L,fn,av){let t=performance.now(),i=0;for(const x of L){fn(x,i++);if(performance.now()-t>10){if(av)av(i/L.length);await cdpAire();t=performance.now();}}if(av)av(1);}

/* ---- guardar ---- */
let cdpDBp=null;
function cdpDB(){return cdpDBp||(cdpDBp=new Promise((ok,mal)=>{if(!window.indexedDB)return mal(new Error('sin lugar'));const r=indexedDB.open('master-futbol-creador',1);r.onupgradeneeded=()=>{r.result.createObjectStore('p');r.result.createObjectStore('d');};
  r.onsuccess=()=>{const d=r.result;d.onversionchange=()=>{d.close();cdpDBp=null;};d.onclose=()=>{cdpDBp=null;};ok(d);};r.onerror=()=>mal(r.error);r.onblocked=()=>mal(new Error('ocupada'));}).catch(e=>{cdpDBp=null;throw e;}));}
async function cdpTrans(modo,fn){for(let i=0;;i++){try{const db=await cdpDB();return await new Promise((ok,mal)=>{const tx=db.transaction(['p','d'],modo),q=fn(tx.objectStore('p'),tx.objectStore('d'));if(modo==='readwrite'&&tx.commit)tx.commit();tx.oncomplete=()=>ok(q&&q.result);tx.onerror=tx.onabort=()=>mal(tx.error);});}catch(e){if(i||!e||e.name!=='InvalidStateError')throw e;cdpDBp=null;}}}
const cdpRango=k=>IDBKeyRange.bound(k,k+'\uffff');
function cdpAnota(pr){CDP.pend.add(pr);pr.then(()=>{CDP.falla='';if(CDP.alGuardar)CDP.alGuardar();},e=>{CDP.falla=e&&e.name==='QuotaExceededError'?'No queda lugar en el teléfono: el último cambio no se guardó. Borrá algo o compartí el paquete ahora.':'No se pudo guardar el último cambio. Cerrá otras ventanas del juego y probá de nuevo.';if(CDP.alFallar)CDP.alFallar(CDP.falla);}).then(()=>CDP.pend.delete(pr));return pr;}
// espera a que todo esté escrito (antes de cerrar o en las pruebas)
const cdpEspera=async()=>{while(CDP.pend.size){await Promise.allSettled([...CDP.pend]);await null;}};
// la tarjeta del proyecto en la lista: se rehace en cada guardado
function cdpFicha(P){const l=cdpLigas(P)[0],L=(l?l.teams.map(i=>P.E.get(i)):[...P.E.values()].slice(0,20)).filter(Boolean).sort((a,b)=>b.lv-a.lv).slice(0,3);
  return{id:P.id,listo:1,nombre:P.H.nombre,autor:P.H.autor,desde:P.H.desde,creado:P.H.creado,t:Date.now(),clubes:P.E.size,torneos:P.C.size,paises:Object.keys(P.H.paises).length,peso:cdpPesoArch(P),escudos:L.map(t=>{if(t.escudo)return t.escudo;const k=cdpKit(t);return[k.a,k.b,{r:'f',x:'b',z:'b',m:'m',a:'h',h:'h'}[k.e]||'l'];}),top:L.map(t=>({c1:t.c1||null,c2:t.c2||null,k:t.k||'l',escudo:t.escudo||null}))};}
async function cdpGuarda(P,q,paso,saca){
  const D=P.debe;P.debe=null;if(D)q={e:{...D.e,...q.e},c:{...D.c,...q.c},h:{...D.h,...q.h}};try{await cdpGuarda1(P,q,paso,saca);}catch(e){const d=P.debe||{};P.debe={e:{...d.e,...q.e},c:{...d.c,...q.c},h:{...d.h,...q.h}};throw e;}
}
async function cdpGuarda1(P,q,paso,saca){
  const pre=P.id+'|',eq=Object.keys(q.e),pon=(d,ids)=>{for(const i of ids){const t=P.E.get(i);if(t)d.put(t,pre+'e|'+i);else d.delete(pre+'e|'+i);}};
  await cdpTrans('readwrite',(p,d)=>{if(paso)d.put(paso.q,pre+paso.k);for(const k of saca||[])d.delete(pre+k);pon(d,eq.slice(0,300));for(const i in q.c){const c=P.C.get(i);if(c)d.put(c,pre+'c|'+i);else d.delete(pre+'c|'+i);}if(Object.keys(q.h).length)d.put(P.H,pre+'h');p.put(cdpFicha(P),P.id);});
  for(let i=300;i<eq.length;i+=300){await cdpAire();await cdpTrans('readwrite',(p,d)=>pon(d,eq.slice(i,i+300)));}
}
/* lo que se está escribiendo y todavía no se aceptó (una lista pegada a medias): se guarda letra por letra y vuelve al abrir */
function cdpBorrador(k,v){const P=CDP.p;if(!P)return'';const o=P.bo||(P.bo={});if(v===undefined)return o[k]||'';if(v)o[k]=String(v).slice(0,2e5);else delete o[k];cdpAnota(cdpTrans('readwrite',(p,d)=>d.put({...o},P.id+'|b'))).catch(()=>{});return v;}

/* ---- cambiar y deshacer ----  un paso q guarda cómo estaba cada cosa: null si no existía, {'*':todo} si se borró, o {campo: valor de antes} */
function cdpHace(n,fn){
  const P=CDP.p;if(!P)return cdpMal('No hay ningún paquete abierto.');if(CDP.q)return fn(P)||cdpOk();
  const q=CDP.q={n,e:{},c:{},h:{}};let r;try{r=fn(P);}catch(e){CDP.q=null;cdpVuelca(P,q);throw e;}CDP.q=null;
  if(r&&r.mal){cdpVuelca(P,q);return r;}
  if(!Object.keys(q.e).length&&!Object.keys(q.c).length&&!Object.keys(q.h).length)return r||cdpOk({nada:true});
  const paso={k:'u|'+String(++P.us).padStart(7,'0'),n,q};P.un.push(paso);P.re=[];CDP.arch=null;const saca=[];while(P.un.length>CDP_LIM.pasos)saca.push(P.un.shift().k);
  cdpAnota(cdpGuarda(P,q,{k:paso.k,q},saca)).catch(()=>{});return r||cdpOk();
}
const cdpIgual=(a,b)=>a===b||(typeof a==='object'&&typeof b==='object'&&JSON.stringify(a)===JSON.stringify(b));
function cdpPon(caja,o,k,v){if(v===null||v===undefined||v==='')v=undefined;if(cdpIgual(o[k],v))return;const Q=CDP.q[caja],x=caja==='h'?Q:o.id in Q?Q[o.id]:(Q[o.id]={});if(x&&!('*'in x)&&!(k in x))x[k]=o[k];if(v===undefined)delete o[k];else o[k]=v;}
const cdpPE=(t,k,v)=>cdpPon('e',t,k,v),cdpPC=(c,k,v)=>cdpPon('c',c,k,v),cdpPH=(k,v)=>cdpPon('h',CDP.p.H,k,v);
function cdpMasUno(caja,o){const P=CDP.p,Q=CDP.q[caja];if(!(o.id in Q))Q[o.id]=null;(caja==='e'?P.E:P.C).set(o.id,o);cdpPH(caja==='e'?'oe':'oc',[...P.H[caja==='e'?'oe':'oc'],o.id]);}
function cdpMenosUno(caja,o){const P=CDP.p,Q=CDP.q[caja],a=Q[o.id];if(a===null)delete Q[o.id];else Q[o.id]={'*':cdpAntes(o,a)};(caja==='e'?P.E:P.C).delete(o.id);const k=caja==='e'?'oe':'oc';cdpPH(k,P.H[k].filter(i=>i!==o.id));}
function cdpAntes(o,a){const r={...o};for(const k in a||{})if(a[k]===undefined)delete r[k];else r[k]=a[k];return r;}
// deja todo como dice el paso y devuelve el paso contrario
function cdpVuelca(P,q){
  const r={n:q.n,e:{},c:{},h:{}},cam=(o,a)=>{const v={};for(const k in a){v[k]=o[k];if(a[k]===undefined)delete o[k];else o[k]=a[k];}return v;};
  for(const[z,M]of[['e',P.E],['c',P.C]])for(const i in q[z]){const a=q[z][i],o=M.get(i);if(a===null){r[z][i]={'*':o};M.delete(i);}else if('*'in a){M.set(i,a['*']);r[z][i]=null;}else if(o)r[z][i]=cam(o,a);}
  r.h=cam(P.H,q.h);return r;
}
async function cdpDeshacer(){
  const P=CDP.p;if(!P||!P.un.length)return cdpMal('No hay nada para deshacer.');const u=P.un.pop(),q=u.q||await cdpTrans('readonly',(p,d)=>d.get(P.id+'|'+u.k)).catch(()=>null);if(!q){if(!P.un.includes(u))P.un.push(u);return cdpMal('No se pudo deshacer.');}
  const r=cdpVuelca(P,q);P.re.push(r);CDP.arch=null;cdpAnota(cdpGuarda(P,r,null,[u.k])).catch(()=>{});return cdpOk({n:u.n});
}
function cdpRehacer(){const P=CDP.p;if(!P||!P.re.length)return cdpMal('No hay nada para rehacer.');const r=P.re.pop(),q=cdpVuelca(P,r),k='u|'+String(++P.us).padStart(7,'0');P.un.push({k,n:r.n,q});CDP.arch=null;cdpAnota(cdpGuarda(P,q,{k,q})).catch(()=>{});return cdpOk({n:r.n});}

/* ---- los proyectos ---- */
async function cdpLista(){let L=[];try{L=await cdpTrans('readonly',p=>p.getAll())||[];}catch(e){}for(const x of L)if(!x.listo&&x.id!==CDP.creando)cdpBorra(x.id);return L.filter(x=>x.listo).sort((a,b)=>b.t-a.t);}
const CDP_FUERA=new Set(); // los que se están borrando: no se pueden abrir a medio borrar
async function cdpBorra(id){CDP_FUERA.add(id);await cdpEspera();if(CDP.p&&CDP.p.id===id)CDP.p=null;try{await cdpTrans('readwrite',(p,d)=>{p.delete(id);d.delete(cdpRango(id+'|'));});if(CDP.p&&CDP.p.id===id)CDP.p=null;return cdpOk();}catch(e){CDP_FUERA.delete(id);return cdpMal('No se pudo borrar.');}}
async function cdpCierra(){await cdpEspera();CDP.p=null;CDP.arch=null;}
async function cdpAbre(id,av){
  await cdpEspera();const NO='Ese paquete ya no está en el teléfono.';if(CDP_FUERA.has(id))return cdpMal(NO);const P={id,H:null,E:new Map(),C:new Map(),un:[],re:[],us:0},pre=id+'|';
  try{
    const[h,C,us,bo]=await Promise.all([cdpTrans('readonly',(p,d)=>d.get(pre+'h')),cdpTrans('readonly',(p,d)=>d.getAll(cdpRango(pre+'c|'))),cdpTrans('readonly',(p,d)=>d.getAllKeys(cdpRango(pre+'u|'))),cdpTrans('readonly',(p,d)=>d.get(pre+'b'))]);if(!h)return cdpMal('Ese paquete ya no está en el teléfono.');P.H=h;P.bo=bo||{};
    const cs=new Map(C.map(c=>[c.id,c]));for(const i of h.oc)if(cs.has(i))P.C.set(i,cs.get(i));
    // los clubes, de a tandas: con 40.000 jugadores, leerlos de una traba la pantalla
    const es=new Map();let k=pre+'e|';for(;;){const L=await cdpTrans('readonly',(p,d)=>d.getAll(IDBKeyRange.bound(k,pre+'e|\uffff',es.size>0),120));for(const t of L)es.set(t.id,t);if(av)av(Math.min(1,es.size/h.oe.length));if(L.length<120)break;k=pre+'e|'+L[L.length-1].id;await cdpAire();}
    for(const i of h.oe)if(es.has(i))P.E.set(i,es.get(i));
    for(const x of us){const u=x.slice(pre.length);P.un.push({k:u,n:''});P.us=Math.max(P.us,+u.slice(2));}
    // si falta un club (se cortó a mitad de guardar), ninguna liga lo sigue nombrando
    if(P.E.size<h.oe.length||P.C.size<h.oc.length){if(!P.E.size||!P.C.size)return cdpMal('Ese paquete está incompleto y no se pudo abrir.');h.oe=h.oe.filter(i=>P.E.has(i));h.oc=h.oc.filter(i=>P.C.has(i));for(const c of P.C.values())if(c.teams)c.teams=c.teams.filter(i=>P.E.has(i));}
  }catch(e){return cdpMal('No se pudo abrir el paquete.');}
  if(CDP_FUERA.has(id))return cdpMal(NO);
  CDP.p=P;CDP.arch=null;return cdpOk({id});
}
/* De dónde arranca. de: 'mundo' (el inventado entero), 'partida' (la que está abierta), 'paquete' (x.pk, uno importado), 'torneos' (los que armó en Crear torneos) o
   'cero' (x.liga, x.n, x.pais). Con x.zona (un continente) o x.paises (códigos) se queda solo con esa parte. av(0 a 1) avisa cuánto va */
async function cdpNuevo(de,x={},av){
  if((await cdpLista()).length>=CDP_LIM.proyectos)return cdpMal(`Podés tener hasta ${CDP_LIM.proyectos} paquetes. Borrá alguno que no uses.`);await cdpPinta();let pk;
  if(de==='mundo')pk=typeof mmArma==='function'?mmArma(x.semilla):packInventado();
  else if(de==='partida'){if(!S||S.sinElegir)return cdpMal('No tenés ninguna partida empezada.');pk=cdpDePartida();}
  else if(de==='paquete')pk=x.pk;
  else if(de==='torneos'){const u=ui.cr;ui.cr=x.cr||crCargar();try{if(!ui.cr.torneos.length)return cdpMal('Todavía no armaste ningún torneo.');pk=crPack();}finally{ui.cr=u;}}
  else if(de==='cero'){const u=ui.cr,n=cdpEnt(x.n,2,CDP_LIM.liga,8);ui.cr=crNuevo();try{crTorneo();const t=crSel();t.name=cdpTx(x.liga,CDP_LIM.torneo)||'Mi liga';crCantidad(t,n);if(x.modelo&&MODELOS.some(m=>m[0]===x.modelo&&n>=m[4]))ponerModelo(t,x.modelo);pk=crPack();}finally{ui.cr=u;}pk.paises.MIO=cdpTx(x.pais,CDP_LIM.pais)||'Mi país';pk.descripcion='';}
  else return cdpMal('No sé desde dónde arrancar.');
  if(de==='paquete'){if(!pk||typeof pk!=='object')return cdpMal('Ese archivo no tiene un paquete adentro.');const{extra,...r}=pk;await cdpAire();let er;try{pk=cdpSano(segLimpia(r));await cdpAire();er=validarPack(pk);}catch(e){er=[/^Hay un id/.test(e.message)?e.message:'Está mal escrito.'];}if(er.length)return cdpMal('Ese paquete no se puede usar. '+er.join(' '));}
  if(x.zona||x.paises){const ps=x.paises||((pk.continentes||[]).find(c=>c[0]===x.zona)||[0,[]])[1];pk=cdpRecorta(pk,ps);if(!pk.competiciones.some(c=>c.type==='liga'))return cdpMal('Ahí no hay ninguna liga.');}
  if(pk.equipos.length>CDP_LIM.equipos)return cdpMal('Ese paquete es demasiado grande para editarlo en el teléfono.');
  const id='c'+Date.now().toString(36)+Math.floor(Math.random()*1296).toString(36).padStart(2,'0'),P=await cdpDePack(pk,id,de,x.nombre).catch(()=>null);if(!P)return cdpMal('Ese paquete no se puede usar. Está mal escrito.');
  // primero las fichas y al final la tarjeta: si se corta a la mitad, no queda un proyecto por la mitad en la lista
  CDP.creando=id;
  try{await cdpTrans('readwrite',(p,d)=>{p.put({id,listo:0,t:Date.now()},id);d.put(P.H,id+'|h');for(const c of P.C.values())d.put(c,id+'|c|'+c.id);});const L=[...P.E.values()];
    for(let i=0;i<L.length;i+=120){await cdpTrans('readwrite',(p,d)=>{for(const t of L.slice(i,i+120))d.put(t,id+'|e|'+t.id);});if(av)av(Math.min(1,(i+120)/L.length));await cdpAire();}
    await cdpTrans('readwrite',p=>p.put(cdpFicha(P),id));
  }catch(e){CDP.creando=null;cdpBorra(id);return cdpMal('No queda lugar en el teléfono para otro paquete.');}
  CDP.creando=null;CDP.p=P;CDP.arch=null;if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(()=>{});return cdpOk({id});
}
/* Un paquete hecho a mano o con mala intención puede pedir un millón de ruedas o de grupos y dejar colgado el teléfono: cada número va a su medida,
   y lo que no tiene la forma que corresponde se saca. No toca nada de un paquete bien hecho */
function cdpSano(pk){
  if(!pk||typeof pk!=='object'||Array.isArray(pk))return pk;const ob=x=>x&&typeof x==='object'&&!Array.isArray(x),li=x=>Array.isArray(x)?x:[],m=(o,k,a,b)=>{if(o[k]==null)return;const v=cdpEnt(o[k],a,b,null);if(v==null)delete o[k];else o[k]=v;},ran=f=>{m(f,'desde',1,999);m(f,'hasta',1,999);};
  for(const t of li(pk.equipos))if(ob(t)){if(t.info!=null&&!ob(t.info))delete t.info;if(t.info&&t.info.tit!=null){if(!ob(t.info.tit))delete t.info.tit;else for(const k in t.info.tit)m(t.info.tit,k,0,999);}if(t.pl!=null){const L=li(t.pl).filter(j=>Array.isArray(j)&&typeof j[0]==='string'&&j[0].trim());if(L.length)t.pl=L;else delete t.pl;}}
  for(const c of li(pk.competiciones))if(ob(c)){
    m(c,'tier',1,9);m(c,'grupos',1,32);m(c,'pasan',1,16);m(c,'promTemp',1,10);if(c.cada!=null){if(ob(c.cada)){m(c.cada,'n',1,10);m(c.cada,'desde',1900,2200);}else delete c.cada;}if(ob(c.baja)){m(c.baja,'n',0,64);m(c.baja,'up',0,64);}if(ob(c.efecto))m(c.efecto,'plazas',0,64);if(c.puntos!=null&&!(Array.isArray(c.puntos)&&c.puntos.length===3&&c.puntos.every(x=>x>=0&&x<=10)))delete c.puntos;
    for(const f of li(c.fuentes))if(ob(f)){ran(f);m(f,'cuantos',1,256);m(f,'tope',1,64);m(f,'ultimas',1,64);}
    if(Array.isArray(c.etapas)){c.etapas=c.etapas.filter(ob).slice(0,24);for(const e of c.etapas){m(e,'vueltas',1,4);m(e,'zonas',1,32);m(e,'partidos',1,63);m(e,'extra',0,30);m(e,'total',0,256);m(e,'rondas',1,8);m(e,'mejor',1,7);m(e,'mejorF',1,7);
      if(e.entran!=null){e.entran=li(e.entran).filter(ob);for(const x of e.entran){ran(x);m(x,'mejores',1,64);}if(!e.entran.length)delete e.entran;}if(e.directo!=null)e.directo=li(e.directo).filter(x=>typeof x==='string');
      if(e.puestos!=null){e.puestos=li(e.puestos).filter(p=>Array.isArray(p)&&p.length===2&&p[0]>=1&&p[1]>=p[0]).map(p=>p.map(x=>cdpEnt(x,1,999,1)));if(!e.puestos.length)delete e.puestos;}for(const k of['fijos','regiones'])if(e[k]!=null&&!Array.isArray(e[k]))delete e[k];}}}
  if(pk.continentes!=null)pk.continentes=li(pk.continentes).filter(c=>Array.isArray(c)&&typeof c[0]==='string'&&Array.isArray(c[1])).map(([n,p])=>[n,p.filter(x=>typeof x==='string')]);
  if(pk.campeones!=null){if(!ob(pk.campeones))delete pk.campeones;else for(const k in pk.campeones){pk.campeones[k]=li(pk.campeones[k]).filter(Array.isArray);if(!pk.campeones[k].length)delete pk.campeones[k];}}for(const k of['previas','config'])if(pk[k]!=null&&!ob(pk[k]))delete pk[k];
  if([...li(pk.equipos),...li(pk.competiciones)].some(x=>ob(x)&&typeof x.id==='string'&&x.id.length>60))throw new Error('Hay un id de más de 60 letras.');return pk;
}
async function cdpDuplica(){const P=CDP.p,pk=cdpPack();pk.nombre=cdpTx(P.H.nombre+' 2',CDP_LIM.nombre);return cdpNuevo('paquete',{pk,nombre:pk.nombre});}
// los países y continentes para elegir, sin armar el mundo
function cdpMapa(){if(typeof mmPs==='function'){const K=MM_F.k.split(',').map(x=>{const[n,p]=x.split(':');return[n,p.split(' ')];}),con=new Set(MM_F.l.map(l=>l[0].slice(0,3).toUpperCase()));return{paises:Object.fromEntries(Object.entries(mmPs()).filter(([k])=>con.has(k))),continentes:K.map(([n,p])=>[n,p.filter(q=>con.has(q))])};}return{paises:{...PACK_BASE.paises},continentes:[]};}
/* de la partida salen los clubes, torneos y planteles de hoy. No salen: el jugador que creó en Mi jugador, el técnico, lo jugado, los años de cada carrera ni nada del perfil */
function cdpDePartida(){
  const mio=new Set();for(const k in S.jug||{})for(const j of S.jug[k])if(j[13])mio.add(j[0]+'|'+j[4]);
  const pk=exportarPack(),fu=new Set(Object.values(S.teams).filter(t=>t.sel).map(t=>t.id));pk.equipos=pk.equipos.filter(t=>!fu.has(t.id));if(S.continentes)pk.continentes=clone(S.continentes);
  for(const t of pk.equipos){if(t.pl)t.pl=t.pl.filter(j=>!mio.has(j[0]+'|'+j[4]));if(t.info&&t.info.fundado&&!t.info.fund)t.info.fund=t.info.fundado;}
  pk.nombre='Mi paquete';pk.autor='';pk.descripcion='';return segLimpia(pk);
}
// se queda con unos países: sus ligas, sus clubes y las copas que se pueden seguir jugando enteras
function cdpRecorta(pk,ps){
  const Z=new Set(ps),L=pk.competiciones.filter(c=>c.type==='liga'&&Z.has(c.p)),en=new Set(L.flatMap(l=>l.teams)),E=pk.equipos.filter(t=>en.has(t.id)||Z.has(t.p)&&!pk.competiciones.some(c=>c.type==='liga'&&c.teams.includes(t.id))),ids=new Set(E.map(t=>t.id)),pp=new Set([...ps,...E.map(t=>t.p)]);
  let C=pk.competiciones.filter(c=>c.type==='copa'&&(c.p==='INT'||Z.has(c.p))).map(clone);const li=new Set(L.map(l=>l.id));
  for(let n=-1;n!==C.length;){n=C.length;const co=new Set(C.map(c=>c.id)),va=f=>f.equipo!=null?ids.has(f.equipo):f.paises?f.paises.every(p=>pp.has(p)):f.lista?f.lista.every(t=>ids.has(t))&&(!f.sino||li.has(f.sino)):f.copa!=null?co.has(f.copa)&&(!f.sino||li.has(f.sino)):li.has(f.liga);
    C=C.filter(c=>{if(c.efecto&&(!li.has(c.efecto.arriba)||!li.has(c.efecto.abajo)))return false;if(c.p==='INT')return c.fuentes.length&&c.fuentes.every(va);c.fuentes=c.fuentes.filter(va);return c.fuentes.length;});}
  const co=new Set(C.map(c=>c.id));for(const c of C){if(c.sin)c.sin=c.sin.filter(x=>co.has(x));if(c.inicio&&!c.inicio.every(t=>ids.has(t)))delete c.inicio;}
  const lo=o=>o&&Object.fromEntries(Object.entries(o).filter(([k])=>li.has(k)||co.has(k)));
  return{...pk,paises:Object.fromEntries(Object.entries(pk.paises).filter(([k])=>pp.has(k))),continentes:(pk.continentes||[]).map(([n,p])=>[n,p.filter(q=>pp.has(q))]).filter(c=>c[1].length),equipos:E.map(t=>t.filial&&!ids.has(t.filial)?{...t,filial:undefined}:t),
    competiciones:[...L.map(l=>l.baja&&!li.has(l.baja.a)?{...l,baja:null}:l),...C],clasicos:(pk.clasicos||[]).filter(k=>ids.has(k[0])&&ids.has(k[1])),campeones:lo(pk.campeones),previas:lo(pk.previas)};
}
// un jugador, igual que en el paquete: [nombre, número, línea, país, año en que nació, nivel, techo, partidos, goles, altura, puesto]
function cdpJ(j,an){
  const pu=/^\d\d?$/.test(j[10])?String(j[10]):'',l='PDMA'.includes(j[2])&&j[2]?j[2]:pu?PU_L(+pu[0]):'M',lv=cdpEnt(j[5],1,99,50),r=[cdpTx(j[0],CDP_LIM.jugador)||'Sin nombre',cdpEnt(j[1],0,99,0),l,/^[A-Z]{3}$/.test(j[3])?j[3]:'OTR',cdpEnt(j[4],an-50,an-14,an-24),lv,Math.max(lv,cdpEnt(j[6],1,99,lv)),cdpEnt(j[7],0,2000,0),cdpEnt(j[8],0,2000,0),j[9]?cdpEnt(j[9],140,220,null):null,pu];
  if(!pu)r[10]=puDe(r.slice(0,10));return r;
}
// dos con el mismo nombre y el mismo año en un club se confunden en el juego: al segundo se le corre un año
function cdpSinRep(L){const v=new Set();for(const j of L){while(v.has(j[0]+'|'+j[4]))j[4]--;v.add(j[0]+'|'+j[4]);}return L;}
async function cdpDePack(pk,id,de,nombre){
  const an=cdpEnt(pk.anio,1950,2100,2027),P={id,E:new Map(),C:new Map(),un:[],re:[],us:0,H:{nombre:cdpTx(nombre||(de==='mundo'||de==='cero'||de==='torneos'?'Mi paquete':pk.nombre),CDP_LIM.nombre)||'Mi paquete',autor:'',descripcion:'',anio:an,paises:{},clasicos:[],oe:[],oc:[],desde:de,creado:Date.now()}},H=P.H;
  for(const k in pk.paises)H.paises[k]=cdpTx(pk.paises[k],CDP_LIM.pais);for(const k of['continentes','campeones','previas','config'])if(pk[k]&&Object.keys(pk[k]).length)H[k]=clone(pk[k]);H.clasicos=(pk.clasicos||[]).map(k=>[k[0],k[1],cdpTx(k[2],CDP_LIM.clasico)]);
  await cdpDeA(pk.equipos,e=>{const t={id:e.id,n:cdpTx(e.n,CDP_LIM.club),p:e.p,lv:cdpEnt(e.lv,1,99,50)};if(HEX.test(e.c1||''))t.c1=e.c1;if(HEX.test(e.c2||''))t.c2=e.c2;const k=typeof e.k==='string'?/^([a-z])(?::(#?[0-9a-f]{3}|#?[0-9a-f]{6}))?$/i.exec(e.k):null;if(k&&KIT_P[k[1]])t.k=k[1]+(k[2]?':'+k[2].replace('#',''):'');else if(!e.k){const q=kitT({p:e.p,n:e.n,c1:t.c1,c2:t.c2});if(q.e!=='l')t.k=q.e+('twijn'.includes(q.e)&&HEX.test(q.c||'')?':'+q.c.replace('#',''):'');}if(typeof e.s==='string'&&cdpTx(e.s,3))t.s=cdpTx(e.s,3).toUpperCase();
    if(typeof e.escudo==='string'&&SEG_IMG.test(e.escudo))t.escudo=e.escudo;if(e.loc!=null)t.loc=+e.loc;if(e.filial)t.filial=String(e.filial);const I=e.info||{},i={};for(const k of['ciudad','estadio','apodo','completo'])if(I[k])i[k]=cdpTx(I[k],k==='completo'?80:CDP_LIM.estadio);for(const k of['cap','fund'])if(+I[k])i[k]=+I[k];if(I.gol&&Array.isArray(I.gol))i.gol=[cdpTx(I.gol[0],40),+I.gol[1]||0];if(I.tit&&Object.keys(I.tit).length)i.tit=clone(I.tit);if(Object.keys(i).length)t.info=i;
    if(Array.isArray(e.pl)&&e.pl.length)t.pl=cdpSinRep(e.pl.slice(0,CDP_LIM.plantel).map(j=>cdpJ(j,an)));P.E.set(t.id,t);H.oe.push(t.id);});
  for(const c of pk.competiciones){const o={};for(const k of CDP_KC)if(c[k]!=null)o[k]=clone(c[k]);o.name=cdpTx(o.name,CDP_LIM.torneo);if(o.type==='liga'&&!('baja'in o))o.baja=null;if(o.type==='copa'&&!('efecto'in o))o.efecto=null;P.C.set(o.id,o);H.oc.push(o.id);}
  return P;
}

/* ---- mirar ---- */
const cdpClubes=()=>[...CDP.p.E.values()],cdpLigas=(P=CDP.p)=>[...P.C.values()].filter(c=>c.type==='liga'),cdpCopas=()=>[...CDP.p.C.values()].filter(c=>c.type==='copa'),cdpT=id=>CDP.p.E.get(id),cdpC=id=>CDP.p.C.get(id),cdpLigaDe=id=>cdpLigas().find(l=>l.teams.includes(id))||null;
// la camiseta como la pide kitCam(), y los estilos para elegir
const CDP_EST=Object.entries({...KIT_N,x:'Banda cruzada',z:'Banda cruzada al revés'}).map(([k,n])=>({k,n,tres:'twijn'.includes(k)}));
function cdpKit(t){const[e,c]=(t.k||'l').split(':'),[a,b]=colores({p:'~',n:t.n,c1:t.c1,c2:t.c2}),A=figLum(a)<figLum(b)?a:b;return{e,a,b,c:c?'#'+c:e==='j'?b:figLum(b)>.5?'#16244A':'#F2F4F8',m:null,sh:e==='l'?b:A,so:a};}
const CDP_BU=new WeakMap(),cdpClave=t=>{const k=t.n+'|'+(t.s||'')+'|'+(t.info&&t.info.ciudad||'');let x=CDP_BU.get(t);if(!x||x[0]!==k)CDP_BU.set(t,x=[k,' '+cdpN(k)]);return x[1];};
function cdpBusca(q,max=40){q=cdpN(q);if(!q)return[];const a=[],b=[];for(const t of CDP.p.E.values()){const k=cdpClave(t);if(k.startsWith(' '+q))a.push(t.id);else if(k.includes(' '+q))b.push(t.id);else if(q.length>2&&k.includes(q))b.push(t.id);if(a.length>=max)break;}return[...a,...b].slice(0,max);}
const cdpNivelPl=pl=>Math.max(1,Math.min(99,Math.round(fuerzaJ(pl))));
/* El plantel de un club. Si no tiene, el juego lo inventa a partir del nombre: al mirarlo queda escrito, así no cambia si después se le cambia el nombre al club */
function cdpInventa(t){const L=plantelInventado({...t},CDP.p.H.anio).map(j=>j.slice());puReparte(L);return cdpSinRep(L.map(j=>cdpJ([...j.slice(0,10),puDe(j)],CDP.p.H.anio)));}
function cdpPlantel(id){const t=cdpT(id);if(!t)return[];if(!t.pl){t.pl=cdpInventa(t);t.lv=cdpNivelPl(t.pl);const P=CDP.p;cdpAnota(cdpTrans('readwrite',(p,d)=>d.put(t,P.id+'|e|'+id))).catch(()=>{});}return t.pl;}
const cdpEdad=j=>CDP.p.H.anio-j[4];

/* ---- datos generales, países y clásicos ---- */
function cdpDatos(c){return cdpHace('Datos del paquete',()=>{for(const[k,n]of[['nombre',CDP_LIM.nombre],['autor',CDP_LIM.autor],['descripcion',CDP_LIM.desc]])if(c[k]!=null){const v=cdpTx(c[k],n);if(k==='nombre'&&!v)return cdpMal('El paquete necesita un nombre.');cdpPH(k,v);if(!v)CDP.p.H[k]='';}});}
function cdpPais(k,n){return cdpHace('Nombre del país',P=>{n=cdpTx(n,CDP_LIM.pais);if(!P.H.paises[k])return cdpMal('Ese país no está.');if(!n)return cdpMal('El país necesita un nombre.');cdpPH('paises',{...P.H.paises,[k]:n});});}
function cdpPaisMas(n){return cdpHace('País nuevo',P=>{n=cdpTx(n,CDP_LIM.pais);if(!n)return cdpMal('El país necesita un nombre.');if(Object.values(P.H.paises).some(x=>cdpN(x)===cdpN(n)))return cdpMal('Ya hay un país con ese nombre.');if(Object.keys(P.H.paises).length>=CDP_LIM.paises)return cdpMal('No entran más países.');
  // si es uno conocido usa su código, así los jugadores inventados salen con nombres de ahí
  const con=typeof mmPs==='function'?mmPs():PACK_BASE.paises,z=(cdpN(n).replace(/ /g,'')+'xxx').toUpperCase().replace(/[^A-Z]/g,'X');let k=Object.keys(con).find(q=>cdpN(con[q])===cdpN(n)&&!P.H.paises[q]);
  if(!k)for(const c of[z.slice(0,3),...Array.from({length:676},(_,i)=>z[0]+String.fromCharCode(65+Math.floor(i/26),65+i%26))])if(!P.H.paises[c]&&!con[c]&&c!=='INT'&&c!=='OTR'){k=c;break;}
  cdpPH('paises',{...P.H.paises,[k]:n});return cdpOk({id:k});});}
function cdpPaisSaca(k){return cdpHace('Sacar país',P=>{if(cdpClubes().some(t=>t.p===k)||[...P.C.values()].some(c=>c.p===k))return cdpMal('Ese país todavía tiene clubes o torneos. Sacalos primero.');const o={...P.H.paises};delete o[k];if(!Object.keys(o).length)return cdpMal('Tiene que quedar al menos un país.');cdpPH('paises',o);if(P.H.continentes)cdpPH('continentes',P.H.continentes.map(([n,p])=>[n,p.filter(q=>q!==k)]).filter(c=>c[1].length));});}
const cdpEsCl=(k,a,b)=>k[0]===a&&k[1]===b||k[0]===b&&k[1]===a;
function cdpClasico(a,b,n){return cdpHace('Clásico',P=>{if(a===b||!cdpT(a)||!cdpT(b))return cdpMal('Elegí dos clubes distintos.');n=cdpTx(n,CDP_LIM.clasico)||'Clásico';const L=P.H.clasicos;cdpPH('clasicos',L.some(k=>cdpEsCl(k,a,b))?L.map(k=>cdpEsCl(k,a,b)?[k[0],k[1],n]:k):[...L,[a,b,n]]);});}
function cdpClasicoSaca(a,b){return cdpHace('Sacar clásico',P=>{const L=P.H.clasicos.filter(k=>!cdpEsCl(k,a,b));P.H.clasicos.length!==L.length&&cdpPH('clasicos',L);});}

/* ---- ligas y copas ----  para editar el formato con lo que ya hay: ui.cdpL=cdpLigaCopia(id), dibujar editorEtapas(ui.cdpL,true) y al terminar cdpLigaLista() */
const cdpIdC=p=>{let i=1;while(CDP.p.C.has(p+i))i++;return p+i;},cdpIdE=()=>{let n=CDP.p.nid||0;if(!n)for(const k of CDP.p.E.keys()){const m=/^t(\d{1,7})$/.exec(k);if(m)n=Math.max(n,+m[1]);}do n++;while(CDP.p.E.has('t'+n));CDP.p.nid=n;return't'+n;};
const cdpLigaCopia=id=>clone(cdpC(id));
function cdpLigaLista(){const l=ui.cdpL;ui.cdpL=null;return l?cdpComp(l.id,l):cdpMal('No había ninguna liga abierta.');}
// al cambiar la cantidad de clubes se rearma el modelo, y una tabla partida llega hasta el último
function cdpAjusta(l){const c=clone(l),m=l.etapas&&l.modelo&&MODELOS.find(x=>x[0]===l.modelo),n=l.teams.length;if(m)ponerModelo(c,n>=m[4]?l.modelo:'iv');else if(c.etapas)for(const e of c.etapas)if(e.puestos){e.puestos=e.puestos.filter(p=>p[0]<n);if(e.puestos.length)e.puestos[e.puestos.length-1][1]=n;}for(const k of['etapas','campeon','formato','modelo'])cdpPC(l,k,c[k]);if(l.baja&&l.baja.n>n-2)cdpPC(l,'baja',{...l.baja,n:Math.max(0,n-2)});}
function cdpComp(id,c){return cdpHace('Cambiar torneo',P=>{
  const o=cdpC(id);if(!o)return cdpMal('Ese torneo no está.');if(c.name!=null){const n=cdpTx(c.name,CDP_LIM.torneo);if(!n)return cdpMal('El torneo necesita un nombre.');cdpPC(o,'name',n);}
  if(c.p!=null){if(!P.H.paises[c.p]&&!(o.type==='copa'&&c.p==='INT'))return cdpMal('Ese país no está en el paquete.');cdpPC(o,'p',c.p);}
  if(o.type==='liga'){
    if(c.tier!=null)cdpPC(o,'tier',cdpEnt(c.tier,1,9,1));if(c.modelo&&c.modelo!==o.modelo&&!c.etapas){const x=clone(o);ponerModelo(x,c.modelo);for(const k of['etapas','campeon','formato','modelo'])cdpPC(o,k,x[k]);}else for(const k of['etapas','campeon','modelo'])if(k in c||c.id)cdpPC(o,k,c[k]);
    if(c.formato==='i'||c.formato==='iv')cdpPC(o,'formato',c.formato);for(const k of['puntos','desempate','descenso','promTemp'])if(k in c)cdpPC(o,k,c[k]);
    if('baja'in c){if(!c.baja)cdpBaja(o,null);else{const b=c.baja,u=cdpC(b.a);if(!u||u.type!=='liga'||b.a===id)return cdpMal('Elegí a qué liga bajan.');for(let x=u,i=0;x&&i<9;i++,x=x.baja&&cdpC(x.baja.a))if(x.id===id)return cdpMal('Esa liga ya está más arriba: no pueden bajar ahí.');const m=Math.max(0,o.teams.length-2),n=cdpEnt(b.n,0,m,2);cdpBaja(o,{a:b.a,n,up:cdpEnt(b.up,0,Math.max(0,u.teams.length-1),n)});if(u.tier<=o.tier)cdpPC(u,'tier',o.tier+1);}}
    if(o.etapas){const e=revisarEtapas(o);if(e.length)return cdpMal('Así no se puede jugar: '+e.join('; ')+'.');}
  }else{
    for(const[k,v]of Object.entries({formato:['eliminacion','grupos','todos'],cruces:['posicion','sorteo','zona'],orden:['puesto','lista'],cuando:['durante','despues']}))if(v.includes(c[k]))cdpPC(o,k,c[k]);if(c.formato&&!c.etapas&&o.etapas)cdpPC(o,'etapas',null);
    for(const k of['gruposIV','llavesIV','finalUnica'])if(k in c)cdpPC(o,k,!!c[k]);if(c.grupos!=null)cdpPC(o,'grupos',cdpEnt(c.grupos,1,16,2));if(c.pasan!=null)cdpPC(o,'pasan',cdpEnt(c.pasan,1,8,2));
    // cupos: [{liga, desde, hasta}] o {copa, desde, hasta}, {equipo}
    if(c.fuentes){const F=c.fuentes.filter(f=>f.equipo?cdpT(f.equipo):f.lista||f.paises||cdpC(f.liga||f.copa)).map(f=>'desde'in f?{...f,desde:cdpEnt(f.desde,1,99,1),hasta:Math.max(cdpEnt(f.desde,1,99,1),cdpEnt(f.hasta,1,99,1))}:f);if(!F.length)return cdpMal('La copa necesita clubes de alguna liga.');cdpPC(o,'fuentes',F);if(o.inicio)cdpPC(o,'inicio',null);if(o.etapas&&!copaEtapas(o,cdpCuantos(o)))cdpPC(o,'etapas',null);}
  }});}
const cdpBaja=(o,v)=>{if(cdpIgual(o.baja,v))return;const Q=CDP.q.c,x=o.id in Q?Q[o.id]:(Q[o.id]={});if(x&&!('*'in x)&&!('baja'in x))x.baja=o.baja;o.baja=v;};
// cuántos clubes juegan una copa (sin contar repetidos)
function cdpCuantos(c,n=0){if(!c||n>5)return 0;let s=0;for(const f of c.fuentes||[]){if(f.equipo)s++;else if(f.lista)s+=Math.min(f.cuantos|0,f.lista.length);else if(f.paises)s+=f.cuantos|0;else if(f.ultimas)continue;else if(f.sino)s+=f.hasta-f.desde+1;else{const q=cdpC(f.copa||f.liga),t=!q?0:q.type==='liga'?q.teams.filter(i=>{const t=cdpT(i);return t&&!t.filial;}).length:cdpCuantos(q,n+1);s+=Math.max(0,Math.min(f.hasta,t)-f.desde+1);}}return s;}
function cdpLigaMas(x={}){return cdpHace('Liga nueva',P=>{
  if(P.C.size>=CDP_LIM.torneos)return cdpMal('No entran más torneos.');const ar=x.arriba&&cdpC(x.arriba),p=ar?ar.p:P.H.paises[x.p]?x.p:Object.keys(P.H.paises)[0],l={id:cdpIdC('liga'),type:'liga',name:cdpTx(x.name,CDP_LIM.torneo)||(ar?'Segunda división':'Liga nueva'),p,tier:ar?ar.tier+1:1,formato:'iv',modelo:'iv',baja:null,teams:[]};
  cdpMasUno('c',l);const r=cdpCantidad(l.id,cdpEnt(x.n,2,CDP_LIM.liga,10),ar?Math.max(20,Math.round(ar.teams.reduce((s,i)=>s+cdpT(i).lv,0)/Math.max(1,ar.teams.length))-12):0);if(r.mal)return r;if(x.modelo)cdpComp(l.id,{modelo:x.modelo});if(ar)cdpComp(ar.id,{baja:{a:l.id,n:2,up:2}});return cdpOk({id:l.id});});}
function cdpCopaMas(x={}){return cdpHace('Copa nueva',P=>{
  if(P.C.size>=CDP_LIM.torneos)return cdpMal('No entran más torneos.');const L=(x.ligas||cdpLigas().slice(0,1).map(l=>l.id)).map(cdpC).filter(l=>l&&l.type==='liga');if(!L.length)return cdpMal('Primero hace falta una liga.');const ps=new Set(L.map(l=>l.p));
  const c={...clone(COPA0),id:cdpIdC('copa'),name:cdpTx(x.name,CDP_LIM.torneo)||'Copa nueva',p:x.p||(ps.size>1?'INT':L[0].p),cuando:'durante',fuentes:L.map(l=>({liga:l.id,desde:1,hasta:Math.min(l.teams.length,cdpEnt(x.n,1,CDP_LIM.liga,Math.max(2,Math.round(16/L.length))))}))};cdpMasUno('c',c);const r=cdpComp(c.id,{...x,name:null,p:null,fuentes:null});return r&&r.mal?r:cdpOk({id:c.id});});}
function cdpCompSaca(id,conClubes){return cdpHace('Sacar torneo',P=>{
  const o=cdpC(id);if(!o)return cdpMal('Ese torneo no está.');if(o.type==='liga'&&cdpLigas().length<2)return cdpMal('El paquete necesita al menos una liga.');if(conClubes&&o.teams)for(const t of o.teams.slice())cdpClubSaca(t);cdpMenosUno('c',o);
  for(const c of[...P.C.values()]){if(c.baja&&c.baja.a===id)cdpBaja(c,null);if(c.type!=='copa')continue;if(c.efecto&&(c.efecto.arriba===id||c.efecto.abajo===id)){cdpCompSaca(c.id);continue;}const F=c.fuentes.filter(f=>f.liga!==id&&f.copa!==id).map(f=>f.sino===id?{...f,sino:undefined}:f);if(!F.length){cdpCompSaca(c.id);continue;}cdpPC(c,'fuentes',clone(F));if(c.sin)cdpPC(c,'sin',c.sin.filter(x=>x!==id));}
  for(const k of['campeones','previas'])if(P.H[k]&&P.H[k][id]){const q={...P.H[k]};delete q[id];cdpPH(k,q);}});}
function cdpCantidad(id,n,lv){return cdpHace('Cantidad de clubes',()=>{const l=cdpC(id);if(!l||!l.teams)return cdpMal('Esa liga no está.');n=cdpEnt(n,2,CDP_LIM.liga,l.teams.length);while(l.teams.length<n){const r=cdpClubMas(id,{lv:lv?cdpEnt(lv+Math.random()*12-6,1,99):undefined},true);if(r.mal)return r;}while(l.teams.length>n){const q=l.teams.length;cdpClubSaca(l.teams[q-1],true);if(l.teams.length>=q)cdpPC(l,'teams',l.teams.slice(0,q-1));}cdpAjusta(l);});}

/* ---- clubes ---- */
function cdpNomClub(p){
  const us=new Set(cdpClubes().map(t=>cdpN(t.n))),re=typeof mmReal==='function'?mmReal:(s=>{const n=cdpN(s);return PACK_BASE.equipos.some(t=>cdpN(t.n)===n);}),mm=typeof mmZona==='function'&&MM_C[p]?p:typeof mmZona==='function'?'URU':null;
  for(let i=0;i<400;i++){let n;if(mm){const z=mmZona(mm,Math.random),l=cdpAl(cdpAl(z.L)),M=z.M.flatMap(([m,k])=>Array(Math.max(1,Math.min(9,Math.round(k)))).fill(m)),m=cdpAl(M);if(m.includes('@')&&!z.W.length)continue;n=mmLat(m.replace('@',m.includes('@')?cdpAl(z.W):'').replace('{}',l).replace(/ de El /,' del '));}else n=cdpAl(MOLDES_ES).replace('{}',cdpAl((LUGARES[p]||Object.values(LUGARES).join()).split(',')));
    if(n.length<=CDP_LIM.largo&&!us.has(cdpN(n))&&!re(n))return n;}
  return'Club '+(us.size+1);}
// tres letras que no tenga otro club del país
function cdpSigla(n,p,menos){const ya=new Set(cdpClubes().filter(t=>t.p===p&&t.id!==menos).map(t=>t.s)),W=cdpN(n).toUpperCase().split(' ').filter(w=>!/^(DE|DEL|LA|EL|LOS|LAS|FC|SC|CD|CA|CLUB|\d+)$/.test(w)),z=W.join('')||'CLU',C=[W.length>2?W[0][0]+W[1][0]+W[2][0]:'',z.slice(0,3),W[1]?W[0][0]+W[1].slice(0,2):'',W[1]?W[0].slice(0,2)+W[1][0]:''];for(let i=2;i<z.length;i++)C.push(z.slice(0,2)+z[i]);for(let i=0;i<26;i++)C.push((z+'X').slice(0,2)+String.fromCharCode(65+i));return C.find(s=>s.length===3&&!ya.has(s))||(z+'XX').slice(0,3);}
function cdpClubMas(liga,x={},deA){return cdpHace('Club nuevo',P=>{
  const l=cdpC(liga);if(!l||!l.teams)return cdpMal('Elegí una liga.');if(l.teams.length>=CDP_LIM.liga)return cdpMal(`En una liga entran hasta ${CDP_LIM.liga} clubes.`);if(P.E.size>=CDP_LIM.equipos)return cdpMal('No entran más clubes en el paquete.');
  const a=cdpAl(TINTAS);let b=a;while(b===a)b=cdpAl(TINTAS);const n=cdpTx(x.n,CDP_LIM.club)||cdpNomClub(l.p),m=l.teams.length?Math.round(l.teams.reduce((s,i)=>s+cdpT(i).lv,0)/l.teams.length):58,t={id:cdpIdE(),n,p:l.p,lv:cdpEnt(x.lv,1,99,cdpEnt(m+Math.random()*10-5,1,99)),c1:a,c2:b,k:cdpAl([...'lllllrrhmagx']),s:cdpSigla(n,l.p)};
  cdpMasUno('e',t);cdpPC(l,'teams',[...l.teams,t.id]);if(!deA)cdpAjusta(l);return cdpOk({id:t.id});});}
/* c: {n nombre, s sigla, ciudad, estadio, apodo, cap, fund, c1, c2, c3 colores, e estilo, lv nivel, p país, escudo:null para sacarlo} */
function cdpClub(id,c){return cdpHace('Cambiar club',P=>{
  const t=cdpT(id);if(!t)return cdpMal('Ese club no está.');if(c.n!=null){const n=cdpTx(c.n,CDP_LIM.club);if(!n)return cdpMal('El club necesita un nombre.');cdpPE(t,'n',n);}
  if(c.s!=null){const s=cdpN(c.s).replace(/ /g,'').toUpperCase();if(s&&s.length!==3)return cdpMal('La sigla lleva tres letras.');cdpPE(t,'s',s);}
  if(c.p!=null){if(!P.H.paises[c.p])return cdpMal('Ese país no está en el paquete.');cdpPE(t,'p',c.p);}
  for(const k of['c1','c2'])if(c[k]!=null){if(!HEX.test(c[k]))return cdpMal('Ese color no se entiende.');cdpPE(t,k,c[k].toLowerCase());}
  if(c.e!=null||c.c3!=null){const[e0,k0]=(t.k||'l').split(':'),e=c.e!=null?c.e:e0,k=c.c3!=null?c.c3.replace('#',''):k0;if(!KIT_P[e])return cdpMal('Ese estilo de camiseta no existe.');if(k&&!HEX.test('#'+k))return cdpMal('Ese color no se entiende.');cdpPE(t,'k',e+(k?':'+k.toLowerCase():''));}
  const I={...t.info};let ca=0;for(const[k,n]of[['ciudad',CDP_LIM.ciudad],['estadio',CDP_LIM.estadio],['apodo',CDP_LIM.ciudad]])if(c[k]!=null){ca=1;const v=cdpTx(c[k],n);if(v)I[k]=v;else delete I[k];}for(const[k,a,b]of[['cap',100,250000],['fund',1800,P.H.anio]])if(c[k]!=null){ca=1;if(+c[k])I[k]=cdpEnt(c[k],a,b);else delete I[k];}if(ca)cdpPE(t,'info',Object.keys(I).length?I:null);
  if(c.escudo===null)cdpPE(t,'escudo',null);
  if(c.lv!=null&&cdpPuede('nivelClub')){const v=cdpEnt(c.lv,1,99,t.lv);if(t.pl){let L=t.pl;for(let i=0;i<6&&cdpNivelPl(L)!==v;i++){const d=v-cdpNivelPl(L);L=L.map(j=>{const r=j.slice();r[5]=cdpEnt(j[5]+d,1,99);r[6]=Math.max(r[5],cdpEnt(j[6]+d,1,99));return r;});}cdpPE(t,'pl',L);cdpPE(t,'lv',cdpNivelPl(L));}else cdpPE(t,'lv',v);}});}
function cdpClubSaca(id,deA){return cdpHace('Sacar club',P=>{
  const t=cdpT(id);if(!t)return cdpMal('Ese club no está.');const l=cdpLigaDe(id);if(l&&l.teams.length<=2&&P.C.has(l.id)&&!deA&&cdpLigas().length<2)return cdpMal('La liga necesita al menos dos clubes.');if(l){cdpPC(l,'teams',l.teams.filter(x=>x!==id));if(!deA)cdpAjusta(l);}
  for(const c of P.C.values()){if(c.fuentes&&c.fuentes.some(f=>f.equipo===id||f.lista&&f.lista.includes(id)))cdpPC(c,'fuentes',c.fuentes.filter(f=>f.equipo!==id).map(f=>f.lista?{...f,lista:f.lista.filter(x=>x!==id)}:f).filter(f=>!f.lista||f.lista.length));if(c.inicio&&c.inicio.includes(id))cdpPC(c,'inicio',null);if(c.etapas&&c.etapas.some(e=>e.fijos&&e.fijos.some(z=>z.includes(id))))cdpPC(c,'etapas',c.etapas.map(e=>{if(!e.fijos)return e;const{fijos,...r}=e;return r;}));}
  if(P.H.clasicos.some(k=>k[0]===id||k[1]===id))cdpPH('clasicos',P.H.clasicos.filter(k=>k[0]!==id&&k[1]!==id));for(const x of P.E.values())if(x.filial===id)cdpPE(x,'filial',null);
  if(P.H.campeones)for(const k in P.H.campeones)if(P.H.campeones[k].some(x=>x[1]===id))cdpPH('campeones',{...P.H.campeones,[k]:P.H.campeones[k].map(x=>x[1]===id?[x[0],t.n]:x)});cdpMenosUno('e',t);});}
function cdpMueve(id,liga){return cdpHace('Mover club',()=>{const t=cdpT(id),a=cdpLigaDe(id),b=liga?cdpC(liga):null;if(!t||liga&&(!b||!b.teams))return cdpMal('Elegí una liga.');if(a===b)return;if(b&&b.teams.length>=CDP_LIM.liga)return cdpMal(`En una liga entran hasta ${CDP_LIM.liga} clubes.`);if(a){cdpPC(a,'teams',a.teams.filter(x=>x!==id));cdpAjusta(a);}if(b){cdpPC(b,'teams',[...b.teams,id]);cdpAjusta(b);if(CDP.p.H.paises[b.p])cdpPE(t,'p',b.p);}});}
/* Copia un club. Sin x.sobre hace uno nuevo en x.liga (o en la misma); con x.sobre pasa la camiseta, el escudo y el plantel a ese club, que se queda con su nombre.
   Los jugadores van con otros nombres y el mismo nivel, edad y puesto; con x.mismos:true, tal cual */
function cdpCopia(id,x={}){return cdpHace('Copiar club',()=>{
  const t=cdpT(id);if(!t)return cdpMal('Ese club no está.');let d;if(x.sobre){d=cdpT(x.sobre);if(!d||d===t)return cdpMal('Elegí otro club.');}else{const l=x.liga||(cdpLigaDe(id)||{}).id,r=cdpClubMas(l,{n:cdpTx(t.n.slice(0,CDP_LIM.club-2)+' 2',CDP_LIM.club),lv:t.lv});if(r.mal)return r;d=cdpT(r.id);if(t.info){const{tit,gol,...i}=t.info;cdpPE(d,'info',i);}}
  for(const k of['c1','c2','k','escudo'])cdpPE(d,k,t[k]);if(t.pl){const L=x.mismos?t.pl.map(j=>j.slice()):t.pl.map(j=>{const r=j.slice();r[0]=cdpTx(nombreNuevo(j[3]),CDP_LIM.jugador);r[7]=r[8]=0;return r;});cdpPE(d,'pl',L);}cdpPE(d,'lv',t.lv);return cdpOk({id:d.id});});}
/* El escudo sale de la galería: se achica a 256 como mucho y se vuelve a dibujar, así no lleva ni el lugar ni la fecha de la foto, ni nada escondido */
async function cdpImagen(f){
  if(!f||!f.size)throw new Error('No elegiste ninguna imagen.');if(f.size>CDP_LIM.foto)throw new Error('Esa imagen es muy pesada. Probá con otra o recortala antes.');if(/svg|xml|html/i.test(f.type))throw new Error('Ese tipo de imagen no se puede usar. Tiene que ser una foto, un PNG, un JPG o un WebP.');
  const u=URL.createObjectURL(f);try{const i=new Image();i.src=u;try{await i.decode();}catch(e){throw new Error('No se pudo abrir esa imagen. Tiene que ser PNG, JPG o WebP.');}const w=i.naturalWidth,h=i.naturalHeight;if(!w||!h||w*h>6e7)throw new Error('Esa imagen es demasiado grande. Probá con otra o recortala antes.');
    let mejor=null;for(const[m,q]of[[256,.88],[256,.74],[192,.8],[160,.75],[128,.7],[96,.6]]){const k=Math.min(1,m/Math.max(w,h)),c=document.createElement('canvas');c.width=Math.max(1,Math.round(w*k));c.height=Math.max(1,Math.round(h*k));const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(i,0,0,c.width,c.height);
      let d=c.toDataURL('image/webp',q);if(!/^data:image\/webp/.test(d))d=c.toDataURL('image/png');if(!mejor||d.length<mejor.d.length)mejor={d,w:c.width,h:c.height};if(d.length<=CDP_LIM.escudo)break;}
    return mejor;}finally{URL.revokeObjectURL(u);}}
async function cdpEscudo(id,f){const P=CDP.p;let m;try{m=await cdpImagen(f);}catch(e){return cdpMal(e.message);}if(CDP.p!==P)return cdpMal('Se cerró el paquete.');return cdpHace('Escudo',()=>{const t=cdpT(id);if(!t)return cdpMal('Ese club no está.');cdpPE(t,'escudo',m.d);return cdpOk({w:m.w,h:m.h,bytes:m.d.length});});}

/* ---- jugadores ----  c: {n nombre, edad, pu puesto (0 a 9 de PUS, o '17' con el segundo), lv nivel, te techo, num número, nac país} */
const cdpPl=(t,L)=>{cdpPE(t,'pl',L);cdpPE(t,'lv',cdpNivelPl(L));};
function cdpJugArma(j,c){
  const an=CDP.p.H.anio,r=j.slice();if(c.n!=null)r[0]=cdpTx(c.n,CDP_LIM.jugador);if(!r[0])return'El jugador necesita un nombre.';if(c.edad!=null&&cdpPuede('edadJugador'))r[4]=an-cdpEnt(c.edad,15,45,24);if(c.pu!=null&&/^\d\d?$/.test(c.pu)){r[10]=String(c.pu);r[2]=PU_L(+r[10][0]);}
  if(cdpPuede('nivelJugador')){if(c.lv!=null){r[5]=cdpEnt(c.lv,1,99,50);r[6]=Math.max(r[6],r[5]);}if(c.te!=null)r[6]=Math.max(r[5],cdpEnt(c.te,1,99,r[5]));}if(c.num!=null)r[1]=cdpEnt(c.num,0,99,0);if(c.nac!=null&&/^[A-Z]{3}$/.test(c.nac))r[3]=c.nac;return r;}
const cdpYaEsta=(L,r,i)=>L.some((x,k)=>k!==i&&x[0]===r[0]&&x[4]===r[4]);
function cdpJug(id,i,c){cdpPlantel(id);return cdpHace('Cambiar jugador',()=>{const t=cdpT(id),j=t&&t.pl[i];if(!j)return cdpMal('Ese jugador no está.');const r=cdpJugArma(j,c);if(typeof r==='string')return cdpMal(r);if(cdpYaEsta(t.pl,r,i))return cdpMal('Ya hay otro con ese nombre y esa edad en el club.');cdpPl(t,t.pl.map((x,k)=>k===i?r:x));});}
function cdpJugMas(id,c={}){cdpPlantel(id);return cdpHace('Jugador nuevo',()=>{const t=cdpT(id);if(!t)return cdpMal('Ese club no está.');if(t.pl.length>=CDP_LIM.plantel)return cdpMal(`En un plantel entran hasta ${CDP_LIM.plantel}.`);const an=CDP.p.H.anio,lv=cdpEnt(t.lv-3,1,99),r=cdpJugArma([cdpTx(nombreNuevo(t.p),CDP_LIM.jugador),numLibre(t.pl),'M',t.p,an-22,lv,Math.min(99,lv+4),0,0,null,'5'],c);if(typeof r==='string')return cdpMal(r);if(cdpYaEsta(t.pl,r,-1))return cdpMal('Ya hay otro con ese nombre y esa edad en el club.');cdpPl(t,[...t.pl,r]);return cdpOk({i:t.pl.length-1});});}
function cdpJugSaca(id,i){cdpPlantel(id);return cdpHace('Sacar jugador',()=>{const t=cdpT(id);if(!t||!t.pl[i])return cdpMal('Ese jugador no está.');if(t.pl.length<2)return cdpMal('Tiene que quedar alguno.');cdpPl(t,t.pl.filter((_,k)=>k!==i));});}

/* ---- pegar listas ---- */
const CDP_PU=[['arq arquero arquera portero portera golero golera goleiro guardameta gk goalkeeper po p','arquero suplente'],['ld ltd rb lateral','lateral derecho|lateral direito|lateral der|lat der|carrilero derecho|marcador derecho'],['dfc def defensa defensor defensora zaguero zagueiro central cb d','defensa central|marcador central|defensor central|zaguero central'],['li lti lb','lateral izquierdo|lateral esquerdo|lateral izq|lat izq|carrilero izquierdo|marcador izquierdo'],['mcd cdm vc pivote contencion volante5','volante central|medio centro defensivo|mediocentro defensivo|volante defensivo|volante de marca|cinco'],['mc cm med medio mediocampista volante centrocampista mediocentro interior m','medio centro|volante mixto|volante interno|medio campo|meio campo'],['mco cam enganche mediapunta armador diez','medio centro ofensivo|mediocentro ofensivo|media punta|volante ofensivo'],['ed ext extremo rw md puntero wing','extremo derecho|puntero derecho|volante derecho|punta derecha'],['ei lw mi','extremo izquierdo|puntero izquierdo|volante izquierdo|punta izquierda'],['dc del delantero delantera atacante punta st cf fw centrodelantero centroforward nueve a','delantero centro|centro delantero|centro atacante|segunda punta']];
const CDP_PUM=new Map(CDP_PU.flatMap(([a,b],i)=>[...a.split(' '),...b.split('|')].map(x=>[x,i])));PUS.forEach(([a,b],i)=>{CDP_PUM.set(cdpN(a),i);CDP_PUM.set(cdpN(b),i);});
const CDP_COL={rojo:'#d0202e',azul:'#1f3f91',verde:'#1d7a3e',amarillo:'#f2c200',negro:'#1c1c1c',blanco:'#ffffff',celeste:'#7fc4ea',violeta:'#5b2d8e',morado:'#5b2d8e',naranja:'#e8641b',bordo:'#7a1e3a',granate:'#7a1e3a',rosa:'#ef8fb4',rosado:'#ef8fb4',gris:'#8a8f98',marron:'#6b4226',dorado:'#c9a227',turquesa:'#12807a','azul oscuro':'#0b2a5c','azul marino':'#0b2a5c','verde oscuro':'#0f5b3a'};
const cdpColor=s=>{s=String(s||'').trim();return HEX.test(s)?s.toLowerCase():/^[0-9a-f]{6}$/i.test(s)?'#'+s.toLowerCase():CDP_COL[cdpN(s)]||null;};
function cdpNacDe(s){const P=CDP.p.H.paises,M={...(typeof mmPs==='function'?mmPs():{}),...P},u=String(s).trim();if(/^[A-Z]{3}$/.test(u)&&M[u])return u;const n=cdpN(u);return n.length>3&&Object.keys(M).find(k=>cdpN(M[k])===n)||null;}
/* Parte un texto en renglones y celdas. Entiende coma, punto y coma, tabulador o barra; comillas; y el "sep=;" de Excel */
function cdpTabla(txt,sep){
  txt=String(txt).replace(/^\ufeff/,'').replace(/\r\n?/g,'\n');const m=/^sep=(.)\n/i.exec(txt);if(m){sep=m[1];txt=txt.slice(m[0].length);}
  if(!sep){const n={';':0,'\t':0,',':0,'|':0},L=txt.split('\n').filter(l=>l.trim()).slice(0,30);for(const l of L){const q=l.replace(/"(?:[^"]|"")*"/g,'');for(const k in n)if(q.includes(k))n[k]++;}sep=['\t',';','|',','].find(k=>n[k]&&n[k]>=L.length*.5)||Object.keys(n).sort((a,b)=>n[b]-n[a])[0];if(!n[sep])sep=null;}
  const F=[];let f=[],c='',q=false,ln=1,l0=1;const fin=()=>{f.push(c);c='';if(f.some(x=>x.trim()))F.push({ln:l0,c:f.map(x=>x.trim().replace(/^'(?='*\s*[=+\-@＝＋－＠])/,''))});f=[];};
  for(let i=0;i<txt.length&&F.length<9000;i++){const x=txt[i];if(x==='\n')ln++;if(q){if(x==='"'){if(txt[i+1]==='"'){c+='"';i++;}else q=false;}else c+=x;}else if(x==='"'&&sep&&!c.trim())q=true;else if(x===sep)f.push(c),c='';else if(x==='\n'){fin();l0=ln;}else c+=x;}
  fin();return{sep,F};
}
const CDP_CAB={codigo:'cod',id:'cod',club:'club',equipo:'club',nombre:'nom',sigla:'s',siglas:'s',ciudad:'ciudad',estadio:'estadio','color 1':'c1',color1:'c1',color:'c1','color 2':'c2',color2:'c2','color 3':'c3',color3:'c3',camiseta:'e',estilo:'e',jugador:'jug',jugadores:'jug',puesto:'pu',posicion:'pu',pos:'pu',edad:'edad',anos:'edad',nacimiento:'edad',nivel:'lv',media:'lv',techo:'te',potencial:'te',numero:'num',dorsal:'num',camisa:'num',pais:'nac',nacionalidad:'nac',name:'nom',player:'jug',players:'jug',position:'pu',age:'edad',rating:'lv',overall:'lv',ovr:'lv',potential:'te',number:'num',nro:'num',no:'num',team:'club',city:'ciudad',stadium:'estadio',nationality:'nac',country:'nac','nombre del club':'club','nombre del jugador':'jug',valoracion:'lv',demarcacion:'pu'};
// títulos que parten la lista por línea. Cada uno dice entre qué puestos se reparten los de abajo; null es que ya no se sabe
const CDP_ENC=Object.fromEntries([['arqueros arqueras porteros porteras goleros goleras guardametas goleiros goalkeepers',[0]],['defensas defensores defensoras defenders zagueros zagueiros',[1,2,3]],['laterales',[1,3]],['centrales',[2]],['volantes mediocampistas mediocentros centrocampistas medios mediocampo midfielders',[4,5,6]],['extremos punteros',[7,8]],['delanteros delanteras atacantes puntas ataque forwards',[7,8,9]],['titulares suplentes banco plantel jugadores equipo otros reservas juveniles',null]].flatMap(([a,b])=>a.split(' ').map(x=>[x,b])));
const cdpCab=c=>{const m=c.map(x=>CDP_CAB[cdpN(x)]||null),n=m.filter(Boolean).length;return n>=2||c.length===1&&n?m:null;};
/* Un renglón a jugador. m: qué es cada celda, si la lista traía encabezado. Lo que no entiende lo dice en av */
function cdpFila(c,m,av){
  const an=CDP.p.H.anio,o={},qu=t=>av.push(t),nu=[],pu=s=>{const p=String(s).split(/[\/+]| y /).map(x=>CDP_PUM.get(cdpN(x)));return p[0]==null?null:''+p[0]+(p[1]!=null&&p[1]!==p[0]&&p[0]&&p[1]?p[1]:'');};
  const edad=v=>{if(v>=1900)v=an-v;if(v<15||v>45){qu(`la edad ${v} no puede ser (va de 15 a 45)`);return;}o.edad=v;},niv=(k,v)=>{if(v<1||v>99){qu(`el ${k==='lv'?'nivel':'techo'} ${v} no puede ser (va de 1 a 99)`);return;}o[k]=v;};
  // lo que viene con su nombre: "24 años", "nivel 78", "#10"
  const conNom=s=>{const eti=(re,f)=>{const q=re.exec(s);if(q){f(+q[1]);s=(s.slice(0,q.index)+' '+s.slice(q.index+q[0].length)).trim();}};
    eti(/(\d{2,4})\s*a(?:ñ|n)os?\b/i,edad);eti(/\bedad\s*:?\s*(\d{2})/i,edad);eti(/\b(?:nivel|niv|media)\.?\s*:?\s*(\d{1,3})/i,v=>niv('lv',v));eti(/\b(?:techo|pot|potencial)\.?\s*:?\s*(\d{1,3})/i,v=>niv('te',v));eti(/(?:#|\bn[º°]\s*|\bdorsal\s*:?\s*)(\d{1,2})\b/i,v=>o.num=v);return s.trim();};
  const suelta=(x,sin)=>{ // una celda sin saber qué es
    let s=conNom(x);if(!s||/^(c|cap|capit[aá]n)$/i.test(s))return;if(/^\d{1,2}[.,]\d$/.test(s))s=String(Math.round(+s.replace(',','.')));if(/^\d{1,4}$/.test(s)){nu.push(+s);return;}
    const p=pu(s);if(p!=null&&(o.pu==null)&&(o.n||sin||s.length<4||cdpN(s).split(' ').length<4&&!/^[A-Z][a-z]+ [A-Z]/.test(s))){o.pu=p;return;}
    const k=o.n&&cdpNacDe(s);if(k&&!o.nac){o.nac=k;return;}
    if(!o.n){const q=/^(\d{1,2})[\s.)\-]+(\D.*)$/.exec(s);if(q){o.num=+q[1];s=q[2].trim();}o.n=s;return;}
    qu(`no entendí “${cdpTx(s,30)}”`);};
  if(m)c.forEach((x,i)=>{const k=m[i];x=x.trim();if(!x||!k||k==='cod'||k==='club')return;if(k==='jug'||k==='nom')o.n=x;else if(k==='pu'){const p=pu(x);if(p==null)qu(`no conozco el puesto “${cdpTx(x,20)}”`);else o.pu=p;}else if(k==='nac'){const p=cdpNacDe(x);if(!p)qu(`no conozco el país “${cdpTx(x,24)}”`);else o.nac=p;}else if(['edad','lv','te','num'].includes(k)){const v=parseInt(x.replace(/[^\d]*/,''),10);if(!Number.isFinite(v))qu(`“${cdpTx(x,20)}” no es un número`);else if(k==='edad')edad(v);else if(k==='num')o.num=v;else niv(k,v);}});
  else if(c.length>1)c.forEach(x=>suelta(x));
  else{ // todo en un renglón, sin comas: los números de atrás, el puesto pegado a ellos o entre paréntesis, y el resto es el nombre
    let s=c[0].trim();const par=/\(([^)]*)\)/.exec(s);if(par){s=(s.slice(0,par.index)+' '+s.slice(par.index+par[0].length)).trim();par[1].split(/[,;/]/).forEach(x=>suelta(x.trim(),true));}
    s=conNom(s);let q;while((q=/^(.*\S)\s+(\d{1,4})$/.exec(s))){nu.unshift(+q[2]);s=q[1].replace(/[-–,.:]+\s*$/,'').trim();}
    const d=/^#?(\d{1,2})[\s.)\-:º°]+(\D.*)$/.exec(s);if(d){o.num=+d[1];s=d[2].trim();}
    s=s.replace(/\s+[-–—]\s+/g,' | ');if(s.includes('|')){s.split('|').forEach(x=>suelta(x.trim()));}
    else{const W=s.split(/\s+/);for(let k=Math.min(3,W.length-1);k>0&&o.pu==null;k--){const z=W.slice(-k).join(' '),p=CDP_PUM.get(cdpN(z));if(p!=null&&(k>1||z.length>1&&(nu.length||/^[A-Z]{2,3}$/.test(z)||cdpN(z).length>4))){o.pu=''+p;W.length-=k;}}if(o.pu==null&&W.length>2&&/^[A-Z]{2,3}$/.test(W[0])&&CDP_PUM.has(cdpN(W[0])))o.pu=''+CDP_PUM.get(cdpN(W.shift()));o.n=W.join(' ');}
  }
  // los números sueltos van en el orden edad, nivel, techo, número; si no puede ser una edad, es el nivel
  if(nu.length===1&&!o.edad&&(nu[0]>45&&nu[0]<100||nu[0]<15)){if(nu[0]<15)o.num=nu.shift();else niv('lv',nu.shift());}else if(nu.length>1&&!o.edad&&nu[0]>45&&nu[0]<100&&nu[1]>=15&&nu[1]<=45){edad(nu.splice(1,1)[0]);niv('lv',nu.shift());}
  if(nu.length&&o.edad==null)edad(nu.shift());if(nu.length&&o.lv==null)niv('lv',nu.shift());if(nu.length&&o.te==null)niv('te',nu.shift());if(nu.length&&o.num==null)o.num=nu.shift();if(nu.length)qu(`sobran números (${nu.join(', ')})`);
  o.n=cdpTx(o.n,CDP_LIM.jugador);return o;
}
// completa lo que la lista no dijo: si el jugador ya estaba en el club, con lo que tenía; si no, puesto según lo que falta, edad y nivel parecidos a los del club
function cdpArmaPl(t,J){
  const an=CDP.p.H.anio,cu=Array(10).fill(0),cupo=[3,2,4,2,2,4,2,2,2,2];for(const o of J)if(o.pu)cu[+o.pu[0]]++;const r=rng(hash(t.id+t.n+J.length));let i=0;const L=[];
  for(const o0 of J){const v=(t.pl||[]).find(x=>x[0]===o0.n),o=v?{pu:v[10],edad:an-v[4],lv:v[5],te:o0.lv?undefined:v[6],nac:v[3],num:v[1]||undefined,...o0}:o0,pu=o.pu||(()=>{let b=o.en?o.en[0]:0,v=-9;cupo.forEach((q,k)=>{if(o.en&&!o.en.includes(k))return;const x=(q-cu[k])/q+(k?0:cu[0]?0:J.length>10?1:-2);if(x>v){v=x;b=k;}});cu[b]++;return''+b;})(),e=o.edad||19+Math.floor(r()*14),lv=o.lv||cdpEnt(t.lv+(i<11?1.5:-3.5)-(i%11)*.15+r()*2-1,1,99);
    L.push([o.n,o.num!=null&&!L.some(x=>x[1]===o.num)?cdpEnt(o.num,0,99,0):0,PU_L(+pu[0]),o.nac||t.p,an-e,lv,Math.max(lv,o.te||(e<27?Math.min(97,lv+Math.round((27-e)*r()*.9)):lv)),v?v[7]:0,v?v[8]:0,v?v[9]:null,pu]);i++;}
  for(const j of L)if(!j[1]&&!J.some(o=>o.num===0&&o.n===j[0]))j[1]=j[2]==='P'&&!L.some(x=>x[1]===1)?1:numLibre(L);return L;
}
// saca lo que las listas de los chats traen de adorno: negritas, viñetas, y las comas adentro de un paréntesis
const cdpSuave=t=>String(t).replace(/\r\n?/g,'\n').split('\n').map(l=>/"/.test(l)?l:l.replace(/\*+([^*]+)\*+/g,'$1').replace(/^\s*[-*•·–▪►✓]+\s+/,'').replace(/\(([^)]*[,;][^)]*)\)/g,(m,x)=>', '+x+', ').replace(/(?:,\s*)+$/,'')).join('\n');
/* Mira una lista de jugadores sin cambiar nada: {jug:[…], avisos:[{ln, tx, que}]}. Con cdpPega se pone: modo 'cambia' (saca a los de antes) o 'suma' */
function cdpPegaVe(id,txt){
  const t=cdpT(id);if(!t)return cdpMal('Ese club no está.');const{F:F0}=cdpTabla(txt),avisos=[],J=[],F=F0.length&&cdpCab(F0[0].c)?F0:cdpTabla(cdpSuave(txt)).F;let m=null,F2=F,enc=null;if(F.length&&(m=cdpCab(F[0].c)))F2=F.slice(1);if(m&&!m.includes('jug')&&!m.includes('nom'))m=null;let sP=0,sN=0;
  if(!m)F2=F.flatMap(f=>{const h=/^([\p{L} ]{3,}?)\s*(:|$)\s*(.*)$/u.exec(f.c[0]),q=h&&cdpN(h[1]),otras=f.c.slice(1).filter(Boolean),es=h&&(q in CDP_ENC&&(h[2]===':'||!otras.length)||q.length>3&&CDP_PUM.has(q)&&(h[2]===':'||!otras.length));if(!es)return[f];
    const t={ln:f.ln,enc:q in CDP_ENC?CDP_ENC[q]:[CDP_PUM.get(q)]},R=[h[3],...otras].filter(Boolean);if(!R.length)return[t];if(R.slice(1).some(x=>/^\d/.test(x)))return[t,{ln:f.ln,c:R}];return[t,...R.flatMap(x=>x.split(/\s+y\s+/)).filter(x=>x.trim()).map(x=>({ln:f.ln,c:[x.trim()]}))];});
  for(const f of F2){if('enc'in f){enc=f.enc;continue;}let c=f.c,k=m;if(c.length===1){const z=[';','\t','|',','].find(z=>c[0].includes(z));if(z)c=c[0].split(z).map(x=>x.trim());if(m&&m.length>1&&c.length<2||z&&c.length!==(m||c).length)k=null;}
    const av=[],o=cdpFila(c,k,av),tx=cdpTx(f.c.join(', '),50);if(!o.n||!/[^\d\s.,\-]/.test(o.n)){avisos.push({ln:f.ln,tx,que:'no encontré el nombre, este renglón no entra'});continue;}if(J.some(x=>cdpN(x.n)===cdpN(o.n)&&(x.edad||0)===(o.edad||0))){avisos.push({ln:f.ln,tx,que:'está repetido, entra una sola vez'});continue;}if(J.length>=CDP_LIM.plantel){avisos.push({ln:f.ln,tx,que:`en un plantel entran hasta ${CDP_LIM.plantel}, este queda afuera`});continue;}if(!o.pu&&enc)o.en=enc;if(!o.pu&&!enc)sP++;if(!o.lv)sN++;J.push(o);for(const q of av)avisos.push({ln:f.ln,tx,que:q});}
  if(!J.length)return cdpMal('No encontré ningún jugador. Poné uno por renglón: nombre, puesto, edad, nivel.');if(sP)avisos.push({ln:0,tx:'',que:sP===1?'Uno no dice el puesto: le puse el que hacía falta':`${sP} no dicen el puesto: les puse los que hacían falta`});if(sN)avisos.push({ln:0,tx:'',que:sN===1?'Uno no dice el nivel: le puse uno parecido al del club':`${sN} no dicen el nivel: les puse uno parecido al del club`});
  return cdpOk({id,jug:cdpArmaPl(t,J),avisos});
}
function cdpPega(id,v,modo='cambia'){if(typeof v==='string')v=cdpPegaVe(id,v);if(v.mal)return v;if(modo==='suma')cdpPlantel(id);return cdpHace('Pegar jugadores',()=>{const t=cdpT(id);let L=v.jug.map(j=>j.slice());if(modo==='suma'){const A=t.pl;L=L.filter(j=>!cdpYaEsta(A,j,-1));const T=A.slice();for(const j of L){if(T.length>=CDP_LIM.plantel)break;j[1]=numLibre(T,j[1]);T.push(j);}L=T;}cdpPl(t,L);return cdpOk({n:v.jug.length,avisos:v.avisos});});}
// una lista de nombres, uno por renglón (o separados por comas en uno solo). Saca viñetas y numeración
function cdpNombres(txt){let L=String(txt).replace(/\r/g,'').split('\n').map(s=>s.trim()).filter(Boolean);if(L.length===1&&/[,;\t]/.test(L[0]))L=L[0].split(/[,;\t]/).map(s=>s.trim()).filter(Boolean);const seg=L.length>1&&L.every((s,i)=>new RegExp('^'+(i+1)+'\\b').test(s));return L.map(s=>cdpTx((seg?s.replace(/^\d+[\s.)\-:º°]*/,''):s.replace(/^(?:[-*•·–]+\s*|\(?\d{1,2}[.)º°]\s+)/,'')).split(/[\t;]/)[0],CDP_LIM.club)).filter(Boolean);}
function cdpRenombraVe(liga,txt){
  const l=cdpC(liga);if(!l||!l.teams)return cdpMal('Elegí una liga.');const N=cdpNombres(txt);if(!N.length)return cdpMal('La lista está vacía. Escribí un nombre por renglón.');const vi=new Map(),avisos=[];N.forEach((n,i)=>{const k=cdpN(n)||n;if(vi.has(k))avisos.push({ln:i+1,tx:n,que:`está repetido (también en el lugar ${vi.get(k)})`});else vi.set(k,i+1);if([...n].length>CDP_LIM.largo)avisos.push({ln:i+1,tx:n,que:'es largo: en algunas pantallas se puede ver cortado'});});
  if(N.length<l.teams.length)avisos.push({ln:0,tx:'',que:`Hay ${N.length} nombres para ${l.teams.length} clubes: los demás quedan como están`});if(N.length>l.teams.length)avisos.push({ln:0,tx:'',que:`Sobran ${N.length-l.teams.length} nombres: la liga tiene ${l.teams.length} clubes`});
  return cdpOk({liga,pares:l.teams.slice(0,N.length).map((id,i)=>[id,cdpT(id).n,N[i]]),sobran:N.slice(l.teams.length),avisos});}
// agranda:true suma los clubes que sobran en la lista
function cdpRenombra(liga,v,agranda){if(typeof v==='string')v=cdpRenombraVe(liga,v);if(v.mal)return v;return cdpHace('Cambiar nombres',()=>{for(const[id,,n]of v.pares){const t=cdpT(id);if(t&&t.n!==n){cdpPE(t,'n',n);}}for(const[id,a,n]of v.pares)if(a!==n)cdpPE(cdpT(id),'s',cdpSigla(n,cdpT(id).p,id));if(agranda&&v.sobran.length){for(const n of v.sobran){const r=cdpClubMas(liga,{n},true);if(r.mal)return r;}cdpAjusta(cdpC(liga));}return cdpOk({n:v.pares.length+(agranda?v.sobran.length:0),avisos:v.avisos});});}

/* ---- planillas ----  para Excel en español: punto y coma, con la marca que hace que se vean bien las tildes. Una celda que empieza con = + - @ sería una fórmula: va con ' adelante */
const cdpCelda=v=>{let s=String(v??'').replace(/[\r\n\t]+/g,' ');if(/^[\s']*[=+\-@＝＋－＠]/.test(s))s="'"+s;return/[";,']|^\s|\s$/.test(s)?'"'+s.replace(/"/g,'""')+'"':s;};
const cdpCsvTx=(F,sep)=>'\ufeff'+F.map(f=>f.map(cdpCelda).join(sep)).join('\r\n')+'\r\n',cdpEstN=k=>(CDP_EST.find(e=>e.k===k)||CDP_EST[0]).n;
function cdpCsv(que,liga,sep=';'){
  const l=cdpC(liga),T=l.teams.map(cdpT).filter(Boolean);if(que==='clubes')return cdpCsvTx([['Codigo','Club','Sigla','Ciudad','Estadio','Color 1','Color 2','Color 3','Camiseta','Nivel'],...T.map(t=>{const I=t.info||{},[a,b]=colores({p:'~',n:t.n,c1:t.c1,c2:t.c2}),[e,c]=(t.k||'l').split(':');return[t.id,t.n,t.s||'',I.ciudad||'',I.estadio||'',t.c1?a:'',t.c1?b:'',c?'#'+c:'',cdpEstN(e),t.lv];})],sep);
  return cdpCsvTx([['Club','Jugador','Puesto','Edad','Nivel','Techo','Numero','Pais'],...T.flatMap(t=>cdpPlantel(t.id).map(j=>[t.n,j[0],[...j[10]].map(c=>PUS[+c][0]).join('/'),cdpEdad(j),j[5],j[6],j[1]||'',cdpNacN(j[3])]))],sep);
}
const cdpNacN=k=>CDP.p.H.paises[k]||(typeof mmPs==='function'&&mmPs()[k])||(PAISES[k]&&k!=='OTR'&&k!=='INT'?PAISES[k]:k==='OTR'?'':k),cdpCsvArchivo=(que,liga)=>({blob:new Blob([cdpCsv(que,liga)],{type:'text/csv;charset=utf-8'}),nombre:nombreArchivo(cdpC(liga).name).slice(0,40)+'-'+que+'.csv'});
// lee un archivo de texto venga como venga (Excel viejo no usa el mismo alfabeto que el teléfono)
async function cdpLeeTexto(f){if(f.size>CDP_LIM.csv)throw new Error('Esa planilla es demasiado grande.');const b=new Uint8Array(await f.arrayBuffer());if(b[0]===0x50&&b[1]===0x4b||b[0]===0xd0&&b[1]===0xcf)throw new Error('Ese archivo es un Excel. Abrilo y guardalo como CSV (Archivo, Guardar como, CSV).');if(b[0]===0xff&&b[1]===0xfe)return new TextDecoder('utf-16le').decode(b);try{return new TextDecoder('utf-8',{fatal:true}).decode(b);}catch(e){return new TextDecoder('windows-1252').decode(b);}}
/* Mira una planilla (de clubes o de jugadores: se da cuenta por el encabezado) y dice qué va a cambiar. Con cdpCsvPone se aplica, y es un solo paso para deshacer */
function cdpCsvVe(txt,liga){
  const l=cdpC(liga);if(!l||!l.teams)return cdpMal('Elegí una liga.');const{F}=cdpTabla(txt),m=F.length?cdpCab(F[0].c):null,avisos=[];if(!m)return cdpMal('La planilla necesita un primer renglón con los títulos: Club, Nivel, Ciudad… o Club, Jugador, Puesto, Edad, Nivel.');const ju=m.includes('jug'),iC=m.indexOf('club')>=0?m.indexOf('club'):ju?-1:m.indexOf('nom'),iK=m.indexOf('cod'),R=F.slice(1);if(iC<0)return cdpMal('A la planilla le falta la columna Club.');if(!R.length)return cdpMal('La planilla no tiene renglones.');
  const por=new Map();for(const i of l.teams)por.set(cdpN(cdpT(i).n),i);
  if(ju){const G=new Map(),no=new Set();for(const f of R){const n=f.c[iC]||'',id=por.get(cdpN(n));if(!id){if(!no.has(n)){no.add(n);avisos.push({ln:f.ln,tx:cdpTx(n,40),que:'ese club no está en la liga, sus jugadores no entran'});}continue;}const av=[],o=cdpFila(f.c,m,av);if(!o.n){avisos.push({ln:f.ln,tx:cdpTx(n,40),que:'falta el nombre del jugador, no entra'});continue;}const L=G.get(id)||[];if(L.length>=CDP_LIM.plantel){if(L.length===CDP_LIM.plantel&&!L.lleno){L.lleno=1;avisos.push({ln:f.ln,tx:cdpTx(n,40),que:`tiene más de ${CDP_LIM.plantel} jugadores, los demás no entran`});}continue;}if(L.some(x=>x.n===o.n&&x.edad===o.edad)){avisos.push({ln:f.ln,tx:o.n,que:'está repetido, entra una sola vez'});continue;}L.push(o);G.set(id,L);for(const q of av)avisos.push({ln:f.ln,tx:o.n,que:q});}
    if(!G.size)return cdpMal('Ningún club de la planilla está en esta liga. Cargá primero la planilla de clubes.');return cdpOk({tipo:'jugadores',liga,porClub:[...G].map(([id,J])=>[id,cdpArmaPl(cdpT(id),J)]),cambian:G.size,nuevos:0,jugadores:[...G.values()].reduce((s,x)=>s+x.length,0),avisos});}
  let hay=0;const X=R.map(f=>{const k=iK>=0?f.c[iK]:'',n=cdpTx(f.c[iC],CDP_LIM.club);let id=k&&l.teams.includes(k)?k:por.get(cdpN(n))||null;if(id)hay++;return{f,id,n};}),ya=new Set();if(!hay&&X.length===l.teams.length)X.forEach((x,i)=>x.id=l.teams[i]);
  const filas=[];for(const{f,id:i0,n}of X){let id=i0;if(!n){avisos.push({ln:f.ln,tx:'',que:'falta el nombre del club, no entra'});continue;}if(id&&ya.has(id)){avisos.push({ln:f.ln,tx:n,que:'está repetido, no entra'});continue;}if(id)ya.add(id);const c={n};
    f.c.forEach((v,i)=>{const k=m[i];if(!v||!k||k==='cod'||i===iC)return;if(k==='c1'||k==='c2'||k==='c3'){const h=cdpColor(v);if(h)c[k]=h;else avisos.push({ln:f.ln,tx:n,que:`no conozco el color “${cdpTx(v,20)}”`});}else if(k==='e'){const e=CDP_EST.find(e=>cdpN(e.n)===cdpN(v))||CDP_EST.find(e=>e.k===v);if(e)c.e=e.k;else avisos.push({ln:f.ln,tx:n,que:`no conozco la camiseta “${cdpTx(v,20)}”`});}else if(k==='lv'){const q=parseInt(v,10);if(q>=1&&q<=99)c.lv=q;else avisos.push({ln:f.ln,tx:n,que:`el nivel “${cdpTx(v,10)}” no va (es de 1 a 99)`});}else if(k==='s'){const s=cdpN(v).replace(/ /g,'').toUpperCase();if(s.length===3)c.s=s;else avisos.push({ln:f.ln,tx:n,que:`la sigla “${cdpTx(v,10)}” no tiene tres letras`});}else if(k==='ciudad'||k==='estadio')c[k]=v;});filas.push({id,c});}
  const nu=filas.filter(f=>!f.id).length;if(l.teams.length+nu>CDP_LIM.liga)return cdpMal(`En una liga entran hasta ${CDP_LIM.liga} clubes.`);if(!filas.length)return cdpMal('Ningún renglón se pudo usar.');return cdpOk({tipo:'clubes',liga,filas,cambian:filas.length-nu,nuevos:nu,avisos,faltan:l.teams.filter(i=>!ya.has(i)).length});
}
// solo:true deja en la liga nada más que los clubes de la planilla
function cdpCsvPone(v,solo){if(v.mal)return v;return cdpHace('Cargar planilla',()=>{const l=cdpC(v.liga);if(v.tipo==='jugadores'){for(const[id,L]of v.porClub)cdpPl(cdpT(id),L);return cdpOk({n:v.jugadores});}const q=new Set();for(const f of v.filas){let id=f.id;if(!id){const r=cdpClubMas(v.liga,{n:f.c.n},true);if(r.mal)return r;id=r.id;}const r=cdpClub(id,f.c);if(r&&r.mal)return r;q.add(id);}if(solo)for(const i of l.teams.slice())if(!q.has(i))cdpClubSaca(i,true);cdpAjusta(l);return cdpOk({n:v.filas.length});});}

/* ---- completar el resto ----  a los planteles a medio hacer les suma inventados en los puestos que faltan, y a los clubes, sigla, colores y camiseta.
   Los clubes sin ningún jugador quedan así: el juego les inventa el plantel solo y el archivo pesa mucho menos. Con fijar:true también se escriben. donde: {club}, {liga} o nada */
async function cdpCompleta(donde={},fijar,av){
  const P=CDP.p;if(!P)return cdpMal('No hay ningún paquete abierto.');const T=(donde.club?[donde.club]:donde.liga?cdpC(donde.liga).teams:P.H.oe).map(cdpT).filter(Boolean),min={P:3,D:8,M:8,A:6},H=[];let nj=0,nc=0;
  await cdpDeA(T,t=>{const c={};if(!t.pl){if(fijar){c.pl=cdpInventa(t);nj+=c.pl.length;}}else{const L=t.pl.slice(),I=t.pl.length<CDP_LIM.plantel?cdpInventa({...t,pl:null}):[];for(const p in min){const f=min[p]-L.filter(j=>j[2]===p).length;if(f>0)for(const j of I.filter(j=>j[2]===p).slice(-f)){if(L.length>=CDP_LIM.plantel||cdpYaEsta(L,j,-1))continue;j[1]=numLibre(L,j[1]);L.push(j);nj++;}}if(L.length>t.pl.length)c.pl=L;}
    if(!t.c1){const a=cdpAl(TINTAS);let b=a;while(b===a)b=cdpAl(TINTAS);c.c1=a;c.c2=b;}else if(!t.c2)c.c2=t.c1;if(!t.k)c.k='l';if(!t.s)c.s=1;if(Object.keys(c).length){H.push([t.id,c]);nc++;}},av);
  if(CDP.p!==P)return cdpMal('Se cerró el paquete.');const r=cdpHace('Completar el resto',()=>{const ya={};for(const t of P.E.values())if(t.s)(ya[t.p]=ya[t.p]||new Set()).add(t.s);for(const[id,c]of H){const t=cdpT(id);if(!t)continue;for(const k in c)if(k==='s')cdpPE(t,'s',cdpSigla(t.n,t.p,id));else cdpPE(t,k,c[k]);if(c.pl)cdpPE(t,'lv',cdpNivelPl(c.pl));}});await cdpEspera();return r&&r.mal?r:cdpOk({clubes:nc,jugadores:nj});
}

/* "Completar con inventados" de la pantalla: nombres nuevos y niveles al azar para una liga entera. x.nombres:false o x.niveles:false dejan esa parte como está;
   x.solo:[ids] toca nada más que esos clubes. El plantel que ya tenía cambia de nivel con el club */
function cdpAzar(liga,x={}){return cdpHace('Inventar clubes',()=>{
  const l=cdpC(liga);if(!l||!l.teams)return cdpMal('Elegí una liga.');const T=(x.solo||l.teams).map(cdpT).filter(Boolean),m=T.reduce((s,t)=>s+t.lv,0)/Math.max(1,T.length);
  for(const t of T){const c={};if(x.nombres!==false){c.n=cdpNomClub(t.p);c.s=cdpSigla(c.n,t.p,t.id);c.ciudad='';c.estadio='';c.apodo='';}if(x.niveles!==false)c.lv=cdpEnt(m+(Math.random()+Math.random()-1)*16,20,94);const r=cdpClub(t.id,c);if(r&&r.mal)return r;}return cdpOk({n:T.length});});}

/* ---- para dibujar ----  los datos ya masticados de cada pantalla. No cambian nada (salvo que mirar un club le deja escrito el plantel) */
const CDP_EST1=['l','r','x','h','a','m'],CDP_LIN={P:'ARQ',D:'DEF',M:'MED',A:'DEL'};
// arriba en todas: nombre, si está guardado, y si se puede deshacer
const cdpEstado=()=>{const P=CDP.p;return P&&{id:P.id,nombre:P.H.nombre,guardado:CDP.falla||(CDP.pend.size?'Guardando':'Guardado'),falla:!!CDP.falla,deshacer:P.un.length?P.un[P.un.length-1].n||'el último cambio':'',rehacer:P.re.length?P.re[P.re.length-1].n:''};};
const cdpFilaClub=t=>({id:t.id,n:t.n,s:t.s||'',lv:t.lv,kit:cdpKit(t),escudo:t.escudo||null,c1:t.c1||null,c2:t.c2||null,plantel:(t.pl||[]).length});
// solapa Clubes: los dos selectores y la lista, del mejor al peor. Lo que no se pide (o ya no está) sale del primero que haya
function cdpVerClubes(p,liga){
  const P=CDP.p,L=cdpLigas(),con=new Set([...L.map(l=>l.p),...cdpClubes().map(t=>t.p)]),paises=Object.entries(P.H.paises).filter(([k])=>con.has(k)),l0=liga&&cdpC(liga);if(!con.has(p))p=l0?l0.p:(L[0]||{}).p||(paises[0]||[])[0];
  const ls=L.filter(l=>l.p===p).sort((a,b)=>a.tier-b.tier),en=new Set(L.flatMap(l=>l.teams)),su=cdpClubes().filter(t=>t.p===p&&!en.has(t.id)),ligas=[...ls.map(l=>[l.id,l.name]),...(su.length?[['','Sin liga']]:[])],l=ls.find(x=>x.id===liga)||(liga===''&&su.length?null:ls[0]||null);
  return{pais:p,paises,liga:l?l.id:'',ligas,clubes:(l?l.teams.map(cdpT).filter(Boolean):su).slice().sort((a,b)=>b.lv-a.lv).map(cdpFilaClub)};}
// solapa Torneos: de un país, o de todos sin p. Las copas entre países van en 'INT'
function cdpVerTorneos(p){const P=CDP.p,q=c=>!p||c.p===p;return{paises:[...Object.entries(P.H.paises),['INT','Entre países']].filter(([k])=>[...P.C.values()].some(c=>c.p===k)),ligas:cdpLigas().filter(q).sort((a,b)=>a.tier-b.tier).map(l=>{const m=MODELOS.find(x=>x[0]===modeloDe(l)),b=l.baja&&cdpC(l.baja.a);return{id:l.id,n:l.name,p:l.p,tier:l.tier,clubes:l.teams.length,formato:m?m[1]:'Formato propio',modelo:modeloDe(l),baja:b?{a:b.id,n:b.name,bajan:l.baja.n,suben:l.baja.up??l.baja.n}:null};}),
  copas:cdpCopas().filter(q).map(c=>({id:c.id,n:c.name,p:c.p,clubes:cdpCuantos(c),formato:c.etapas?'Por etapas':{eliminacion:'Eliminación directa',grupos:'Grupos y llaves',todos:'Solo grupos'}[c.formato],para:c.efecto?`Lugares en ${(cdpC(c.efecto.arriba)||{}).name}`:'Título'}))};}
const cdpVerClasicos=()=>CDP.p.H.clasicos.filter(k=>cdpT(k[0])&&cdpT(k[1])).map(([a,b,n])=>({n,a:cdpFilaClub(cdpT(a)),b:cdpFilaClub(cdpT(b))}));
const cdpVerDatos=()=>{const P=CDP.p,H=P.H;return{nombre:H.nombre,autor:H.autor||'',descripcion:H.descripcion||'',max:{nombre:CDP_LIM.nombre,autor:CDP_LIM.autor,descripcion:CDP_LIM.desc},paises:Object.entries(H.paises),clubes:P.E.size,torneos:P.C.size,jugadores:cdpClubes().reduce((s,t)=>s+(t.pl||[]).length,0),peso:cdpPeso(),acepto:cdpAcepto(),reglas:CDP_REGLAS.t};};
/* la pantalla Editar club. estilos: los seis de siempre primero, cada uno con su camiseta ya pintada para kitCam(). jugadores: arqueros, defensas, volantes y
   delanteros, del mejor al peor; i es el lugar que piden cdpJug y cdpJugSaca */
function cdpVerClub(id){
  const t=cdpT(id);if(!t)return null;const pl=cdpPlantel(id),I=t.info||{},k=cdpKit(t),l=cdpLigaDe(id),hx=c=>'#'+figHex(c);
  return{id,n:t.n,s:t.s||'',ciudad:I.ciudad||'',estadio:I.estadio||'',apodo:I.apodo||'',p:t.p,liga:l?{id:l.id,n:l.name}:null,lv:t.lv,c1:hx(k.a),c2:hx(k.b),c3:hx(k.c),tres:'twijn'.includes(k.e),estilo:k.e,kit:k,escudo:t.escudo||null,
    estilos:[...CDP_EST1,...CDP_EST.map(e=>e.k).filter(e=>!CDP_EST1.includes(e))].map(e=>({k:e,n:cdpEstN(e),kit:cdpKit({...t,k:e+((t.k||'').split(':')[1]?':'+t.k.split(':')[1]:'')})})),
    jugadores:pl.map((j,i)=>{const c=+j[10][0],w=j[0].split(' ');return{i,num:j[1]||'',n:j[0],corto:w.length>1?w[0][0]+'. '+apellidoJ(j[0],j[3]):j[0],pu:j[10],puesto:PUS[c][0],puestoN:PUS[c][1],lin:CDP_LIN[j[2]],l:j[2],lv:j[5],te:j[6],edad:cdpEdad(j),nac:j[3],nacN:cdpNacN(j[3])};}).sort((a,b)=>'PDMA'.indexOf(a.l)-'PDMA'.indexOf(b.l)||b.lv-a.lv),
    max:{n:CDP_LIM.club,s:3,ciudad:CDP_LIM.ciudad,estadio:CDP_LIM.estadio}};}

/* ---- control ----  lista de cosas para arreglar: {g:'mal' (no se puede jugar así) u 'ojo', t: texto, n: cuántos, a:{t:'datos|pais|liga|copa|club|jugador|clasico', id, campo, i}}. Lo repetido va una sola vez, con el primero */
const cdpPriv=s=>{s=String(s||'').replace(/\b(19|20)\d\d\b/g,'');return/[\w.+-]+@[\w-]+\.\w{2,}/.test(s)?'un mail':/https?:|www\.|\.(com|net|org)\b/i.test(s)?'un link':/(?:\d[\s.\-]?){8,}/.test(s)?'un teléfono':/(^|\s)@\w{3,}/.test(s)?'un usuario de una red':'';};
// cuánto va a pesar el archivo ya comprimido, más o menos
function cdpPesoArch(P){let n=700;for(const t of P.E.values())n+=55+(t.escudo||'').length*.77+(t.pl||[]).length*13.4;for(const c of P.C.values())n+=60+(c.teams||[]).length*2;return Math.round(n);}
function cdpPeso(){let n=3000;for(const t of CDP.p.E.values())n+=180+(t.escudo||'').length+(t.pl||[]).length*62;for(const c of CDP.p.C.values())n+=300+(c.teams||[]).length*7+(c.etapas||[]).length*90;return n;}
async function cdpRevisa(av){
  const P=CDP.p;if(!P)return[];const M=new Map(),H=P.H,di=(k,g,t,a,ts)=>{const x=M.get(k);if(x){x.n++;if(ts)x.t=ts(x.n);}else M.set(k,{g,t,n:1,a});},ligs=cdpLigas(),en=new Map(),nm=new Map(),sg=new Map();
  if(!H.nombre)di('nom','mal','Falta el nombre del paquete',{t:'datos',campo:'nombre'});else if(H.nombre==='Mi paquete')di('nom','ojo','El paquete se llama “Mi paquete”: ponele un nombre que se reconozca',{t:'datos',campo:'nombre'});if(!H.autor)di('aut','ojo','Falta quién lo hizo. Poné un apodo, no tu nombre completo',{t:'datos',campo:'autor'});if(!H.descripcion)di('des','ojo','Falta una descripción corta',{t:'datos',campo:'descripcion'});
  for(const k of['nombre','autor','descripcion']){const q=cdpPriv(H[k]);if(q)di('pr'+k,'mal',`En ${k==='nombre'?'el nombre':k==='autor'?'el autor':'la descripción'} parece haber ${q}. Sacalo: el archivo lo puede ver cualquiera`,{t:'datos',campo:k});}
  for(const k in H.paises)if(!H.paises[k])di('pa','mal','Hay un país sin nombre',{t:'pais',id:k},n=>`Hay ${n} países sin nombre`);if(!ligs.length)di('li','mal','El paquete necesita al menos una liga',{t:'liga'});
  for(const l of ligs){const a={t:'liga',id:l.id},n=l.teams.length;if(!l.name)di('ln','mal','Hay una liga sin nombre',{...a,campo:'name'});if(n<2)di('l2'+l.id,'mal',`${l.name}: ${n?'tiene un solo club':'no tiene clubes'}`,{...a,campo:'teams'});else if(l.etapas)for(const e of revisarEtapas(l))di('le'+l.id,'mal',`${l.name}: ${e}`,{...a,campo:'etapas'});
    for(const i of l.teams){if(en.has(i))di('dos','mal',`${(cdpT(i)||{}).n} está en dos ligas`,{t:'club',id:i},n=>`${n} clubes están en dos ligas`);en.set(i,l.id);if(!P.E.has(i))di('fan','mal',`${l.name}: nombra un club que ya no está`,a);}
    if(l.baja){const u=P.C.get(l.baja.a);if(!u)di('lb'+l.id,'mal',`${l.name}: bajan a una liga que no está`,{...a,campo:'baja'});else{const pr=cdpCopas().some(c=>c.efecto&&(c.efecto.arriba===l.id||c.efecto.abajo===l.id));if(!pr&&l.baja.n!==(l.baja.up??l.baja.n))di('lu'+l.id,'ojo',`${l.name}: bajan ${l.baja.n} y suben ${l.baja.up}. La liga va a cambiar de tamaño todos los años`,{...a,campo:'baja'});if(l.baja.n>=n)di('lt'+l.id,'mal',`${l.name}: bajan más clubes de los que hay`,{...a,campo:'baja'});}}
    const q=n?l.teams.map(i=>(cdpT(i)||{lv:0}).lv):[0];if(n>3&&Math.max(...q)-Math.min(...q)>55)di('lv'+l.id,'ojo',`${l.name}: hay clubes con niveles demasiado distintos. Con más de 55 de diferencia, siempre ganan los mismos`,{...a,campo:'nivel'});}
  for(const c of cdpCopas()){const a={t:'copa',id:c.id},n=cdpCuantos(c);if(!c.name)di('cn','mal','Hay una copa sin nombre',{...a,campo:'name'});if(n<2)di('c2'+c.id,'mal',`${c.name}: no la juega nadie. Elegí de qué ligas salen los clubes`,{...a,campo:'fuentes'});else if(c.formato==='grupos'&&!c.etapas&&n<4)di('cg'+c.id,'ojo',`${c.name}: son ${n} clubes, muy pocos para hacer grupos`,{...a,campo:'formato'});}
  await cdpDeA([...P.E.values()],t=>{
    const a={t:'club',id:t.id};if(!t.n)di('en','mal','Hay un club sin nombre',{...a,campo:'n'},n=>`Hay ${n} clubes sin nombre`);const k=t.p+cdpN(t.n);if(nm.has(k)&&!t.filial)di('er','ojo',`Hay dos clubes que se llaman ${t.n}`,{...a,campo:'n'},n=>`Hay ${n} clubes con el nombre repetido`);nm.set(k,1);if([...t.n].length>CDP_LIM.largo)di('el','ojo',`${t.n}: el nombre es largo y se puede ver cortado`,{...a,campo:'n'},n=>`${n} clubes tienen un nombre largo que se puede ver cortado`);
    if(t.s){const s=en.get(t.id)+t.s;if(en.has(t.id)&&sg.has(s))di('es','ojo',`${t.n} tiene la misma sigla que otro club de su liga (${t.s})`,{...a,campo:'s'},n=>`${n} clubes tienen la sigla repetida en su liga`);sg.set(s,1);}if(t.c1&&t.c1===t.c2&&(t.k||'l')[0]!=='l')di('ec','ojo',`${t.n}: los dos colores son iguales, el dibujo de la camiseta no se ve`,{...a,campo:'c2'},n=>`${n} clubes tienen los dos colores iguales`);
    if(!P.H.paises[t.p])di('ep','mal',`${t.n}: su país no está en el paquete`,{...a,campo:'p'},n=>`${n} clubes son de un país que no está`);const pr=cdpPriv(t.n)||t.info&&(cdpPriv(t.info.ciudad)||cdpPriv(t.info.estadio));if(pr)di('ev','mal',`${t.n}: parece haber ${pr}`,a);
    if(t.pl){const L=t.pl,q=new Set(),nu=new Set();if(!L.some(j=>j[2]==='P'))di('jp','mal',`${t.n} no tiene arquero`,{...a,campo:'pl'},n=>`${n} clubes no tienen arquero`);else if(L.length<18)di('jn','ojo',`${t.n} tiene ${L.length} jugadores: con “Completar el resto” se llena con inventados`,{...a,campo:'pl'},n=>`${n} clubes tienen menos de 18 jugadores: con “Completar el resto” se llenan con inventados`);
      L.forEach((j,i)=>{const k=j[0]+'|'+j[4];if(q.has(k))di('jr','mal',`${j[0]} está dos veces en ${t.n}`,{t:'jugador',id:t.id,i},n=>`Hay ${n} jugadores repetidos adentro de un mismo club`);q.add(k);if(j[1]&&nu.has(j[1]))di('jd','ojo',`${t.n} tiene dos jugadores con el número ${j[1]}`,{t:'jugador',id:t.id,i,campo:'num'},n=>`${n} jugadores tienen el número repetido en su club`);nu.add(j[1]);if(/\d{6}|@/.test(j[0])&&cdpPriv(j[0]))di('jv','mal',`${t.n}: en el nombre de un jugador parece haber ${cdpPriv(j[0])}`,{t:'jugador',id:t.id,i});});}
  },av);
  for(const k of H.clasicos)if(!P.E.has(k[0])||!P.E.has(k[1]))di('cl','mal','Hay un clásico con un club que ya no está',{t:'clasico'});const w=cdpPeso();if(w>SEG_MAX)di('pe','mal','El paquete es demasiado pesado para el juego. Sacá escudos o clubes',{t:'datos',campo:'peso'});else if(w>1.6e7)di('pe','ojo',`El paquete pesa unos ${Math.round(w/1e6)} MB: a los que tengan poco internet les va a costar bajarlo`,{t:'datos',campo:'peso'});
  const R=[...M.values()].sort((a,b)=>(a.g==='ojo')-(b.g==='ojo'));if(!R.some(x=>x.g==='mal'))for(const t of validarPack({...cdpCabeza(),equipos:[...P.E.values()],competiciones:[...P.C.values()],clasicos:H.clasicos}))R.unshift({g:'mal',t,n:1,a:null});return R;
}
/* Prueba: juega una fecha de una liga del paquete, sin tocar la partida. Arma un paquete chiquito con esa liga sola y le presta el juego por un instante */
function cdpPrueba(id){
  const l=cdpC(id||(cdpLigas()[0]||{}).id);if(!l||l.teams.length<2)return cdpMal('La liga necesita al menos dos clubes.');const ids=new Set(l.teams),t0=cdpPack(ids),pk={...t0,paises:{...CDP.p.H.paises},competiciones:[{...clone(l),baja:null}],clasicos:t0.clasicos,campeones:undefined,previas:undefined},er=validarPack(pk);if(er.length)return cdpMal(er.join(' '));
  const S0=S,E0=ESC_NUEVOS,C0=typeof CU_HOY!=='undefined'?CU_HOY:null;try{for(const t of pk.equipos)delete t.escudo;S=estadoDesdePack(pk);PLANT.clear();CLAS_DE=null;armarTemporada();S.se.total++;S.miPais=l.p;const L=S.se.ligas[l.id];let f=0;while(f<L.rounds.length&&!(L.rounds[f]||[]).length)f++;jugarFecha();
    const nj=(t,x)=>{const j=S.jug[t][plantel(t,S.se.year)[x[0]].j];return[j[0],x[1]];};return cdpOk({liga:l.name,partidos:jugadosDe(l.id).map(([c,a,b,ga,gb,fe])=>{const g=goles(l.id,c,a,b,ga,gb,fe);return{a,b,ga,gb,na:S.teams[a].n,nb:S.teams[b].n,goles:[g[0].map(x=>nj(a,x)),g[1].map(x=>nj(b,x))],clasico:clasicoNombre(a,b)};}),tabla:posiciones(l.id).map(r=>[r.id,S.teams[r.id].n,r.pts,r.pj,r.gf-r.gc])});
  }catch(e){return cdpMal('No se pudo jugar la prueba con esta liga.');}finally{S=S0;ESC_NUEVOS=E0;if(typeof CU_HOY!=='undefined')CU_HOY=C0;PLANT.clear();CLAS_DE=null;usarPaises(S0?S0.paises:{});}
}
// empieza una partida nueva con el paquete, sin pisar la que está abierta
async function cdpJugar(){
  const pk=cdpPack(),er=validarPack(pk);if(er.length)return cdpMal(er.join(' '));await cdpEspera();if(!S.sinElegir){if(PT.l.length>=ptLugares())return cdpMal('No te queda lugar para otra partida. Borrá alguna desde Mis partidas.');const g=S.gid||'p1';await ptNueva();if((S.gid||'p1')===g)return cdpMal('No se pudo guardar la partida actual, así que no empecé una nueva.');}
  const e=aplicarPack(pk);if(e.length)return cdpMal(e.join(' '));bvTermina();return cdpOk();
}

/* ---- el paquete y compartir ----  se arma de cero con lo que tiene cada ficha: no lleva nada del teléfono, del perfil ni de las partidas */
const cdpEq=t=>{const e={id:t.id,n:t.n,p:t.p,lv:t.lv,c1:t.c1||null,c2:t.c2||null};for(const k of['k','s','escudo','loc','filial','info','pl'])if(t[k]!=null)e[k]=t[k];return e;};
function cdpCabeza(){const H=CDP.p.H,o={formato:'master-futbol-pack',version:1,nombre:H.nombre,autor:H.autor||'',descripcion:H.descripcion||'',anio:H.anio,paises:H.paises};for(const k of['continentes','config','campeones','previas'])if(H[k])o[k]=H[k];return o;}
function cdpPack(ids){const P=CDP.p,o=cdpCabeza();o.equipos=(ids?[...ids]:P.H.oe).map(i=>P.E.get(i)).filter(Boolean).map(cdpEq);o.competiciones=[...P.C.values()];o.clasicos=P.H.clasicos.filter(k=>P.E.has(k[0])&&P.E.has(k[1])&&(!ids||ids.has(k[0])&&ids.has(k[1])));return clone(o);}
const CDP_CRC=(()=>{const T=new Uint32Array(256);for(let n=0;n<256;n++){let c=n;for(let k=0;k<8;k++)c=c&1?0xEDB88320^c>>>1:c>>>1;T[n]=c>>>0;}return T;})();
// un zip con un solo archivo adentro (paquete.json). La fecha va fija: no dice cuándo se hizo
async function cdpZip(partes,av){
  const en=new TextEncoder(),nm=en.encode('paquete.json'),B=[],n16=v=>[v&255,v>>8&255],n32=v=>[v&255,v>>>8&255,v>>>16&255,v>>>24&255];let crc=0xffffffff,tam=0;const apr=typeof CompressionStream==='function';let W=null,sal=null;
  if(apr){try{const C=new CompressionStream('deflate-raw');W=C.writable.getWriter();sal=new Response(C.readable).blob();}catch(e){W=null;}}
  let bu=[],q=0;const lar=async()=>{const u=new Uint8Array(q);let o=0;for(const x of bu){u.set(x,o);o+=x.length;}bu=[];q=0;for(let i=0;i<u.length;i++)crc=CDP_CRC[(crc^u[i])&255]^crc>>>8;tam+=u.length;if(W)await W.write(u);else B.push(u);};
  let i=0;for(const s of partes){const u=en.encode(s);bu.push(u);q+=u.length;i++;if(q>65536){await lar();if(av)av(i/partes.length);await cdpAire();}}await lar();if(W)await W.close();const dat=W?await sal:new Blob(B),cr=(crc^0xffffffff)>>>0,me=W?8:0;
  const com=[...n16(20),...n16(0x800),...n16(me),...n16(0),...n16(0x21),...n32(cr),...n32(dat.size),...n32(tam),...n16(nm.length),...n16(0)],loc=new Uint8Array([80,75,3,4,...com,...nm]),cen=new Uint8Array([80,75,1,2,...n16(20),...com,...n16(0),...n16(0),...n16(0),...n32(0),...n32(0),...nm]),fin=new Uint8Array([80,75,5,6,0,0,0,0,1,0,1,0,...n32(cen.length),...n32(loc.length+dat.size),0,0]);
  return new Blob([loc,dat,cen,fin],{type:'application/zip'});
}
const cdpAcepto=()=>(CDP.p.H.reglas||0)>=CDP_REGLAS.v;
function cdpAcepta(){const P=CDP.p;P.H.reglas=CDP_REGLAS.v;cdpAnota(cdpTrans('readwrite',(p,d)=>d.put(P.H,P.id+'|h'))).catch(()=>{});return cdpOk();}
/* Arma el archivo de a poco (av avisa cuánto va) y lo deja en CDP.arch. Compartir necesita que el dedo recién haya tocado, así que primero se prepara y después se toca */
async function cdpPrepara(av){
  const P=CDP.p;if(!P)return cdpMal('No hay ningún paquete abierto.');const mal=(await cdpRevisa()).filter(x=>x.g==='mal');if(mal.length)return cdpMal(mal.length===1?mal[0].t+'.':`Hay ${mal.length} cosas para arreglar antes de compartir. La primera: ${mal[0].t}.`);
  const ca=JSON.stringify(cdpCabeza(),null,1).replace(/\n}$/,''),T=[ca+',\n "equipos": [\n'],E=P.H.oe.map(i=>P.E.get(i)).filter(Boolean);await cdpDeA(E,(t,i)=>T.push('  '+JSON.stringify(cdpEq(t))+(i<E.length-1?',\n':'\n')),x=>av&&av(x*.4));
  const C=[...P.C.values()];T.push(' ],\n "competiciones": [\n'+C.map(c=>'  '+JSON.stringify(c)).join(',\n')+'\n ],\n "clasicos": [\n'+P.H.clasicos.map(c=>'  '+JSON.stringify(c)).join(',\n')+'\n ]\n}\n');
  const largo=T.reduce((s,x)=>s+x.length,0);if(largo>SEG_MAX)return cdpMal('El paquete es demasiado pesado para el juego. Sacá escudos o clubes.');const zip=await cdpZip(T,x=>av&&av(.4+x*.6));if(CDP.p!==P)return cdpMal('Se cerró el paquete.');
  CDP.arch={nombre:nombreArchivo(P.H.nombre).slice(0,40).replace(/-$/,'')||'paquete',zip,partes:T,bytes:zip.size,largo};return cdpOk({bytes:zip.size,nombre:CDP.arch.nombre+'.mfp'});
}
function cdpBaja1(blob,nombre){const u=URL.createObjectURL(blob),a=document.createElement('a');a.href=u;a.download=nombre;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),20000);}
/* Abre el menú de compartir del teléfono. Chrome no deja mandar cualquier tipo de archivo: se prueba el .mfp, después .json, y si no, el mismo paquete como .txt (el juego lo abre igual). Si no hay menú, se descarga */
async function cdpComparte(bajar){
  const A=CDP.arch;if(!A)return cdpMal('Primero hay que preparar el archivo.');if(!cdpAcepto())return{mal:'Antes tenés que aceptar las reglas.',reglas:true};
  if(!bajar&&navigator.share&&navigator.canShare){const op=[()=>new File([A.zip],A.nombre+'.mfp',{type:'application/zip'}),()=>new File(A.partes,A.nombre+'.json',{type:'application/json'}),()=>new File(A.partes,A.nombre+'.txt',{type:'text/plain'})];
    for(const f of op){let x;try{x=f();if(!navigator.canShare({files:[x]}))continue;}catch(e){continue;}try{await navigator.share({files:[x],title:CDP.p.H.nombre});return cdpOk({como:'compartido',nombre:x.name});}catch(e){if(e&&e.name==='AbortError')return cdpOk({como:'cancelado'});break;}}}
  cdpBaja1(A.zip,A.nombre+'.mfp');return cdpOk({como:'descargado',nombre:A.nombre+'.mfp'});
}
