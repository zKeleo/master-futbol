/* ---------- los paquetes de afuera ----------
   Por acá entra todo paquete que hizo otra persona: por link, por archivo o desde la lista de la comunidad. Una sola entrada (paqEntra): mide, abre, controla y arma un paquete NUEVO
   copiando solo lo conocido, campo por campo; lo que no está en la lista no pasa. Después revisa las imágenes, juega una temporada de prueba en un hilo aparte y recién ahí muestra qué trae.
   Hasta paqEmpieza no se toca ninguna partida, y paqEmpieza abre una nueva en otro lugar guardado. Un paquete son datos: nunca se ejecuta nada de lo que trae.
   prev, lo que ven las pantallas: {id,nombre,autor,descripcion,peso,paises,torneos,clubes,jugadores,escudos,avisos,hu,mio}. hu es la huella (sha-256) del archivo tal cual llegó.
   Las funciones devuelven {ok:true,…} o {mal:'por qué no'}. avance(p,{fase,bytes,total}): p va de 0 a 1; fase: bajando, revisando, escudos o probando. */
const PAQ_COMU='https://zkeleo.github.io/master-futbol/comunidad.json'; // al lado del juego: el repo de los paquetes viejos se va a cerrar
const PAQ_REPORTA=''; // a dónde van los reportes: un mail o una página https. Lo decide el dueño; vacío, el reporte se copia o se comparte como texto
const PAQ_LIM={archivo:SEG_MAX,abierto:SEG_MAX,renglones:20,razon:120,hondo:24,cajas:9e5,comas:5e6,biblioteca:30,equipos:3000,torneos:600,liga:64,plantel:40,paises:250,etapas:12,copa:256,fuentes:80,fechasLiga:200,fechasCopa:120,fechas:420,partidos:15e4,
  club:40,torneo:48,jugador:40,pais:30,texto:60,completo:80,clasico:48,nombre:40,autor:30,desc:240,clasicos:3000,imgTxt:4e6,imgLado:4096,imgPx:8e6,imgTotal:5e8,imgSale:256,imgLimpia:6e4,comunidad:1e6,filas:500,quieta:2e4,bajada:3e5,trabada:8e3,prueba:2e4,porFecha:2e3};
const PAQ={pk:null,corte:null,filas:null,arranca:false};
const paqMal=t=>{const e=new Error(t);e.paq=1;return e;},paqDice=(e,t)=>({mal:e&&e.paq?e.message:t||'No se pudo usar ese paquete. Puede estar dañado.'});
const paqAire=()=>new Promise(ok=>{const m=new MessageChannel();m.port1.onmessage=()=>{m.port1.close();ok();};m.port2.postMessage(0);});
const paqVivo=c=>{if(c&&c.signal.aborted)throw paqMal('Cancelado.');};
function paqCancela(){if(PAQ.corte)PAQ.corte.abort();PAQ.corte=null;}
const paqNuevoCorte=()=>{paqCancela();return PAQ.corte=new AbortController();};

/* ---- textos, números y nombres internos ---- */
// las claves que todo objeto ya tiene (constructor, toString…): usadas como id harían creer al juego que ese club existe
const PAQ_NO=new Set([...Object.getOwnPropertyNames(Object.prototype),'prototype','INT','OTR','anual','entrada','titulos','undefined','null','NaN']);
const paqClave=s=>typeof s==='string'&&/^[\w-]{1,32}$/.test(s)&&!PAQ_NO.has(s);
// sin código, sin letras invisibles, sin las que dan vuelta el renglón, sin montañas de tildes, y con un largo máximo
function paqTx(s,n){
  if(typeof s==='number'&&Number.isFinite(s))s=String(s);if(typeof s!=='string')return'';if(s.length>n*8+64)s=s.slice(0,n*8+64);
  s=segTx(s.normalize('NFC')).replace(/[\p{Cc}\p{Cf}\p{Co}\p{Cs}\u115f\u1160\u3164\uffa0]/gu,'').replace(/(\p{M}{2})\p{M}+/gu,'$1').replace(/\s+/g,' ').trim();
  return s.length<=n?s:[...s].slice(0,n).join('').trim();
}
const paqN=(v,a,b,d,dec)=>{if(typeof v==='string'&&/^-?\d{1,9}(\.\d{1,6})?$/.test(v))v=+v;if(typeof v!=='number'||!Number.isFinite(v))return d;v=dec?Math.round(v*100)/100:Math.round(v);return Math.max(a,Math.min(b,v));};
const paqObj=o=>o&&typeof o==='object'&&!Array.isArray(o)?o:{},paqLis=(o,n)=>Array.isArray(o)?o.slice(0,n):[],paqDe=(v,L)=>typeof v==='string'&&L.includes(v)?v:undefined;
/* Los ids de clubes, torneos y países son claves adentro del juego. Los seguros quedan igual; a los demás se les da uno nuevo, y toda referencia pasa por este mapa */
function paqMapa(L,pre,que,ok=paqClave){
  const M=new Map(),us=new Set(L.filter(ok));let k=1;
  for(const x of L){if(M.has(x))throw paqMal(`Hay dos ${que} con el mismo id ("${paqTx(x,24)}").`);let y=x;if(!ok(x)){do y=pre+k++;while(us.has(y));us.add(y);}M.set(x,y);}return M;
}
const paqId=o=>o&&typeof o==='object'&&(typeof o.id==='string'&&o.id||typeof o.id==='number'&&Number.isFinite(o.id)&&String(o.id))||'';

/* ---- la lista blanca ----  devuelve {pk, A}: un paquete armado de cero con lo permitido, y las cuentas de lo que se dejó afuera */
function paqLimpia(o){
  if(!o||typeof o!=='object'||Array.isArray(o))throw paqMal('El archivo no tiene un paquete adentro.');
  if(o.formato==='master-futbol-partida')throw paqMal('Ese archivo es una partida guardada, no un paquete.');
  if(o.formato!=='master-futbol-pack')throw paqMal('Ese archivo no es un paquete de Master Fútbol.');
  if(+o.version>1)throw paqMal('Ese paquete se hizo con una versión más nueva del juego. Actualizá el juego y probá de nuevo.');
  if(o.une)throw paqMal('Ese paquete no está completo: junta otros paquetes que no vienen adentro.');
  const L=PAQ_LIM,A={cortos:0,links:0,malas:0,sueltos:0},T=(s,n)=>{const r=paqTx(s,n);if(typeof s==='string'&&s.length>n&&[...s.trim()].length>n)A.cortos++;return r;},H=c=>typeof c==='string'&&HEX.test(c)?c:null;
  const E0=Array.isArray(o.equipos)?o.equipos.filter(t=>t&&typeof t==='object'):[],C0=Array.isArray(o.competiciones)?o.competiciones.filter(c=>c&&typeof c==='object'):[],P0=Object.keys(paqObj(o.paises)).filter(k=>k!=='OTR'&&k!=='INT');
  if(!E0.length)throw paqMal('El paquete no tiene equipos.');if(!C0.length)throw paqMal('El paquete no tiene ligas ni copas.');
  if(E0.length>L.equipos)throw paqMal(`El paquete tiene ${E0.length} clubes. Pueden ser hasta ${L.equipos}.`);if(C0.length>L.torneos)throw paqMal(`El paquete tiene ${C0.length} torneos. Pueden ser hasta ${L.torneos}.`);if(P0.length>L.paises)throw paqMal(`El paquete tiene ${P0.length} países. Pueden ser hasta ${L.paises}.`);
  const sinId=(X,q)=>{const i=X.findIndex(x=>!paqId(x));if(i>=0)throw paqMal(`${q} número ${i+1} no tiene id.`);};sinId(E0,'El equipo');sinId(C0,'El torneo');
  const Mp=paqMapa(P0,'P','países',k=>paqClave(k)&&k.length<9),Me=paqMapa(E0.map(paqId),'q','equipos'),Mc=paqMapa(C0.map(paqId),'c','torneos');
  const pais=p=>p==='OTR'||p==='INT'?p:Mp.get(p),eq=x=>Me.get(typeof x==='number'?String(x):x),co=x=>Mc.get(typeof x==='number'?String(x):x);
  const pk={formato:'master-futbol-pack',version:1,nombre:T(o.nombre,L.nombre)||'Paquete sin nombre',autor:T(o.autor,L.autor),descripcion:T(o.descripcion,L.desc),anio:paqN(o.anio,1950,2100,2027),paises:{},equipos:[],competiciones:[],clasicos:[]};
  for(const[k,v]of Mp){const n=T(o.paises[k],L.pais);if(!n)throw paqMal(`El país "${paqTx(k,12)}" no tiene nombre.`);pk.paises[v]=n;}
  if(Array.isArray(o.continentes)){const Z=o.continentes.slice(0,12).filter(Array.isArray).map(z=>[T(z[0],L.pais),[...new Set(paqLis(z[1],L.paises).map(p=>Mp.get(p)).filter(Boolean))]]).filter(z=>z[0]&&z[1].length);if(Z.length)pk.continentes=Z;}
  const F=paqObj(o.config),cf={};if(paqDe(F.sorpresas,['pocas','normal','muchas']))cf.sorpresas=F.sorpresas;if(paqDe(F.evolucion,['fijos','real','suave','movido']))cf.evolucion=F.evolucion;if(typeof F.localia==='boolean')cf.localia=F.localia;if(Object.keys(cf).length)pk.config=cf;
  if(o.sinPlanteles===true)pk.sinPlanteles=true;
  const X=paqObj(o.extra),ex=pk.extra={fijo:true},col=paqObj(X.colores_conocidos),kit=paqObj(X.camisetas),ki={};if(X.crecidos===true)ex.crecidos=true;
  // los clubes
  E0.forEach((t,i)=>{
    const id=eq(paqId(t)),n=T(t.n,L.club),q=n?`"${n}"`:`número ${i+1}`,p=pais(t.p);if(!n)throw paqMal(`El equipo número ${i+1} no tiene nombre.`);if(!p||p==='INT')throw paqMal(`El equipo ${q} es de un país que no está en la lista.`);
    const lv=paqN(t.lv,1,99,null,1);if(lv===null)throw paqMal(`El nivel del equipo ${q} tiene que ser un número de 1 a 99.`);
    const e={id,n,p,lv,c1:H(t.c1),c2:H(t.c2)},c=Object.prototype.hasOwnProperty.call(col,paqId(t))&&col[paqId(t)];if(!e.c1&&Array.isArray(c)&&H(c[0])){e.c1=c[0];e.c2=H(c[1]);}
    const k=typeof t.k==='string'&&/^([a-z])(?::#?([0-9a-f]{3}|[0-9a-f]{6}))?$/i.exec(t.k);if(k&&Object.prototype.hasOwnProperty.call(KIT_P,k[1]))e.k=k[1]+(k[2]?':'+k[2]:'');
    const s=paqTx(t.s,3).toUpperCase();if(/^[\p{L}\p{N}]{1,3}$/u.test(s))e.s=s;
    const v=Object.prototype.hasOwnProperty.call(kit,paqId(t))&&kit[paqId(t)];if(Array.isArray(v)&&typeof v[0]==='string'&&Object.prototype.hasOwnProperty.call(KIT_P,v[0]))ki[id]=[v[0],...[1,2,3,4,5,6].map(j=>typeof v[j]==='string'&&/^([0-9a-f]{3}|[0-9a-f]{6})$/i.test(v[j])?v[j]:'')];
    if(typeof t.escudo==='string'&&t.escudo){if(/^data:image\//i.test(t.escudo))e.escudo=t.escudo;else if(/^\s*https?:/i.test(t.escudo))A.links++;else A.malas++;}
    const lo=paqN(t.loc,.3,2,null,1);if(lo!==null)e.loc=lo;const f=eq(t.filial);if(f&&f!==id)e.filial=f;
    const I=paqObj(t.info),r={};for(const[w,m]of[['completo',L.completo],['apodo',L.texto],['ciudad',L.texto],['estadio',L.texto]]){const x=T(I[w],m);if(x)r[w]=x;}
    for(const[w,a,b]of[['cap',0,5e5],['fund',1800,2100],['fundado',1800,2100]]){const x=paqN(I[w],a,b,null);if(x)r[w]=x;}
    if(Array.isArray(I.gol)){const x=T(I.gol[0],L.jugador),g=paqN(I.gol[1],0,9999,0);if(x)r.gol=[x,g];}
    const ti={};let z=0;for(const w of Object.keys(paqObj(I.tit)).slice(0,60)){const x=paqN(I.tit[w],0,999,0);if(x&&(Mc.get(w)||paqClave(w))&&z++<40)ti[Mc.get(w)||w]=x;}if(z)r.tit=ti;if(Object.keys(r).length)e.info=r;
    if(Array.isArray(t.pl)&&t.pl.length){e.pl=paqSinRep(t.pl.slice(0,L.plantel).filter(Array.isArray).map(j=>paqJ(j,pk.anio,T)).filter(Boolean));if(!e.pl.length)delete e.pl;}
    pk.equipos.push(e);
  });
  if(Object.keys(ki).length)ex.camisetas=ki;
  // los torneos
  for(const c of C0){
    const id=co(paqId(c)),n=T(c.name,L.torneo);if(!n)throw paqMal(`Hay un torneo sin nombre ("${paqTx(paqId(c),24)}").`);const d={id,type:c.type,name:n,p:pais(c.p)};if(!d.p)throw paqMal(`El torneo "${n}" es de un país que no está en la lista.`);
    if(c.type==='liga'){
      if(d.p==='INT')throw paqMal(`La liga "${n}" no dice de qué país es.`);d.tier=paqN(c.tier,1,9,1);d.formato=c.formato==='i'?'i':'iv';d.baja=null;
      const b=c.baja&&typeof c.baja==='object'&&co(c.baja.a);if(b&&b!==id)d.baja={a:b,n:paqN(c.baja.n,0,20,0),up:paqN(c.baja.up,0,20,paqN(c.baja.n,0,20,0))};
      const te=paqLis(c.teams,1e4);if(te.length>L.liga)throw paqMal(`La liga "${n}" tiene ${te.length} clubes. Pueden ser hasta ${L.liga}.`);d.teams=te.map(eq).filter(Boolean);A.sueltos+=te.length-d.teams.length;
      if(paqDe(c.descenso,['anual','promedio','mixto']))d.descenso=c.descenso;const pt=paqN(c.promTemp,1,10,null);if(pt)d.promTemp=pt;
    }else if(c.type==='copa'){
      Object.assign(d,{cuando:c.cuando==='durante'?'durante':'despues',formato:paqDe(c.formato,['eliminacion','grupos','todos'])||'eliminacion',grupos:paqN(c.grupos,1,32,2),pasan:paqN(c.pasan,1,16,2),gruposIV:c.gruposIV===true,llavesIV:c.llavesIV===true,finalUnica:c.finalUnica!==false,cruces:c.cruces==='sorteo'?'sorteo':'posicion',orden:c.orden==='lista'?'lista':'puesto',efecto:null});
      const f=c.efecto&&typeof c.efecto==='object'?c.efecto:null;if(f&&co(f.arriba)&&co(f.abajo)&&co(f.arriba)!==co(f.abajo))d.efecto={arriba:co(f.arriba),abajo:co(f.abajo),plazas:paqN(f.plazas,1,20,1)};
      const fu=paqLis(c.fuentes,1e4);if(fu.length>L.fuentes)throw paqMal(`La copa "${n}" tiene demasiados cupos distintos.`);d.fuentes=fu.map(x=>paqCupo(x,eq,co,p=>Mp.get(p))).filter(Boolean);A.sueltos+=fu.length-d.fuentes.length;if(!d.fuentes.length)throw paqMal(`La copa "${n}" no dice quiénes la juegan.`);
      const si=[...new Set(paqLis(c.sin,8).map(co).filter(x=>x&&x!==id))];if(si.length)d.sin=si;const ini=[...new Set(paqLis(c.inicio,L.copa).map(eq).filter(Boolean))];if(ini.length>1)d.inicio=ini;
      if(c.cada&&typeof c.cada==='object'){const m=paqN(c.cada.n,1,20,0);if(m)d.cada={n:m,desde:paqN(c.cada.desde,1900,2200,pk.anio)};}
    }else throw paqMal(`El torneo "${n}" no es ni liga ni copa.`);
    if(typeof c.modelo==='string'&&/^[\w-]{1,24}$/.test(c.modelo))d.modelo=c.modelo;if(typeof c.tit==='string'&&paqClave(c.tit))d.tit=c.tit;if(paqDe(c.desempate,['dg','victorias','entre']))d.desempate=c.desempate;
    if(Array.isArray(c.puntos)&&c.puntos.length===3){const u=c.puntos.map(x=>paqN(x,0,10,0));if(u[0]>0&&u[0]>=u[1]&&u[1]>=u[2])d.puntos=u;}
    if(Array.isArray(c.etapas)&&c.etapas.length){if(c.etapas.length>L.etapas)throw paqMal(`"${n}" tiene ${c.etapas.length} etapas. Pueden ser hasta ${L.etapas}.`);const S1=paqEtapas(c.etapas,n,T,eq,p=>Mp.get(p));d.etapas=S1.E;const cp=c.campeon;d.campeon=cp==='titulos'||cp==='anual'?cp:S1.M.get(cp)||'anual';}
    pk.competiciones.push(d);
  }
  // cada país necesita una Primera: si su división más alta es la 2, pasa a ser la 1
  {const m={};for(const c of pk.competiciones)if(c.type==='liga')m[c.p]=Math.min(m[c.p]||9,c.tier);for(const c of pk.competiciones)if(c.type==='liga')c.tier-=m[c.p]-1;}
  const li=new Set(pk.competiciones.filter(c=>c.type==='liga').map(c=>c.id)),cs=new Set(pk.competiciones.filter(c=>c.type==='copa').map(c=>c.id));
  for(const c of pk.competiciones){if(c.sin){c.sin=c.sin.filter(x=>cs.has(x));if(!c.sin.length)delete c.sin;}if(c.baja&&!li.has(c.baja.a))c.baja=null;}
  const vi=new Set();for(const k of paqLis(o.clasicos,L.clasicos)){if(!Array.isArray(k))continue;const a=eq(k[0]),b=eq(k[1]);if(!a||!b||a===b||vi.has(a+'|'+b)||vi.has(b+'|'+a)){A.sueltos++;continue;}vi.add(a+'|'+b);pk.clasicos.push([a,b,T(k[2],L.clasico)||'Clásico']);}
  // los campeones de antes: [año, un club o un nombre]
  const cam={};let nc=0;for(const k of Object.keys(paqObj(o.campeones)).slice(0,L.torneos)){const z=Mc.get(k)||(paqClave(k)?k:null);if(!z||!Array.isArray(o.campeones[k]))continue;const v=o.campeones[k].slice(-250).filter(Array.isArray).map(r=>[paqN(r[0],1850,2200,0),eq(r[1])||T(r[1],L.club)]).filter(r=>r[0]&&r[1]);if(v.length){cam[z]=v;nc++;}}if(nc)pk.campeones=cam;
  // los puntos de las temporadas de antes, para los promedios del descenso: {liga:{año:{club:[puntos,partidos]}}}
  const pv0=paqObj(X.promedios_previos||o.previas),pv={};for(const k of Object.keys(pv0).slice(0,L.torneos)){const l=co(k);if(!l||!li.has(l))continue;const y0=paqObj(pv0[k]);for(const y of Object.keys(y0).filter(y=>/^(19|20|21)\d\d$/.test(y)).slice(0,12)){const t0=paqObj(y0[y]);for(const t of Object.keys(t0).slice(0,200)){const e=eq(t),v=t0[t];if(!e||!Array.isArray(v))continue;const pj=paqN(v[1],0,400,0);((pv[l]=pv[l]||{})[y]=pv[l][y]||{})[e]=[paqN(v[0],0,pj*10,0),pj];}}}ex.promedios_previos=pv;
  return{pk,A};
}
// dos con el mismo nombre y el mismo año en un club se confunden en el juego: al segundo se le corre un año
function paqSinRep(L){const v=new Set();for(const j of L){while(v.has(j[0]+'|'+j[4]))j[4]--;v.add(j[0]+'|'+j[4]);}return L;}
// un jugador: [nombre, número, línea, país, año en que nació, nivel, techo, partidos, goles, altura, puesto]
function paqJ(j,an,T){
  const n=T(j[0],PAQ_LIM.jugador);if(!n)return null;const pu=/^\d\d?$/.test(String(j[10]??''))?String(j[10]):'',l=typeof j[2]==='string'&&/^[PDMA]$/.test(j[2])?j[2]:pu?PU_L(+pu[0]):'M',lv=paqN(j[5],1,99,50),na=paqTx(j[3],24);
  const r=[n,paqN(j[1],0,999,0),l,na&&/^[\p{L}\p{M} .’'-]+$/u.test(na)&&!PAQ_NO.has(na)?na:'OTR',paqN(j[4],an-60,an-13,an-24),lv,Math.max(lv,paqN(j[6],1,99,lv)),paqN(j[7],0,3000,0),paqN(j[8],0,3000,0),j[9]==null?null:paqN(j[9],120,230,null)];
  if(pu)r.push(pu);return r;
}
// un cupo de una copa: cada clase lleva solo lo suyo
function paqCupo(f,eq,co,pa){
  if(!f||typeof f!=='object')return null;const de=paqN(f.desde,1,99,1),ha=paqN(f.hasta,1,99,de),cu=paqN(f.cuantos,1,128,1);
  if(f.equipo!=null){const e=eq(f.equipo);return e?{equipo:e}:null;}
  if(f.paises!=null){const p=[...new Set(paqLis(f.paises,PAQ_LIM.paises).map(pa).filter(Boolean))],t=paqN(f.tope,1,64,0);return p.length?{paises:p,cuantos:cu,...(t?{tope:t}:{})}:null;}
  if(f.ultimas!=null){const c=co(f.copa);return c?{copa:c,ultimas:paqN(f.ultimas,1,20,1)}:null;}
  const s=f.sino!=null?co(f.sino):null;if(f.lista!=null){const l=[...new Set(paqLis(f.lista,PAQ_LIM.copa).map(eq).filter(Boolean))];return l.length?{lista:l,cuantos:Math.min(cu,l.length+(s?64:0)),...(s?{sino:s}:{})}:null;}
  if(ha<de)return null;const c=co(f.copa!=null?f.copa:f.liga);if(!c)return null;return{[f.copa!=null?'copa':'liga']:c,desde:de,hasta:ha,...(s?{sino:s}:{}),...(f.abajo===true?{abajo:true}:{})};
}
function paqEtapas(L,q,T,eq,pa){
  const M=new Map(),E=[];
  for(const e of L){
    const i=paqId(e);if(!i||M.has(i)||i==='anual'||i==='entrada')throw paqMal(`En "${q}" hay una etapa sin id propio.`);const id=paqClave(i)?i:'e'+(E.length+1),n=T(e.n,PAQ_LIM.torneo)||'Etapa '+(E.length+1);if([...M.values()].includes(id))throw paqMal(`En "${q}" hay una etapa sin id propio.`);
    if(e.tipo!=='todos'&&e.tipo!=='llave')throw paqMal(`En "${q}", la etapa "${n}" no es ni de todos contra todos ni de llaves.`);const r={id,n,tipo:e.tipo},num=(k,a,b)=>{const v=paqN(e[k],a,b,null);if(v!==null)r[k]=v;},si=(...K)=>{for(const k of K)if(typeof e[k]==='boolean')r[k]=e[k];};
    if(e.titulo!=null){const t=T(e.titulo,PAQ_LIM.torneo);if(t)r.titulo=t;}num('total',2,PAQ_LIM.copa);
    if(Array.isArray(e.entran)&&e.entran.length)r.entran=e.entran.slice(0,12).map(x=>{x=paqObj(x);const w=x.e==='anual'||x.e==='entrada'?x.e:M.get(x.e);if(!w)throw paqMal(`En "${q}", la etapa "${n}" toma clubes de una etapa que no se jugó antes.`);const a=paqN(x.desde,1,PAQ_LIM.copa,1),o={e:w,desde:a,hasta:Math.max(a,paqN(x.hasta,1,PAQ_LIM.copa,a))},m=paqN(x.mejores,1,64,0);if(m)o.mejores=m;return o;});
    if(e.tipo==='todos'){
      num('vueltas',1,4);num('zonas',1,32);num('extra',0,20);num('partidos',1,40);si('suma','cruza','soloExtra');if(e.reparto==='orden')r.reparto='orden';if(paqDe(e.arrastra,['mitad','todo']))r.arrastra=e.arrastra;
      if(Array.isArray(e.puestos)){const p=e.puestos.slice(0,16).filter(Array.isArray).map(([a,b])=>[paqN(a,1,PAQ_LIM.copa,1),paqN(b,1,PAQ_LIM.copa,1)]).filter(([a,b])=>b>a);if(!p.length)throw paqMal(`En "${q}", la etapa "${n}" no dice cómo se parte la tabla.`);r.puestos=p;}
      if(Array.isArray(e.nombres)){const x=e.nombres.slice(0,32).map((v,k)=>T(v,PAQ_LIM.pais)||'Zona '+(k+1));if(x.length)r.nombres=x;}
      if(Array.isArray(e.fijos)){const x=e.fijos.slice(0,32).map(l=>[...new Set(paqLis(l,PAQ_LIM.copa).map(v=>eq(v)||pa(v)).filter(Boolean))]);if(x.length&&x.every(l=>l.length))r.fijos=x;}
      if(Array.isArray(e.regiones)){const x=e.regiones.slice(0,16).map(g=>({p:[...new Set(paqLis(paqObj(g).p,PAQ_LIM.paises).map(pa).filter(Boolean))],z:paqN(paqObj(g).z,1,16,1)}));if(x.length&&x.every(g=>g.p.length)&&x.reduce((s,g)=>s+g.z,0)===(r.zonas||1))r.regiones=x;}
      if(r.soloExtra&&(r.zonas||1)<2)delete r.soloExtra;
    }else{
      num('rondas',1,8);si('iv','finalIV','tercero','parejas','golVis');for(const k of['mejor','mejorF'])if([1,3,5,7].includes(e[k]))r[k]=e[k];if(paqDe(e.cruces,['posicion','sorteo','zona']))r.cruces=e.cruces;
      if(Array.isArray(e.directo)){const x=e.directo.slice(0,8).map(d=>M.get(d)).filter(Boolean);if(x.length)r.directo=x;}
    }
    M.set(i,id);E.push(r);
  }
  return{E,M};
}
/* Formatos imposibles: cuánto duraría cada torneo y cuántos partidos son, sin jugarlos. También las copas que se miran entre ellas en redondo o tan cruzadas que contar los cupos no terminaría */
function paqTopes(pk){
  const L=PAQ_LIM,C=new Map(pk.competiciones.map(c=>[c.id,c]));let P=0;const mas=(c,f,p,t)=>{if(f>t)throw paqMal(`"${c.name}" tendría ${f} fechas en un año. Pueden ser hasta ${t}.`);P+=p;if(P>L.partidos)throw paqMal('El paquete tiene demasiados partidos por temporada: el juego se trabaría.');};
  const et=(c,n,t)=>{const x={etapas:c.etapas,teams:Array(n).fill(0),campeon:c.campeon},er=revisarEtapas(x);if(er.length)return er;let f=0,p=0;for(const e of c.etapas){const k=fechasEtapa(e,x);f+=k;p+=k*Math.ceil(cantEtapa(e,x)/2);}mas(c,f,p,t);return null;};
  for(const c of pk.competiciones)if(c.type==='liga'){const n=c.teams.length;if(new Set(c.teams).size!==n)throw paqMal(`La liga "${c.name}" tiene un club repetido.`);if(c.etapas){if(n<2)continue;const er=et(c,n,L.fechasLiga);if(er)throw paqMal(`En la liga "${c.name}", ${er[0]}.`);}else{const f=(n%2?n:n-1)*(c.formato==='iv'?2:1);mas(c,Math.max(0,f),f*n/2,L.fechasLiga);}}
  // cuántos entran como mucho, y cuánto trabajo da contarlos: cada copa que toma clubes de otra copa la vuelve a contar entera
  const ve=(c,cam,h)=>{if(cam.has(c.id))throw paqMal(`La copa "${c.name}" depende de sí misma.`);if(h>12)throw paqMal('Hay demasiadas copas que dependen una de otra.');};
  const peso=(c,h)=>{if(h>6)return 1;let s=1;for(const f of c.fuentes)if(f.copa&&!f.ultimas&&!f.sino){s+=peso(C.get(f.copa),h+1);if(s>4e3)throw paqMal(`La copa "${c.name}" depende de demasiadas copas.`);}return s;};
  const sin=(c,cam,h)=>{ve(c,cam,h);const m=new Set(cam).add(c.id);let s=1;for(const x of c.sin||[])s+=sin(C.get(x),m,h+1);if(s>400)throw paqMal(`La copa "${c.name}" depende de demasiadas copas.`);return s;};
  for(const c of pk.competiciones)if(c.type==='copa'){
    if(c.fuentes.some(f=>f.copa&&C.get(f.copa).type!=='copa'||f.liga&&C.get(f.liga).type!=='liga'||f.sino&&C.get(f.sino).type!=='liga'))throw paqMal(`La copa "${c.name}" toma clubes de un torneo que no existe.`);
    peso(c,0);sin(c,new Set(),0);
    const n=Math.min(pk.equipos.length,c.fuentes.reduce((s,f)=>s+(f.equipo?1:f.ultimas||f.cuantos||f.hasta-f.desde+1),0));if(n>L.copa)throw paqMal(`La copa "${c.name}" tendría ${n} clubes. Pueden ser hasta ${L.copa}.`);if(n<2)continue;
    if(c.etapas&&!et(c,n,L.fechasCopa))continue;const G=Math.max(1,Math.min(c.grupos,Math.floor(n/2))),g=Math.ceil(n/G),f=c.formato==='eliminacion'?0:(g%2?g:g-1)*(c.gruposIV?2:1),q=c.formato==='eliminacion'?n:c.formato==='todos'?1:G*Math.min(c.pasan,g),r=q>1?Math.ceil(Math.log2(q))*(c.llavesIV?2:1):0;mas(c,f+r,f*n/2+q*2,L.fechasCopa);
  }
}

/* ---- las imágenes ----  no alcanza con que diga "imagen": se miran los primeros bytes y el tamaño, y se abre de verdad. De las PNG y WebP chicas se copian
   solo los pedazos que son dibujo (volver a comprimirlas las arruinaría un poco en cada pasada); las demás se dibujan de nuevo en un canvas. De las dos formas se van los datos de la foto y
   cualquier cosa escondida o pegada atrás. SVG no entra */
function paqMide(u){
  const n=u.length,b16=i=>u[i]<<8|u[i+1],b32=i=>(u[i]<<24|u[i+1]<<16|u[i+2]<<8|u[i+3])>>>0,l32=i=>(u[i]|u[i+1]<<8|u[i+2]<<16|u[i+3]<<24)>>>0,tx=(i,k)=>String.fromCharCode(...u.subarray(i,i+k));
  // de: los pedazos que se quedan, [desde, hasta]. Si algo no cierra, no hay lista y se dibuja de nuevo
  if(n>45&&b32(0)===0x89504e47&&b32(4)===0x0d0a1a0a&&tx(12,4)==='IHDR'){let i=8,de=[[0,8]],fin=false;while(i+12<=n&&!fin){const l=b32(i),t=tx(i+4,4);if(i+12+l>n)break;if(/^(IHDR|PLTE|tRNS|IDAT|IEND)$/.test(t))de.push([i,i+12+l]);else if(/^(acTL|fcTL|fdAT)$/.test(t)){de=null;break;}i+=12+l;fin=t==='IEND';}return{t:'png',w:b32(16),h:b32(20),de:fin?de:null};}
  if(n>30&&tx(0,4)==='RIFF'&&tx(8,4)==='WEBP'){const c=tx(12,4);let w=0,h=0,i=12,de=[];if(c==='VP8 '&&u[23]===0x9d&&u[24]===1&&u[25]===0x2a){w=(u[26]|u[27]<<8)&0x3fff;h=(u[28]|u[29]<<8)&0x3fff;}else if(c==='VP8L'&&u[20]===0x2f){const b=l32(21);w=(b&0x3fff)+1;h=(b>>>14&0x3fff)+1;}else if(c==='VP8X'){w=(u[24]|u[25]<<8|u[26]<<16)+1;h=(u[27]|u[28]<<8|u[29]<<16)+1;if(u[20]&2)de=null;}else return null;
    const f=Math.min(n,l32(4)+8);while(de&&i+8<=f){const l=l32(i+4),z=i+8+l+(l&1);if(z>f){de=null;break;}if(/^(VP8 |VP8L|VP8X|ALPH)$/.test(tx(i,4)))de.push([i,z]);i=z;}return{t:'webp',w,h,de};}
  if(n>20&&u[0]===0xff&&u[1]===0xd8&&u[2]===0xff){let i=2;while(i+9<n){if(u[i]!==0xff)return null;const m=u[i+1];if(m===0xff){i++;continue;}if(m>=0xc0&&m<=0xcf&&m!==0xc4&&m!==0xc8&&m!==0xcc)return{t:'jpeg',w:b16(i+7),h:b16(i+5),de:null};if(m===0xda||m===0xd9)return null;i+=2+b16(i+2);}return null;}
  if(n>14&&/^GIF8[79]a$/.test(tx(0,6)))return{t:'gif',w:u[6]|u[7]<<8,h:u[8]|u[9]<<8,de:null};return null;
}
// copia solo esos pedazos y corrige la cabecera
function paqPela(u,m){const n=m.de.reduce((s,[a,b])=>s+b-a,0),w=m.t==='webp',o=new Uint8Array(n+(w?12:0));let i=w?12:0;for(const[a,b]of m.de){o.set(u.subarray(a,b),i);i+=b-a;}if(w){o.set([82,73,70,70,0,0,0,0,87,69,66,80]);new DataView(o.buffer).setUint32(4,o.length-8,true);if(o[12]===86&&o[15]===88)o[20]&=0x10;}return o;}
const paqB64=u=>{let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s);};
async function paqImagen(s,P){
  if(!SEG_IMG.test(s)||s.length>PAQ_LIM.imgTxt)return null;let u;try{const b=atob(s.slice(s.indexOf(',')+1));u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);}catch(e){return null;}
  const m=paqMide(u);if(!m||!m.w||!m.h||m.w>PAQ_LIM.imgLado||m.h>PAQ_LIM.imgLado||m.w*m.h>PAQ_LIM.imgPx||(P.px+=m.w*m.h)>PAQ_LIM.imgTotal)return null;
  const S1=PAQ_LIM.imgSale;if(m.de&&m.w<=S1&&m.h<=S1&&s.length<=PAQ_LIM.imgLimpia)u=paqPela(u,m);else m.de=null;
  let I;try{I=await createImageBitmap(new Blob([u],{type:'image/'+m.t}));}catch(e){return null;}
  try{if(!I.width||!I.height||I.width*I.height>PAQ_LIM.imgPx)return null;if(m.de&&I.width===m.w&&I.height===m.h)return`data:image/${m.t};base64,`+paqB64(u);
    let mejor=null;for(const[l,q]of[[S1,.88],[S1,.74],[192,.8],[128,.7]]){const k=Math.min(1,l/Math.max(I.width,I.height)),c=document.createElement('canvas');c.width=Math.max(1,Math.round(I.width*k));c.height=Math.max(1,Math.round(I.height*k));const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(I,0,0,c.width,c.height);let d=c.toDataURL('image/webp',q);if(!/^data:image\/webp/.test(d))d=c.toDataURL('image/png');c.width=c.height=0;if(!mejor||d.length<mejor.length)mejor=d;if(d.length<=4e4)break;}
    P.nuevas++;return SEG_IMG.test(mejor)?mejor:null;
  }finally{I.close();}
}
async function paqEscudos(pk,A,corte,av){
  const T=pk.equipos.filter(t=>t.escudo),M=new Map(),P={px:0,nuevas:0},L=[...new Set(T.map(t=>t.escudo))];let i=0,hecho=0;
  const uno=async()=>{while(i<L.length){paqVivo(corte);const s=L[i++];M.set(s,await paqImagen(s,P));if(!(++hecho%24)){if(av)av(hecho/L.length);await paqAire();}}};await Promise.all([uno(),uno(),uno(),uno()]);
  for(const t of T){const d=M.get(t.escudo);if(d)t.escudo=d;else{delete t.escudo;A.malas++;}}A.nuevas=P.nuevas;
}

/* ---- la temporada de prueba ----  se juega en un hilo aparte (Worker) con este mismo código y una página de mentira: si un formato se cuelga, se mata el hilo y el juego ni se entera */
const PAQ_YO=document.currentScript;
const PAQ_FALSO=`var FALSO=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>'':k===Symbol.iterator?function*(){}:k==='length'?0:k==='then'?undefined:FALSO,apply:()=>FALSO,construct:()=>FALSO,set:()=>true}),window=self,document=FALSO,screen=FALSO,parent=self,top=self,NADA={getItem:()=>null,setItem(){},removeItem(){}},matchMedia=()=>({matches:false,addEventListener(){}}),Image=FALSO,Audio=FALSO,alert=()=>{},confirm=()=>false,scrollTo=()=>{};
for(const[k,v]of[['localStorage',NADA],['sessionStorage',NADA],['indexedDB',undefined],['fetch',()=>Promise.reject(new Error('sin red'))]])try{Object.defineProperty(self,k,{value:v,configurable:true});}catch(e){}`;
const PAQ_HACE=`;self.onmessage=async e=>{const di=x=>self.postMessage(x);try{const{pk,fechas}=e.data;ui.tab='ligas';S=estadoDesdePack(pk);S.gid='prueba';PLANT.clear();const l=ligas()[0];S.miPais=l&&l.p;armarTemporada();if(!Object.keys(S.se.ligas).length)return di({mal:'Ninguna liga se puede jugar.'});let t=performance.now();
for(let v=0;v<2;v++){if(S.se.total>fechas)return di({mal:'La temporada tendría '+S.se.total+' fechas. Pueden ser hasta '+fechas+'.'});di({f:0,de:S.se.total,v});let n=0;while(!S.se.fin){if(++n>fechas*4)return di({mal:'La temporada no termina nunca.'});jugarFecha();if(performance.now()-t>150){t=performance.now();di({f:S.se.fecha,de:S.se.total,v});}}
for(const id in S.se.ligas){const L=posiciones(id);if(L.some(r=>!S.teams[r.id]||!Number.isFinite(r.pts)))return di({mal:'La tabla de "'+comp(id).name+'" no cierra.'});}partidaTxt();if(!v)nuevaTemporada();}
di({ok:1});}catch(x){di({mal:'No se puede jugar una temporada con ese paquete: alguno de sus torneos no cierra.',det:String(x&&x.message).slice(0,200)});}};}`;
function paqPrueba(pk,corte,av){
  // los escudos y las fichas no cambian nada de lo que se juega: no viajan
  const liv={...pk,equipos:pk.equipos.map(({escudo,...t})=>t)},L=PAQ_LIM;let W=null,u=null;
  return new Promise((ok,mal)=>{
    let arr=false,ult=performance.now(),ini=ult,f=0,rel=0;const fin=e=>{clearInterval(rel);if(W)W.terminate();if(u)URL.revokeObjectURL(u);e?mal(e):ok();};
    try{const t=PAQ_YO.textContent,i=t.lastIndexOf('\nptCargar();S=cargar();');if(i<0)throw 0;u=URL.createObjectURL(new Blob([PAQ_FALSO+t.slice(0,i)+PAQ_HACE],{type:'text/javascript'}));W=new Worker(u);}catch(e){return paqPruebaAca(liv).then(()=>fin(),fin);}
    W.onerror=e=>{e.preventDefault&&e.preventDefault();if(arr)return fin(paqMal('No se puede jugar una temporada con ese paquete: alguno de sus torneos no cierra.'));W.terminate();W=null;clearInterval(rel);paqPruebaAca(liv).then(()=>fin(),fin);};
    W.onmessage=({data:d})=>{arr=true;ult=performance.now();if(d.ok)return fin();if(d.mal){PAQ.det=d.det;return fin(paqMal(d.mal));}f+=1;if(av)av((d.v+d.f/Math.max(1,d.de))/2);const van=d.v*d.de+d.f;if(ult-ini>L.prueba&&van>4&&(ult-ini)/van>L.porFecha)fin(paqMal('Ese paquete es demasiado pesado de jugar: cada fecha tardaría muchísimo.'));};
    rel=setInterval(()=>{if(corte&&corte.signal.aborted)return fin(paqMal('Cancelado.'));if(performance.now()-ult>L.trabada*(arr?1:3))fin(paqMal('Ese paquete deja trabado el juego: alguno de sus torneos tiene un formato que no termina.'));},120);
    W.postMessage({pk:liv,fechas:L.fechas});
  });
}
// si el navegador no deja abrir otro hilo: unas fechas acá mismo, prestándose el juego un instante y sin llegar al cierre del año (que anota en el perfil)
async function paqPruebaAca(pk){
  const S0=S,E0=ESC_NUEVOS,t0=performance.now();let e=null;try{S=estadoDesdePack(pk);PLANT.clear();CLAS_DE=null;armarTemporada();if(S.se.total>PAQ_LIM.fechas)throw paqMal(`La temporada tendría ${S.se.total} fechas. Pueden ser hasta ${PAQ_LIM.fechas}.`);if(!Object.keys(S.se.ligas).length)throw paqMal('Ninguna liga se puede jugar.');S.miPais=ligas()[0].p;while(S.se.fecha<S.se.total-1&&performance.now()-t0<1200)jugarFecha();}
  catch(x){e=x&&x.paq?x:paqMal('No se puede jugar una temporada con ese paquete: alguno de sus torneos no cierra.');}finally{S=S0;ESC_NUEVOS=E0;PLANT.clear();CLAS_DE=null;usarPaises(S0?S0.paises:{});}if(e)throw e;
}

/* ---- abrir el archivo ----  un .json, o un .zip (el .mfp del creador es un zip) con el paquete adentro */
async function paqHuella(u){if(!(window.crypto&&crypto.subtle))return'';return[...new Uint8Array(await crypto.subtle.digest('SHA-256',u))].map(b=>b.toString(16).padStart(2,'0')).join('');}
const PAQ_CRC=(()=>{const T=new Uint32Array(256);for(let n=0;n<256;n++){let c=n;for(let k=0;k<8;k++)c=c&1?0xEDB88320^c>>>1:c>>>1;T[n]=c>>>0;}return T;})();
async function paqZip(u,corte){
  const L=PAQ_LIM,V=new DataView(u.buffer,u.byteOffset,u.byteLength),n=u.length,roto=paqMal('Ese archivo comprimido está dañado o incompleto.'),raro=t=>paqMal('Ese archivo comprimido no se puede usar: '+t+'.');
  let f=-1;for(let i=n-22;i>=Math.max(0,n-65557);i--)if(V.getUint32(i,true)===0x06054b50&&i+22+V.getUint16(i+20,true)===n){f=i;break;}if(f<0)throw roto;
  const can=V.getUint16(f+10,true),tam=V.getUint32(f+12,true),de=V.getUint32(f+16,true);if(V.getUint16(f+4,true)||V.getUint16(f+6,true)||V.getUint16(f+8,true)!==can)throw raro('está partido en varios pedazos');if(can===0xffff||de===0xffffffff||de+tam>f)throw roto;if(!can)throw raro('está vacío');if(can>L.renglones)throw raro(`trae ${can} archivos adentro. Tiene que traer solo el paquete`);
  const ds=new TextDecoder('utf-8'),R=[],ya=new Set();let i=de,sum=0;
  for(let k=0;k<can;k++){
    if(i+46>f||V.getUint32(i,true)!==0x02014b50)throw roto;const fl=V.getUint16(i+8,true),me=V.getUint16(i+10,true),crc=V.getUint32(i+16,true),c=V.getUint32(i+20,true),t=V.getUint32(i+24,true),a=V.getUint16(i+28,true),b=V.getUint16(i+30,true),d=V.getUint16(i+32,true),lo=V.getUint32(i+42,true);if(i+46+a>f)throw roto;const nm=ds.decode(u.subarray(i+46,i+46+a));i+=46+a+b+d;
    if(!nm||/[\u0000-\u001f\\:]|^\/|(^|\/)\.\.?(\/|$)/.test(nm)||nm.length>200)throw raro('adentro hay un archivo con una ruta rara');const cl=nm.normalize('NFC').toLowerCase();if(ya.has(cl))throw raro('trae dos archivos con el mismo nombre');ya.add(cl);
    if(fl&1)throw raro('tiene contraseña');if(c===0xffffffff||t===0xffffffff||lo===0xffffffff||lo+30>n)throw roto;sum+=t;if(sum>L.abierto)throw raro('abierto es demasiado pesado para el juego');if(t>4e6&&t>c*L.razon)throw raro('abierto pesa muchísimo más que cerrado');
    if(!nm.endsWith('/')&&!/^__macosx\//.test(cl)&&!/(^|\/)\._/.test(cl))R.push({nm,cl,me,crc,c,t,lo});
  }
  const J=R.filter(r=>/\.(json|txt)$/.test(r.cl));const r=J.length===1?J[0]:J.find(r=>r.cl==='paquete.json');if(!r)throw raro(J.length?'trae más de un paquete adentro. Mandá uno solo':'no trae ningún paquete adentro');
  if(V.getUint32(r.lo,true)!==0x04034b50)throw roto;const p=r.lo+30+V.getUint16(r.lo+26,true)+V.getUint16(r.lo+28,true);if(p+r.c>de||ds.decode(u.subarray(r.lo+30,r.lo+30+V.getUint16(r.lo+26,true)))!==r.nm)throw roto;const z=u.subarray(p,p+r.c);let o;
  if(r.me===0){if(r.c!==r.t)throw roto;o=z;}else if(r.me===8)o=await paqInfla(z,r.t,corte);else throw raro('está comprimido de una forma que el juego no conoce');
  let c=0xffffffff;for(let k=0;k<o.length;k++)c=PAQ_CRC[(c^o[k])&255]^c>>>8;if(o.length!==r.t||(c^0xffffffff)>>>0!==r.crc)throw roto;return{u:o,otros:R.length-1};
}
// descomprime de a pedacitos y corta apenas pasa de lo que el propio archivo dijo que pesaba
async function paqInfla(z,tope,corte){
  if(typeof DecompressionStream!=='function')throw paqMal('Tu teléfono no puede abrir este tipo de archivo. Pedí el paquete en .json, o actualizá el navegador.');const roto=paqMal('Ese archivo comprimido está dañado o incompleto.');
  let D;try{D=new DecompressionStream('deflate-raw');}catch(e){throw paqMal('Tu teléfono no puede abrir este tipo de archivo. Pedí el paquete en .json, o actualizá el navegador.');}
  const W=D.writable.getWriter(),R=D.readable.getReader(),P=[];let n=0,k=0;(async()=>{for(let i=0;i<z.length;i+=16384)await W.write(z.subarray(i,i+16384));await W.close();})().catch(()=>{});
  try{for(;;){const{done,value}=await R.read();if(done)break;n+=value.length;if(n>tope)throw roto;P.push(value);if(!(++k%64)){paqVivo(corte);await paqAire();}}}catch(e){throw e&&e.paq?e:roto;}finally{R.cancel().catch(()=>{});W.abort().catch(()=>{});}
  const o=new Uint8Array(n);let i=0;for(const x of P){o.set(x,i);i+=x.length;}return o;
}
// antes de abrir el texto: cuántas cajas trae y qué tan metidas están una en otra. Un archivo chico puede ocupar toda la memoria al abrirse
async function paqCuenta(u){
  let c=0,m=0,h=0,s=false;for(let i=0;i<u.length;i++){const b=u[i];if(s){if(b===92)i++;else if(b===34)s=false;}else if(b===34)s=true;else if(b===123||b===91){c++;if(++h>PAQ_LIM.hondo)throw paqMal('Ese archivo está armado de una forma que el juego no puede leer.');}else if(b===125||b===93)h--;else if(b===44)m++;if(!(i&0x7fffff))await paqAire();}
  if(c>PAQ_LIM.cajas||m>PAQ_LIM.comas)throw paqMal('Ese paquete es demasiado grande para el juego.');
}
/* La entrada única. u: los bytes tal cual llegaron. Deja el paquete limpio en PAQ.pk y devuelve {ok,prev} */
async function paqEntra(u,corte,avance,huella){
  const av=(p,fase)=>{if(avance)try{avance(Math.max(0,Math.min(1,p)),{fase});}catch(e){}};
  try{
    if(!u.length)throw paqMal('El archivo está vacío.');if(u.length>PAQ_LIM.archivo)throw paqMal(`El archivo pesa ${mbTxt(u.length)} MB. Puede pesar hasta ${Math.round(PAQ_LIM.archivo/1048576)} MB.`);av(.02,'revisando');const hu=await paqHuella(u);
    if(huella&&hu!==huella)throw paqMal(hu?'Ese archivo cambió desde que se aprobó, así que no se carga. Avisale a quien lo publicó.':'No se pudo comprobar que el archivo sea el aprobado.');if(hu&&paqEsBloqueado(hu))throw paqMal('Ese paquete se sacó por un reporte y no se puede cargar.');
    let t=u,otros=0;if(u[0]===0x50&&u[1]===0x4b&&u[2]===3&&u[3]===4){const z=await paqZip(u,corte);t=z.u;otros=z.otros;}else if(u[0]===0x1f&&u[1]===0x8b||u[0]===0x52&&u[1]===0x61&&u[2]===0x72||u[0]===0x37&&u[1]===0x7a)throw paqMal('Ese tipo de archivo comprimido no se puede abrir. Tiene que ser .mfp, .zip o .json.');
    let i=t[0]===0xef&&t[1]===0xbb&&t[2]===0xbf?3:0;while(i<t.length&&(t[i]===32||t[i]===10||t[i]===13||t[i]===9))i++;if(t[i]===60)throw paqMal('Eso es una página web, no un paquete. Si es un link, tiene que llevar al archivo y poder verlo cualquiera.');if(t[i]!==123)throw paqMal('Ese archivo no es un paquete de Master Fútbol.');
    await paqCuenta(t);paqVivo(corte);let x;try{x=new TextDecoder('utf-8',{fatal:true}).decode(t);}catch(e){throw paqMal('El archivo tiene letras que no se pueden leer. Guardalo de nuevo como texto UTF-8.');}t=null;
    let o;try{o=JSON.parse(x.replace(/^\ufeff/,''));}catch(e){throw paqMal('El archivo está incompleto o mal escrito: no se pudo leer.');}x=null;av(.1,'revisando');await paqAire();
    const{pk,A}=paqLimpia(o);o=null;const er=validarPack(pk);if(er.length)throw paqMal('Ese paquete no se puede usar. '+er[0]);paqTopes(pk);paqVivo(corte);await paqAire();
    await paqEscudos(pk,A,corte,p=>av(.15+p*.35,'escudos'));paqVivo(corte);await paqPrueba(pk,corte,p=>av(.5+p*.5,'probando'));paqVivo(corte);
    const id=paqIdDe(hu||paqHuellita(u));PAQ.pk={id,pk};const prev=paqPrev(pk,{id,peso:u.length,hu:hu||'',avisos:paqAvisos(A,otros)});av(1,'listo');return{ok:true,prev};
  }catch(e){if(corte&&corte.signal.aborted)return{mal:'Cancelado.',cancelado:true};if(!e.paq)PAQ.det=String(e&&e.message);return paqDice(e);}
}
const paqIdDe=h=>'q'+h.slice(0,20),paqHuellita=u=>{let a=2166136261,b=5381;for(let i=0;i<u.length;i++){a=Math.imul(a^u[i],16777619);b=(b*33^u[i])|0;}return(a>>>0).toString(16).padStart(8,'0')+(b>>>0).toString(16).padStart(8,'0')+u.length.toString(16);};
function paqAvisos(A,otros){const L=[],c=(n,a,b)=>n&&L.push(n===1?a:b.replace('#',n));c(A.malas,'Un escudo no era una imagen válida: ese club va con sus colores.','# escudos no eran imágenes válidas: esos clubes van con sus colores.');c(A.links,'Un escudo era un link a otro sitio y no se carga.','# escudos eran links a otros sitios y no se cargan.');c(A.sueltos,'Una parte nombraba un club o un torneo que no está, y se sacó.','# partes nombraban clubes o torneos que no están, y se sacaron.');c(A.cortos,'Un texto era muy largo y se cortó.','# textos eran muy largos y se cortaron.');c(otros,'El archivo traía otra cosa además del paquete: no se abrió.','El archivo traía # cosas además del paquete: no se abrieron.');return L;}
// los que se muestran: los escudos de los mejores clubes, tres por país como mucho; sin imágenes, el escudito de colores
function paqPrev(pk,x){
  const ps={},B=pk.equipos.slice().sort((a,b)=>b.lv-a.lv),T=B.filter(t=>t.escudo),de=(T.length?T:B).filter(t=>(ps[t.p]=(ps[t.p]||0)+1)<=3).slice(0,12),D={l:'l',r:'f',g:'f',f:'f',v:'f',w:'f',t:'f',x:'b',z:'b',n:'b',d:'b',m:'m',q:'m',c:'m',a:'h',o:'h',h:'h',i:'h'};
  return{id:x.id,nombre:pk.nombre,autor:pk.autor,descripcion:pk.descripcion,peso:x.peso,paises:new Set(pk.equipos.map(t=>t.p)).size,torneos:pk.competiciones.length,clubes:pk.equipos.length,jugadores:pk.equipos.reduce((s,t)=>s+(t.pl?t.pl.length:0),0),
    escudos:de.map(t=>{if(t.escudo)return t.escudo;const[a,b]=colores(t),k=pk.extra.camisetas&&pk.extra.camisetas[t.id];return['#'+figHex(a),'#'+figHex(b),D[(t.k||k&&k[0]||'l')[0]]||'l'];}),avisos:x.avisos||[],hu:x.hu,mio:false};
}

/* ---- bajar ----  solo https y solo sitios de internet: nunca una dirección de la casa ni del propio teléfono. No viajan ni la sesión ni desde dónde se pide */
const PAQ_CERRADOS=/(^|\.)(mega\.(nz|io|co\.nz)|wetransfer\.com|we\.tl|mediafire\.com|icloud\.com|terabox\.com|1024tera\.com|whatsapp\.com|wa\.me|t\.me|telegram\.org|discord\.com|discordapp\.com|facebook\.com|instagram\.com|youtube\.com|youtu\.be)$/;
function paqHostMalo(U){
  const h=U.hostname.toLowerCase().replace(/\.$/,'');if(U.protocol!=='https:')return'El link tiene que empezar con https://';if(U.username||U.password||U.port)return'Ese link no se puede usar.';
  if(/^\[|^[\d.]+$|:/.test(h)||!h.includes('.')||/(^|\.)(localhost|local|internal|intranet|lan|home|corp|private|localdomain|arpa|test|invalid|example|onion)$/.test(h)||/(^|\.)(nip\.io|sslip\.io|xip\.io|localtest\.me|lvh\.me|traefik\.me)$/.test(h))return'Ese link lleva a una dirección privada. Tiene que ser un sitio de internet.';return'';
}
// un link de compartir abre una página; esto lo da vuelta para que lleve derecho al archivo
function paqLinkDirecto(t){
  t=String(t||'').trim().slice(0,4000);const m=/https?:\/\/\S+/i.exec(t);t=m?m[0]:/^[\w-]+(\.[\w-]+)+\/\S*$/.test(t)?'https://'+t:t;if(!t)return paqMalo('Pegá primero el link del paquete.');let U;try{U=new URL(t);}catch(e){return paqMalo('Ese link está mal escrito.');}
  const mal=paqHostMalo(U);if(mal)return paqMalo(mal);const h=U.hostname.toLowerCase().replace(/^www\./,''),p=U.pathname;let r=U,sitio='';
  if(PAQ_CERRADOS.test(h))return paqMalo('Ese sitio no deja que el juego baje el archivo. Bajalo vos y abrilo con “Buscar un archivo”, o subilo a Drive o Dropbox.');
  if(h==='drive.google.com'||h==='docs.google.com'||h==='drive.usercontent.google.com'){sitio='Drive';if(/\/folders\//.test(p))return paqMalo('Ese link es de una carpeta de Drive. Tiene que ser el del archivo.');if(/^\/(document|spreadsheets|presentation|forms)\//.test(p))return paqMalo('Ese link es de un documento de Google, no de un paquete.');const i=(/\/d\/([\w-]{10,100})/.exec(p)||[])[1]||U.searchParams.get('id')||'';if(!/^[\w-]{10,100}$/.test(i))return paqMalo('Ese link de Drive no lleva a un archivo.');r=new URL('https://drive.usercontent.google.com/download');r.searchParams.set('id',i);r.searchParams.set('export','download');r.searchParams.set('confirm','t');const k=U.searchParams.get('resourcekey');if(k&&/^[\w-]{1,80}$/.test(k))r.searchParams.set('resourcekey',k);}
  else if(h==='dropbox.com'||h==='dl.dropbox.com'||h==='dl.dropboxusercontent.com'){sitio='Dropbox';if(/^\/(sh|scl\/fo)\//.test(p))return paqMalo('Ese link es de una carpeta de Dropbox. Tiene que ser el del archivo.');r=new URL(U.href);r.hostname='dl.dropboxusercontent.com';r.searchParams.delete('dl');r.searchParams.delete('raw');r.searchParams.delete('st');}
  else if(h==='1drv.ms'||h==='onedrive.live.com'){sitio='OneDrive';const b=btoa(String.fromCharCode(...new TextEncoder().encode(U.href))).replace(/=+$/,'').replace(/\//g,'_').replace(/\+/g,'-');r=new URL(`https://api.onedrive.com/v1.0/shares/u!${b}/root/content`);}
  else if(h==='github.com'){sitio='GitHub';const g=/^\/([\w.-]+)\/([\w.-]+)\/(?:blob|raw)\/(.+)$/.exec(p);if(g)r=new URL(`https://raw.githubusercontent.com/${g[1]}/${g[2]}/${g[3]}`);else return paqMalo(/\/releases\//.test(p)?'Los archivos de “Releases” de GitHub no se pueden bajar desde el juego. Bajalo vos y abrilo con “Buscar un archivo”.':'Ese link de GitHub no lleva a un archivo.');}
  else if(h==='gist.github.com'){sitio='GitHub';const g=/^\/([\w-]+)\/([0-9a-f]{10,64})/.exec(p);if(!g)return paqMalo('Ese link de GitHub no lleva a un archivo.');r=new URL(`https://gist.githubusercontent.com/${g[1]}/${g[2]}/raw`);}
  r.hash='';return{ok:true,url:r.href,sitio};
}
const paqMalo=mal=>({mal});
async function paqBaja(url,corte,tope,avance,cache){
  const M=new AbortController(),L=PAQ_LIM;let por='',q=0;const para=t=>{por=por||t;M.abort();},oye=()=>para('Cancelado.');if(corte){if(corte.signal.aborted)throw paqMal('Cancelado.');corte.signal.addEventListener('abort',oye);}
  const mueve=()=>{clearTimeout(q);q=setTimeout(()=>para('La bajada se quedó quieta. Revisá que tengas internet y probá de nuevo.'),L.quieta);},total=setTimeout(()=>para('La bajada tardó demasiado. Probá con mejor internet.'),L.bajada);mueve();
  try{
    const r=await fetch(url,{signal:M.signal,mode:'cors',credentials:'omit',referrerPolicy:'no-referrer',cache:cache||'no-store',redirect:'follow'});if(r.url&&paqHostMalo(new URL(r.url)))throw paqMal('Ese link termina en una dirección que no se puede usar.');
    if(!r.ok)throw paqMal(r.status===404||r.status===410?'En ese link ya no hay nada.':r.status===401||r.status===403?'Ese archivo no es público. Quien lo compartió tiene que dejar que lo vea cualquiera que tenga el link.':r.status===429?'Ese sitio está recibiendo demasiados pedidos. Probá más tarde.':`El sitio respondió con un error (${r.status}).`);
    const dice=+r.headers.get('content-length')||0,pesa=()=>paqMal(`El archivo es demasiado pesado. Puede pesar hasta ${Math.round(tope/1048576)||1} MB.`);if(dice>tope)throw pesa();const P=[];let n=0;
    if(r.body&&r.body.getReader){const R=r.body.getReader();for(;;){const{done,value}=await R.read();if(done)break;n+=value.length;if(n>tope)throw pesa();P.push(value);mueve();if(avance)avance(dice?Math.min(1,n/dice):0,{fase:'bajando',bytes:n,total:dice});}}else{const b=new Uint8Array(await r.arrayBuffer());n=b.length;if(n>tope)throw pesa();P.push(b);}
    const u=new Uint8Array(n);let i=0;for(const x of P){u.set(x,i);i+=x.length;}return u;
  }catch(e){M.abort();if(e&&e.paq)throw e;throw paqMal(por||'No se pudo bajar nada de ese link. Revisá que tengas internet; algunos sitios no dejan que el juego baje archivos: en ese caso bajalo vos y abrilo con “Buscar un archivo”.');}
  finally{clearTimeout(q);clearTimeout(total);if(corte)corte.signal.removeEventListener('abort',oye);}
}
const paqParte=(f,a,b)=>f&&((p,x)=>f(a+p*(b-a),x));
async function paqDeLink(url,avance,huella){
  const d=paqLinkDirecto(url);if(d.mal)return d;const corte=paqNuevoCorte();try{const u=await paqBaja(d.url,corte,PAQ_LIM.archivo,paqParte(avance,0,.6));return await paqEntra(u,corte,paqParte(avance,.6,1),huella);}
  catch(e){if(corte.signal.aborted)return{mal:'Cancelado.',cancelado:true};if(d.sitio==='OneDrive')return paqMalo('OneDrive no dejó bajar ese archivo. Bajalo vos y abrilo con “Buscar un archivo”, o pedí que lo suban a Drive o Dropbox.');return paqDice(e);}
}
async function paqDeArchivo(f,avance){
  if(!f||typeof f.size!=='number')return paqMalo('No elegiste ningún archivo.');if(f.size>PAQ_LIM.archivo)return paqMalo(`El archivo pesa ${mbTxt(f.size)} MB. Puede pesar hasta ${Math.round(PAQ_LIM.archivo/1048576)} MB.`);const corte=paqNuevoCorte();
  let u;try{u=new Uint8Array(await f.arrayBuffer());}catch(e){return paqMalo('No se pudo leer el archivo.');}return paqEntra(u,corte,avance);
}

/* ---- la biblioteca ----  los paquetes guardados, en su propia base del teléfono: 'f' las fichas (prev) y 'd' el paquete ya limpio, como texto */
let paqDBp=null;
function paqDB(){return paqDBp||(paqDBp=new Promise((ok,mal)=>{if(!window.indexedDB)return mal(new Error('sin base'));const r=indexedDB.open('master-futbol-paquetes',1);r.onupgradeneeded=()=>{r.result.createObjectStore('f');r.result.createObjectStore('d');};r.onsuccess=()=>{const d=r.result;d.onversionchange=()=>{d.close();paqDBp=null;};d.onclose=()=>{paqDBp=null;};ok(d);};r.onerror=()=>mal(r.error);r.onblocked=()=>mal(new Error('ocupada'));}).catch(e=>{paqDBp=null;throw e;}));}
async function paqTrans(modo,fn){for(let i=0;;i++){try{const db=await paqDB();return await new Promise((ok,mal)=>{const tx=db.transaction(['f','d'],modo),q=fn(tx.objectStore('f'),tx.objectStore('d'));tx.oncomplete=()=>ok(q&&q.result);tx.onerror=tx.onabort=()=>mal(tx.error||new Error('cortada'));});}catch(e){if(i||!e||e.name!=='InvalidStateError')throw e;paqDBp=null;}}}
const paqLugar=async()=>{try{const e=await navigator.storage.estimate();return{usado:e.usage||0,libre:Math.max(0,(e.quota||0)-(e.usage||0))};}catch(e){return{usado:0,libre:Infinity};}};
// los tuyos (los del creador) y los guardados, los últimos primero. ocupado: lo que pesan en el teléfono los guardados
async function paqLista(){
  let F=[];try{F=await paqTrans('readonly',f=>f.getAll())||[];}catch(e){return paqMalo('No se pudieron leer tus paquetes guardados.');}F=F.filter(x=>x&&x.p&&!paqEsBloqueado(x.p.hu)).sort((a,b)=>b.t-a.t);let mios=[];
  try{if(typeof cdpLista==='function')for(const x of await cdpLista())mios.push({id:x.id,nombre:x.nombre,autor:x.autor||'',descripcion:'',peso:await paqPesoMio(x),paises:x.paises,torneos:x.torneos,clubes:x.clubes,jugadores:0,escudos:(x.top||[]).map(t=>t.escudo||['#'+figHex(t.c1||'#2A3F70'),'#'+figHex(t.c2||t.c1||'#A7B2C8'),({l:'l',x:'b',z:'b',m:'m',a:'h',h:'h'})[(t.k||'l')[0]]||'f']),avisos:[],hu:'',mio:true});}catch(e){}
  const l=await paqLugar();return{ok:true,lista:[...mios,...F.map(x=>x.p)],ocupado:F.reduce((s,x)=>s+(x.b||0),0),libre:l.libre};
}
const PAQ_PM=new Map();
async function paqPesoMio(x){const k=x.id+'|'+x.t;if(!PAQ_PM.has(k)){let n=0;try{const L=await cdpTrans('readonly',(p,d)=>d.getAll(IDBKeyRange.bound(x.id+'|',x.id+'|u')));for(const o of L)n+=JSON.stringify(o).length;}catch(e){}PAQ_PM.set(k,n);}return PAQ_PM.get(k);}
async function paqGuarda(prev){
  const x=PAQ.pk;if(!prev||!x||x.id!==prev.id)return paqMalo('Ese paquete ya no está abierto. Cargalo de nuevo.');
  try{const K=await paqTrans('readonly',f=>f.getAllKeys());if(K.includes(x.id))return{ok:true,id:x.id,ya:true};if(K.length>=PAQ_LIM.biblioteca)return paqMalo(`Podés guardar hasta ${PAQ_LIM.biblioteca} paquetes. Borrá alguno que no uses.`);
    const t=JSON.stringify(x.pk),b=t.length,l=await paqLugar();if(l.libre<b*2.2+2e6)return paqMalo(`No queda lugar en el teléfono: el paquete necesita unos ${mbTxt(b*2)} MB. Borrá alguno que no uses.`);await paqTrans('readwrite',(f,d)=>{d.put(t,x.id);f.put({p:clone({...prev,mio:false}),t:Date.now(),b},x.id);});
    if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(()=>{});return{ok:true,id:x.id};}
  catch(e){return paqMalo(e&&e.name==='QuotaExceededError'?'No queda lugar en el teléfono para guardar ese paquete. Borrá alguno que no uses.':'No se pudo guardar el paquete.');}
}
async function paqBorra(id){
  if(typeof id!=='string'||!id)return paqMalo('Ese paquete ya no está.');if(id[0]==='c'&&typeof cdpBorra==='function')return cdpBorra(id);
  try{await paqTrans('readwrite',(f,d)=>{f.delete(id);d.delete(id);});return{ok:true};}catch(e){return paqMalo('No se pudo borrar.');}
}
// el paquete entero, ya limpio: para jugarlo, editarlo (cdpNuevo('paquete',{pk})) o compartirlo. Lo guardado vuelve a pasar por la lista blanca
async function paqTrae(id){
  if(PAQ.pk&&PAQ.pk.id===id)return{ok:true,pk:clone(PAQ.pk.pk)};
  try{let o;if(id[0]==='c'&&typeof cdpAbre==='function'){const a=await cdpAbre(id);if(a.mal)return a;o=cdpPack();await cdpCierra();}else{const f=await paqTrans('readonly',f=>f.get(id));if(!f)return paqMalo('Ese paquete ya no está en el teléfono.');if(paqEsBloqueado(f.p.hu))return paqMalo('Ese paquete se sacó por un reporte y no se puede cargar.');const t=await paqTrans('readonly',(f,d)=>d.get(id));if(!t)return paqMalo('Ese paquete ya no está en el teléfono.');o=JSON.parse(t);}
    const{pk}=paqLimpia(o),er=validarPack(pk);if(er.length)return paqMalo(er[0]);paqTopes(pk);for(const t of pk.equipos)if(t.escudo&&!(SEG_IMG.test(t.escudo)&&t.escudo.length<2e6))delete t.escudo;return{ok:true,pk};}
  catch(e){return paqDice(e,'No se pudo abrir ese paquete. Borralo y cargalo de nuevo.');}
}
/* Empieza una partida nueva con el paquete, en el modo elegido (Simulador, Mi club o Mi jugador). La que estaba abierta queda guardada en su lugar; si algo falla, se vuelve a ella */
async function paqEmpieza(x){
  const id=typeof x==='string'?x:x&&x.id;if(!id)return paqMalo('Elegí un paquete.');if(PAQ.arranca)return paqMalo('Ya se está abriendo un paquete.');PAQ.arranca=true;
  try{
    const t=await paqTrae(id);if(t.mal)return t;const g=S.gid||'p1',sin=!!S.sinElegir,lleno=()=>paqMalo('No te queda lugar para otra partida. Borrá alguna desde Mis partidas.');
    if(!sin){if(PT.l.length>=ptLugares())return lleno();await ptNueva();if((S.gid||'p1')===g)return paqMalo('No se pudo guardar la partida actual, así que no empecé una nueva.');}
    else if(PT.l.some(p=>p.id===g)){if(PT.l.length>=ptLugares())return lleno();let k=1;while(PT.l.some(p=>p.id==='p'+k))k++;S.gid='p'+k;}
    const nueva=S.gid||'p1';
    try{const e=aplicarPack(t.pk);if(e.length)throw paqMal(e[0]);if((ui.mcModo||ui.mjModo)&&!S.jug)armarPlanteles(S);ui.pk=null;bvTermina();return{ok:true,gid:nueva};}
    catch(e){PAQ.det=String(e&&e.stack||e).slice(0,400);ESC_NUEVOS=null;PT.l=PT.l.filter(p=>p.id!==nueva);try{localStorage.setItem(PT_CLAVE,JSON.stringify(PT));}catch(q){}dbSacar('partidas',nueva).catch(()=>{});dbHacer('e','readwrite',st=>st.delete(rangoEsc(nueva))).catch(()=>{});
      const st=inicial();ptPoner(st);S.gid=nueva;armarTemporada();if(!sin)await ptAbrir(g);else{ui.modoOk=true;guardarYa();render();}return paqDice(e,'Ese paquete no se pudo abrir. Tu partida quedó como estaba.');}
  }finally{PAQ.arranca=false;}
}

/* ---- la comunidad ----  una lista chica en internet con los paquetes que el dueño aprobó (la arma comunidad.py). Cada renglón lleva la huella del archivo: si alguien lo cambia después de
   aprobado, no entra. Sacarle el renglón alcanza para que deje de ofrecerse; "bloqueadas" además impide cargarlo desde un link o de los guardados. Las partidas ya empezadas no se tocan */
const PAQ_CL='master-futbol.comunidad',PAQ_BL='master-futbol.bloqueados',paqLee=k=>{try{return JSON.parse(localStorage.getItem(k))||null;}catch(e){return null;}},paqHu=h=>typeof h==='string'&&/^[0-9a-f]{64}$/.test(h);
let PAQ_B=null;
function paqEsBloqueado(h){if(!PAQ_B){const c=paqLee(PAQ_CL),l=paqLee(PAQ_BL);PAQ_B=new Set([...paqLis(c&&c.b,5e3),...paqLis(l,5e3)].filter(paqHu));}return!!h&&PAQ_B.has(h);}
function paqFilas(o){
  o=paqObj(o);const F=[],ya=new Set();for(const r of paqLis(o.paquetes,PAQ_LIM.filas)){if(!r||typeof r!=='object'||!paqClave(r.id)||ya.has(r.id)||!paqHu(r.huella)||typeof r.link!=='string'||paqLinkDirecto(r.link).mal)continue;const n=paqTx(r.nombre,PAQ_LIM.nombre),kb=paqN(r.peso,1,PAQ_LIM.archivo,0);if(!n||!kb)continue;ya.add(r.id);
    const e=paqLis(r.muro,12).filter(m=>Array.isArray(m)&&HEX.test(m[0])&&HEX.test(m[1])&&['l','f','b','m','h'].includes(m[2])).map(m=>[m[0],m[1],m[2]]);
    F.push({id:r.id,nombre:n,autor:paqTx(r.autor,PAQ_LIM.autor),descripcion:paqTx(r.descripcion,PAQ_LIM.desc),peso:kb,paises:paqN(r.paises,0,250,0),torneos:paqN(r.torneos,0,600,0),clubes:paqN(r.clubes,0,3000,0),jugadores:paqN(r.jugadores,0,12e4,0),escudos:e,avisos:[],hu:r.huella,mio:false,link:r.link.slice(0,2000)});}
  return{F,b:paqLis(o.bloqueadas,5e3).filter(paqHu)};
}
async function paqComunidad(){
  let t;try{t=new TextDecoder().decode(await paqBaja(PAQ_COMU,null,PAQ_LIM.comunidad,null,'no-cache'));}catch(e){t=null;}
  let o=null;if(t!==null)try{o=JSON.parse(t);}catch(e){}const c=paqLee(PAQ_CL);
  if(o&&typeof o==='object'&&Array.isArray(o.paquetes)){const{F,b}=paqFilas(o);try{localStorage.setItem(PAQ_CL,JSON.stringify({o:{paquetes:o.paquetes.slice(0,PAQ_LIM.filas)},b,t:Date.now()}));}catch(e){}PAQ_B=null;PAQ.filas=F.filter(r=>!paqEsBloqueado(r.hu));return{ok:true,lista:PAQ.filas};}
  // sin internet se muestra la última que se leyó
  if(c&&c.o){PAQ.filas=paqFilas(c.o).F.filter(r=>!paqEsBloqueado(r.hu));return{ok:true,lista:PAQ.filas,vieja:true};}return paqMalo('No se pudo leer la lista. Revisá que tengas internet.');
}
async function paqDeComunidad(renglon,avance){
  const r=renglon&&(PAQ.filas||[]).find(x=>x.id===renglon.id);if(!r||paqEsBloqueado(r.hu))return paqMalo('Ese paquete ya no está en la lista.');
  const x=await paqTrans('readonly',f=>f.get(paqIdDe(r.hu))).catch(()=>null);if(x&&x.p&&x.p.hu===r.hu)return{ok:true,prev:x.p,ya:true};return paqDeLink(r.link,avance,r.hu);
}
// deja un paquete afuera en este teléfono: no se puede cargar más y se borra de los guardados
async function paqBloquea(hu){
  if(!paqHu(hu))return paqMalo('Ese paquete no se puede bloquear.');const l=paqLis(paqLee(PAQ_BL),5e3).filter(paqHu);if(!l.includes(hu))l.push(hu);try{localStorage.setItem(PAQ_BL,JSON.stringify(l));}catch(e){return paqMalo('No se pudo guardar.');}PAQ_B=null;if(PAQ.filas)PAQ.filas=PAQ.filas.filter(r=>r.hu!==hu);if(PAQ.pk&&PAQ.pk.id===paqIdDe(hu))PAQ.pk=null;await paqBorra(paqIdDe(hu));return{ok:true};
}
// arma el aviso para el dueño. No manda nada solo: abre el mail, el menú de compartir, o lo copia. No lleva nada de quien reporta
async function paqReporte(prev){
  if(!prev||!prev.nombre)return paqMalo('No hay ningún paquete para reportar.');const t=`Reporte de un paquete de Master Fútbol\nNombre: ${paqTx(prev.nombre,PAQ_LIM.nombre)}\nAutor: ${paqTx(prev.autor,PAQ_LIM.autor)||'sin nombre'}\nHuella: ${paqHu(prev.hu)?prev.hu:'sin huella'}\nQué tiene de malo: `;
  if(/^[^\s@?&]+@[^\s@?&]+$/.test(PAQ_REPORTA)){location.href=`mailto:${PAQ_REPORTA}?subject=${encodeURIComponent('Reporte de un paquete')}&body=${encodeURIComponent(t)}`;return{ok:true,como:'mail',texto:t};}if(/^https:\/\//.test(PAQ_REPORTA)){open(PAQ_REPORTA,'_blank','noopener,noreferrer');return{ok:true,como:'pagina',texto:t};}
  try{if(navigator.share){await navigator.share({text:t});return{ok:true,como:'compartido',texto:t};}}catch(e){if(e&&e.name==='AbortError')return{ok:true,como:'cancelado',texto:t};}try{await navigator.clipboard.writeText(t);return{ok:true,como:'copiado',texto:t};}catch(e){return{ok:true,como:'texto',texto:t};}
}

/* ---- lo que el paquete exportado suma ----  camiseta de cada club, colores que el juego sabía por el nombre, y los puntos de antes: así al volver a cargarlo queda igual */
function paqExtra(){
  const ki={},co={},pv={},li=new Set(S.comps.filter(c=>c.type==='liga').map(c=>c.id)),V=S.previas||(/Sudam|Mundo/.test(S.pack.nombre)?PREVIAS:{});
  for(const t of Object.values(S.teams)){if(t.sel)continue;if(!t.k){const f=t.kit||KIT_T.get(t.p+t.n)||(FRANJAS.has(t.n)?['r']:null);if(f)ki[t.id]=[f[0],...[1,2,3,4,5,6].map(i=>t.ck?'':f[i]||'')];}if(!t.c1&&COLR[t.p+t.n])co[t.id]=COLR[t.p+t.n].slice();}
  for(const l in V)if(li.has(l)&&Object.keys(V[l]).length)pv[l]=clone(V[l]);const o={};if(Object.keys(ki).length)o.camisetas=ki;if(Object.keys(co).length)o.colores_conocidos=co;if(Object.keys(pv).length)o.promedios_previos=pv;if(S.jug&&S.cre)o.crecidos=true;return o;
}
