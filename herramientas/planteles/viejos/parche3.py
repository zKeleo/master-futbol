f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# --- tabla: los partidos de playoffs (m[4]=1) y de fases que no suman (m[4]=2) no cuentan ---
rep("function tabla(ids,partidos){","function tabla(ids,partidos,todo){")
rep("    if(m[2]==null)continue;const a=R[m[0]],b=R[m[1]];if(!a||!b)continue;","    if(m[2]==null||(m[4]&&!todo))continue;const a=R[m[0]],b=R[m[1]];if(!a||!b)continue;")
rep("if(modo==='actual'&&S.se.ligas[ligaId])return posiciones(ligaId).map(r=>r.id);","if(modo==='actual'&&S.se.ligas[ligaId])return ordenFinal(ligaId);")
MOTOR=r"""/* ---------- ligas por etapas ----------
   Una liga puede tener c.etapas: una lista de partes que se juegan una atrás de la otra. Sin etapas es una liga
   común (todos contra todos). Dos tipos de etapa:
   · 'todos': todos contra todos. vueltas 1|2; zonas (cuántos grupos); reparto 'sorteo' o 'orden' (serpentina según
     quién llega mejor); puestos [[1,6],[7,10]…] arma los grupos por la tabla anual; extra (fechas entre zonas);
     entran (quiénes la juegan; si no está, todos); suma false = no cuenta para la tabla anual.
     Si las zonas son impares, los que quedan libres juegan entre sí (interzonal).
   · 'llave': eliminación directa. entran; total (completa con la tabla anual hasta ese número); iv (ida y vuelta);
     finalIV; directo [etapas]: si las ganó todas el mismo, es el ganador sin jugar.
   entran: lista de {e:'id de etapa'|'anual', desde, hasta}. Si la etapa tiene zonas, el puesto es de cada zona.
   titulo:'Torneo Apertura' = ganarla vale un título. c.campeon = id de la etapa que define al campeón, o 'anual',
   o 'titulos' (no hay campeón del año: valen los títulos de cada torneo).
   c.descenso: 'anual', 'promedio' (últimas c.promTemp temporadas) o 'mixto' (el peor promedio y después la anual). */
const etapaDe=(L,id)=>L.etapas&&L.etapas.find(e=>e.id===id);
const cuantosDe=(x,c)=>{const n=Math.max(0,(x.hasta||x.desde||1)-(x.desde||1)+1),e=c.etapas.find(q=>q.id===x.e);return n*(e&&e.tipo==='todos'?gruposDe(e,c).length:1);};
function cantEtapa(e,c){
  if(e.total)return e.total;
  if(e.puestos)return c.teams.length;
  if(!e.entran||!e.entran.length)return c.teams.length;
  return Math.min(c.teams.length,e.entran.reduce((s,x)=>s+cuantosDe(x,c),0));
}
// tamaño de cada grupo de una etapa 'todos'
function gruposDe(e,c){
  if(e.puestos)return e.puestos.map(([a,b])=>Math.max(0,Math.min(b,c.teams.length)-a+1)).filter(n=>n>1);
  const n=cantEtapa(e,c),z=Math.max(1,Math.min(e.zonas||1,Math.floor(n/2)));return tamGrupos(n,z);
}
const fechasLlave=(e,n)=>{const R=n>1?Math.ceil(Math.log2(n)):0;let k=0;for(let r=0;r<R;r++)k+=(r===R-1?e.finalIV:e.iv)?2:1;return k;};
function fechasEtapa(e,c){
  if(e.tipo==='llave')return fechasLlave(e,cantEtapa(e,c));
  const g=gruposDe(e,c);return Math.max(0,...g.map(n=>(n%2?n:n-1)*(e.vueltas===2?2:1)))+(g.length>1?(e.extra|0):0);
}
// revisa que las etapas tengan sentido; devuelve problemas en castellano
function revisarEtapas(c){
  const err=[],vistos=new Set();
  if(!Array.isArray(c.etapas))return['las etapas no son una lista'];
  for(const e of c.etapas){
    const q=`la etapa "${e&&(e.n||e.id)}"`;
    if(!e||typeof e.id!=='string'||!e.id||vistos.has(e.id)||e.id==='anual'){err.push(`${q} no tiene un id propio`);continue;}
    if(typeof e.n!=='string'||!e.n.trim())err.push(`${q} no tiene nombre`);
    if(e.tipo!=='todos'&&e.tipo!=='llave')err.push(`${q} tiene un tipo que no existe`);
    if(e.tipo==='llave'&&!(e.entran&&e.entran.length))err.push(`${q} no dice quiénes entran`);
    for(const x of e.entran||[])if(!x||(x.e!=='anual'&&!vistos.has(x.e)))err.push(`${q} toma equipos de una etapa que no se jugó antes`);
    for(const d of e.directo||[])if(!vistos.has(d))err.push(`${q} mira una etapa que no se jugó antes`);
    vistos.add(e.id);
  }
  if(!c.etapas.some(e=>e&&e.tipo==='todos'))err.push('hace falta al menos una etapa de todos contra todos');
  if(c.campeon&&!['anual','titulos'].includes(c.campeon)&&!vistos.has(c.campeon))err.push('el campeón sale de una etapa que no existe');
  return err;
}
function armarEtapas(c){
  const L={teams:c.teams.slice(),rounds:[],baja:null,etapas:[],campeon:c.campeon||'anual'};
  for(const e of c.etapas){const n=fechasEtapa(e,c),desde=L.rounds.length;for(let i=0;i<n;i++)L.rounds.push([]);L.etapas.push({...clone(e),desde,hasta:desde+n,n0:cantEtapa(e,c)});}
  return L;
}
const rondasDe=(L,e)=>L.rounds.slice(e.desde,e.hasta);
const anualDe=(L,oc)=>tabla(L.teams,oc?L.rounds.flat().filter(m=>!oc.has(m)):L.rounds.flat());
// tablas de una etapa, una por zona. Si arrastra puntos (puestos), se ordena con la anual
function tablasEtapa(L,e,oc){
  if(e.tipo!=='todos'||!e.grupos)return[];
  if(e.puestos){const an=anualDe(L,oc);return e.grupos.map(g=>an.filter(r=>g.includes(r.id)));}
  const ms=rondasDe(L,e).flat().filter(m=>!oc||!oc.has(m));return e.grupos.map(g=>tabla(g,ms,true));
}
// los que ocupan ciertos puestos en una etapa ya jugada; con zonas, 1.º de cada una, 2.º de cada una…
function puestosDe(L,x){
  const a=x.desde||1,b=x.hasta||a;
  if(x.e==='anual')return anualDe(L).slice(a-1,b).map(r=>r.id);
  const e=etapaDe(L,x.e);if(!e)return[];
  if(e.tipo==='llave')return[e.gana,e.sub].filter(Boolean).slice(a-1,b);
  const ts=tablasEtapa(L,e),o=[];for(let i=a-1;i<b;i++)for(const t of ts)if(t[i])o.push(t[i].id);return o;
}
function entrantes(L,e){
  if(!e.entran||!e.entran.length)return L.teams.slice();
  const o=[];for(const x of e.entran)for(const t of puestosDe(L,x))if(!o.includes(t))o.push(t);
  if(e.total)for(const r of anualDe(L)){if(o.length>=e.total)break;if(!o.includes(r.id))o.push(r.id);}
  return o;
}
function empezarEtapa(L,e){
  e.empezo=true;
  if(e.tipo==='llave'){
    if(e.directo&&e.directo.length){const g=[...new Set(e.directo.map(d=>puestosDe(L,{e:d,desde:1})[0]))];if(g.length===1&&g[0]){e.gana=g[0];e.dir=1;return;}}
    const ts=entrantes(L,e);e.teams=ts;if(ts.length<2){e.gana=ts[0]||null;e.dir=1;return;}
    e.cup={def:{formato:'eliminacion',cruces:e.cruces||'posicion',fuentes:[]},teams:ts,seed:{},ko:[],plan:{R:Math.ceil(Math.log2(ts.length))}};
    llaveRonda(L,e,0);return;
  }
  const ts=entrantes(L,e),mitad=e.vueltas===2,tag=e.suma===false?2:0;let gs;
  if(e.puestos){const an=anualDe(L).map(r=>r.id);gs=e.puestos.map(([a,b])=>an.slice(a-1,b)).filter(g=>g.length>1);}
  else{
    const z=Math.max(1,Math.min(e.zonas||1,Math.floor(ts.length/2)));gs=Array.from({length:z},()=>[]);
    if(z===1)gs[0]=ts.slice();
    else{
      // por sorteo: bombos según el nivel (los grandes quedan repartidos). Por orden: 1 a una zona, 2 y 3 a la otra, 4…
      const ord=e.reparto==='orden'?ts:ts.slice().sort((a,b)=>S.teams[b].lv-S.teams[a].lv);
      for(let i=0;i<ord.length;i+=z){let b=ord.slice(i,i+z);if(e.reparto==='orden'){if((i/z)%2)b.reverse();}else b=shuffle(b);
        const ops=gs.map((_,k)=>k).sort((p,q)=>gs[p].length-gs[q].length||p-q);b.forEach((t,k)=>gs[b.length===z?k:ops[k]].push(t));}
      // cada zona tiene que tener el tamaño previsto
      const tam=tamGrupos(ts.length,z).sort((a,b)=>b-a);gs.sort((a,b)=>b.length-a.length);
      for(let i=0;i<z;i++)while(gs[i].length>tam[i]){const j=gs.findIndex((g,k)=>g.length<tam[k]);if(j<0)break;gs[j].push(gs[i].pop());}
    }
  }
  e.grupos=gs;
  const rs=gs.map(g=>todosContraTodos(g,false));
  // si hay dos zonas y sobra uno en cada una, los libres se cruzan
  const largo=Math.max(...rs.map(r=>r.length)),ida=Array.from({length:largo},(_,i)=>{
    const ms=rs.flatMap(r=>r[i]||[]),libres=gs.map((g,k)=>rs[k][i]?g.find(t=>!rs[k][i].some(m=>m[0]===t||m[1]===t)):null).filter(Boolean);
    for(let k=0;k+1<libres.length;k+=2){const[a,b]=i%2?[libres[k+1],libres[k]]:[libres[k],libres[k+1]];ms.push([a,b,null,null]);}
    return ms;});
  const fechas=mitad?[...ida,...ida.map(r=>r.map(([a,b])=>[b,a,null,null]))]:ida;
  // fechas extra entre zonas: primero los clásicos que quedaron separados
  if(gs.length>1)for(let k=0;k<(e.extra|0);k++){
    const A=shuffle(gs.slice(0,Math.ceil(gs.length/2)).flat()),B=shuffle(gs.slice(Math.ceil(gs.length/2)).flat()),ms=[],us=new Set();
    if(!k)for(const a of A){const b=B.find(b=>!us.has(b)&&clasicoNombre(a,b));if(b){us.add(a);us.add(b);ms.push([a,b,null,null]);}}
    for(const a of A){if(us.has(a))continue;const b=B.find(b=>!us.has(b));if(!b)break;us.add(a);us.add(b);ms.push(k%2?[b,a,null,null]:[a,b,null,null]);}
    fechas.push(ms);
  }
  for(let i=0;i<fechas.length&&e.desde+i<e.hasta;i++)L.rounds[e.desde+i]=fechas[i].map(m=>tag?[...m.slice(0,4),tag]:m);
}
// arma los partidos de una ronda de la llave (ida, y vuelta si tiene)
function llaveRonda(L,e,r){
  const ro=e.cup.ko[r]=armarRonda(e.cup,r),fin=r===e.cup.plan.R-1,iv=fin?e.finalIV:e.iv;
  let f=e.desde;for(let k=0;k<r;k++)f+=(k===e.cup.plan.R-1?e.finalIV:e.iv)?2:1;
  ro.f=f;ro.iv=!!iv;
  const js=ro.ties.filter(t=>!t.bye);
  if(iv){L.rounds[f]=js.map(t=>[t.b,t.a,null,null,1]);L.rounds[f+1]=js.map(t=>[t.a,t.b,null,null,1]);}
  else L.rounds[f]=js.map(t=>[t.a,t.b,null,null,1,fin&&!e.local?1:0]);
}
// después de cada fecha: cierra la ronda de la llave, cierra la etapa y deja armada la siguiente
function avanzarEtapas(L,f){
  for(let i=0;i<L.etapas.length;i++){
    const e=L.etapas[i];
    if(e.empezo&&!e.cerro&&e.tipo==='llave'&&e.cup){
      const r=e.cup.ko.length-1,ro=e.cup.ko[r],ult=ro.f+(ro.iv?1:0);
      if(f===ult+1){
        const js=ro.ties.filter(t=>!t.bye);
        js.forEach((t,k)=>{const x=L.rounds[ro.f][k],y=ro.iv?L.rounds[ro.f+1][k]:null;
          t.legs=y?[[x[3],x[2]],[y[2],y[3]]]:[[x[2],x[3]]];
          const A=t.legs.reduce((s,l)=>s+l[0],0),B=t.legs.reduce((s,l)=>s+l[1],0);
          if(A!==B)t.w=A>B?t.a:t.b;else{const pa=.5+(S.teams[t.a].lv-S.teams[t.b].lv)/400,ga=Math.random()<pa,p=3+Math.floor(Math.random()*3),q=Math.max(0,p-1-Math.floor(Math.random()*2));t.w=ga?t.a:t.b;t.pen=ga?[p,q]:[q,p];}});
        if(r===e.cup.plan.R-1){const t=js[0];e.gana=t.w;e.sub=t.w===t.a?t.b:t.a;}
        else llaveRonda(L,e,r+1);
      }
    }
    if(e.empezo&&!e.cerro&&f>=e.hasta){e.cerro=true;if(e.tipo==='todos'){const ts=tablasEtapa(L,e);if(ts.length===1||e.puestos)e.gana=ts[0][0]&&ts[0][0].id;}}
    const sig=L.etapas[i+1];if(e.cerro&&sig&&!sig.empezo)empezarEtapa(L,sig);
    if(sig&&sig.dir&&sig.gana&&!sig.cerro&&f>=sig.hasta)sig.cerro=true;
  }
}
// quién es campeón y con qué título: [[nombre del título, equipo], …]
function titulosLiga(L){
  if(!L.etapas)return null;
  const o=L.etapas.filter(e=>e.titulo&&e.gana&&e.cerro).map(e=>[e.titulo,e.gana]);
  if(L.campeon!=='titulos'){const e=etapaDe(L,L.campeon),g=L.campeon==='anual'?(L.etapas.every(x=>x.cerro)?(baseFinal(L)[0]):null):e&&e.cerro?e.gana:null;if(g&&!(e&&e.titulo))o.push(['Campeón',g]);}
  return o;
}
// orden sin contar títulos: la anual, o los grupos por puestos uno abajo del otro
function baseFinal(L){
  const an=anualDe(L).map(r=>r.id),p=L.etapas&&[...L.etapas].reverse().find(e=>e.puestos&&e.grupos);
  if(!p)return an;const o=p.grupos.flatMap(g=>an.filter(t=>g.includes(t)));return[...o,...an.filter(t=>!o.includes(t))];
}
// orden definitivo de la liga: campeón, los que ganaron torneos, el otro finalista y después la tabla
function ordenFinal(id){
  const L=S.se.ligas[id];if(!L.etapas)return posiciones(id).map(r=>r.id);
  const base=baseFinal(L),T=titulosLiga(L),o=[],add=t=>{if(t&&!o.includes(t))o.push(t);};
  const c=T.find(x=>x[0]==='Campeón')||(etapaDe(L,L.campeon)&&T.find(x=>x[0]===etapaDe(L,L.campeon).titulo));if(c)add(c[1]);
  else T.map(x=>x[1]).sort((a,b)=>T.filter(x=>x[1]===b).length-T.filter(x=>x[1]===a).length||base.indexOf(a)-base.indexOf(b)).forEach(add);
  const e=etapaDe(L,L.campeon);if(e&&e.sub)add(e.sub);T.map(x=>x[1]).forEach(add);
  base.forEach(add);return o;
}
// promedio de puntos por partido en las últimas temporadas de esta liga
function promedios(id){
  const L=S.se.ligas[id],d=comp(id),k=Math.max(1,(d&&d.promTemp)||3),ant=S.hist.filter(h=>h.year<S.se.year&&h.year>S.se.year-k&&h.ligas[id]).map(h=>h.ligas[id].tabla);
  return anualDe(L).map(r=>{let p=r.pts,j=r.pj;for(const t of ant){const x=t.find(y=>y[0]===r.id);if(x){p+=x[1];j+=x[2]+x[3]+x[4];}}return{id:r.id,pts:p,pj:j,prom:j?p/j:0};}).sort((a,b)=>b.prom-a.prom);
}
// del mejor al peor para el descenso: los últimos son los que bajan
function ordenDescenso(id){
  const d=comp(id),L=S.se.ligas[id],q=d&&d.descenso,base=L.etapas?baseFinal(L):posiciones(id).map(r=>r.id);
  if(!q||q==='anual')return base;
  const pr=promedios(id).map(r=>r.id);if(q==='promedio')return pr;
  const peor=pr[pr.length-1];return[...base.filter(t=>t!==peor),peor];
}
// ganadores de una liga ya terminada (uno por título)
const campeonesDe=l=>l.camp&&l.camp.length?l.camp.map(x=>x[1]):l.tabla[0]?[l.tabla[0][0]]:[];

"""
rep("function goleada(cid,h,a,gh,ga){",MOTOR+"function goleada(cid,h,a,gh,ga){")
rep("if(c.teams.length<2)continue;const rounds=todosContraTodos(c.teams,c.formato==='iv');","if(c.teams.length<2)continue;if(c.etapas&&c.etapas.length&&c.teams.length>=4&&!revisarEtapas(c).length){const L=se.ligas[c.id]=armarEtapas(c);L.baja=c.baja?clone(c.baja):null;empezarEtapa(L,L.etapas[0]);se.L=Math.max(se.L,L.rounds.length);continue;}\n    const rounds=todosContraTodos(c.teams,c.formato==='iv');")
rep("if(r)r.forEach(m=>{[m[2],m[3]]=jugar(m[0],m[1]);goleada(id,...m);});}\n","if(r)r.forEach(m=>{[m[2],m[3]]=jugar(m[0],m[1],m[5]);goleada(id,...m);});if(se.ligas[id].etapas)avanzarEtapas(se.ligas[id],f);}\n")
rep("const d=comp(id),t=posiciones(id);h.ligas[id]={name:","const d=comp(id),Lx=se.ligas[id],t0=posiciones(id),ox=Lx.etapas?ordenFinal(id):null,t=ox?ox.map(k=>t0.find(r=>r.id===k)):t0;h.ligas[id]={name:")
rep("asc:[],desc:[]};}\n","asc:[],desc:[]};if(Lx.etapas)h.ligas[id].camp=titulosLiga(Lx);}\n")
rep("    const bajan=new Set(D?tu.slice(-D):[])","    const bajan=new Set(D?ordenDescenso(up.id).slice(-D):[])")
rep("...Object.values(h.ligas).map(l=>l.tabla[0]&&l.tabla[0][0])","...Object.values(h.ligas).flatMap(campeonesDe)",2)
rep("for(const id in h.ligas)add(h.ligas[id].tabla[0]&&h.ligas[id].tabla[0][0],id,h.year);","for(const id in h.ligas)for(const c of campeonesDe(h.ligas[id]))add(c,id,h.year);")
rep("if(!x)continue;const c=copa?x.champ:x.tabla[0][0];cuenta[c]=(cuenta[c]||0)+1;filas.push({y:s.year,c,n:cuenta[c],sub:copa?x.sub:(x.tabla[1]||[])[0],det:copa?x.fin:x.tabla[0][1]+' pts',gol:s.gol&&s.gol[id]});}",
"if(!x)continue;for(const[ti,c]of copa?[['',x.champ]]:x.camp&&x.camp.length?x.camp:[['',x.tabla[0][0]]]){cuenta[c]=(cuenta[c]||0)+1;const fila=copa?null:x.tabla.find(r=>r[0]===c);filas.push({y:s.year,c,n:cuenta[c],sub:copa?x.sub:x.camp&&x.camp.length>1?null:(x.tabla.find(r=>r[0]!==c)||[])[0],det:copa?x.fin:x.camp&&x.camp.length>1?ti:fila?fila[1]+' pts':'',gol:s.gol&&s.gol[id]});}}")
# validación de paquetes
rep("      if(c.baja!=null&&(typeof c.baja!=='object'","      if(c.etapas!=null)for(const m of revisarEtapas(c))e(`En la liga ${q}, ${m}.`);\n      if(c.baja!=null&&(typeof c.baja!=='object'")
open(f,'w').write(s)
