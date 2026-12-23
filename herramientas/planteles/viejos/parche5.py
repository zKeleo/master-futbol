f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# ---- tabla con reglas propias ----
i=s.index("function tabla(ids,partidos,todo){");j=s.index("const cmpFila=")
s=s[:i]+"""// reg (opcional): {p:[ganado, empatado, perdido], d:'dg'|'victorias'|'entre'} = puntos por partido y cómo se desempata
function tabla(ids,partidos,todo,reg){
  const[pg,pe,pp]=reg&&reg.p||[3,1,0],R={};ids.forEach(id=>R[id]={id,pj:0,g:0,e:0,p:0,gf:0,gc:0,pts:0,f:[]});
  for(const m of partidos){
    if(m[2]==null||(m[4]&&!todo))continue;const a=R[m[0]],b=R[m[1]];if(!a||!b)continue;
    a.pj++;b.pj++;a.gf+=m[2];a.gc+=m[3];b.gf+=m[3];b.gc+=m[2];
    if(m[2]>m[3]){a.g++;b.p++;a.pts+=pg;b.pts+=pp;a.f.push('G');b.f.push('P');}
    else if(m[2]<m[3]){b.g++;a.p++;b.pts+=pg;a.pts+=pp;b.f.push('G');a.f.push('P');}
    else{a.e++;b.e++;a.pts+=pe;b.pts+=pe;a.f.push('E');b.f.push('E');}
  }
  const t=Object.values(R).sort(cmpFila),d=reg&&reg.d;
  if(d==='victorias')return t.sort((a,b)=>b.pts-a.pts||b.g-a.g||cmpFila(a,b));
  if(d==='entre'){const o=[];for(let i=0;i<t.length;){let j=i+1;while(j<t.length&&t[j].pts===t[i].pts)j++;const g=t.slice(i,j);
    if(g.length>1&&g[0].pj){const x=tabla(g.map(r=>r.id),partidos,todo,{p:reg.p}),k=id=>x.findIndex(r=>r.id===id),v=id=>x[k(id)];g.sort((a,b)=>v(b.id).pts-v(a.id).pts||(v(b.id).gf-v(b.id).gc)-(v(a.id).gf-v(a.id).gc)||cmpFila(a,b));}
    o.push(...g);i=j;}return o;}
  return t;
}
"""+s[j:]
rep("return tabla(L.teams,L.rounds.flat());};\nfunction","return tabla(L.teams,L.rounds.flat(),false,L.reg);};\nfunction") if s.count("return tabla(L.teams,L.rounds.flat());};\nfunction") else rep("const posiciones=id=>{const L=S.se.ligas[id];return tabla(L.teams,L.rounds.flat());};","const posiciones=id=>{const L=S.se.ligas[id];return tabla(L.teams,L.rounds.flat(),false,L.reg);};")
# ---- motor ----
i=s.index("/* ---------- ligas por etapas ----------");j=s.index("// quién es campeón y con qué título")
M=r"""/* ---------- ligas por etapas ----------
   Una liga puede tener c.etapas: una lista de partes que se juegan una atrás de la otra. Sin etapas es una liga
   común (todos contra todos). Dos tipos de etapa:
   · 'todos': todos contra todos. vueltas 1 a 4; partidos (fase liga: cada uno juega solo esa cantidad);
     zonas (cuántos grupos); reparto 'sorteo' o 'orden' (serpentina según quién llega mejor); extra (fechas entre
     zonas); cruza (con zonas impares, los que quedan libres juegan entre sí); entran (quiénes; si no está, todos);
     suma false = no cuenta para la tabla anual. puestos [[1,6],[7,10]…] arma los grupos por la tabla anual, con
     arrastra 'todo' (por defecto), 'mitad' o 'nada' de los puntos.
   · 'llave': eliminación directa. entran (si no está, todos); total (completa con la tabla anual hasta ese número);
     iv / finalIV (ida y vuelta) o mejor / mejorF (serie al mejor de 3, 5 o 7); golVis (gol de visitante);
     tercero (partido por el tercer puesto); cruces 'posicion' o 'sorteo'; rondas (jugar solo las primeras: quedan
     varios ganadores); directo [etapas]: si las ganó todas el mismo, es el ganador sin jugar.
   entran: lista de {e:'id de etapa'|'anual', desde, hasta, mejores}. Si la etapa tiene zonas, el puesto es de cada
   zona, y mejores = solo los mejores tantos de esos puestos (los mejores terceros). En una llave el puesto 1 es el
   ganador, el 2 el otro finalista, y siguen los que quedaron más cerca; con rondas, primero los que pasaron.
   titulo:'Torneo Apertura' = ganarla vale un título. c.campeon = id de la etapa que define al campeón, o 'anual',
   o 'titulos' (no hay campeón del año: valen los títulos de cada torneo).
   c.descenso: 'anual', 'promedio' (últimas c.promTemp temporadas) o 'mixto' (el peor promedio y después la anual).
   c.puntos [3,1,0] y c.desempate 'dg' | 'victorias' | 'entre' valen para toda la liga. */
const etapaDe=(L,id)=>L.etapas&&L.etapas.find(e=>e.id===id);
const cuantosDe=(x,c)=>{const n=Math.max(0,(x.hasta||x.desde||1)-(x.desde||1)+1),e=c.etapas.find(q=>q.id===x.e),t=n*(e&&e.tipo==='todos'?gruposDe(e,c).length:1);return x.mejores?Math.min(t,x.mejores):t;};
function cantEtapa(e,c){
  if(e.total)return Math.min(c.teams.length,e.total);
  if(e.puestos)return c.teams.length;
  if(!e.entran||!e.entran.length)return c.teams.length;
  return Math.min(c.teams.length,e.entran.reduce((s,x)=>s+cuantosDe(x,c),0));
}
// tamaño de cada grupo de una etapa 'todos'
function gruposDe(e,c){
  if(e.puestos)return e.puestos.map(([a,b])=>Math.max(0,Math.min(b,c.teams.length)-a+1)).filter(n=>n>1);
  const n=cantEtapa(e,c),z=Math.max(1,Math.min(e.zonas||1,Math.floor(n/2)));return tamGrupos(n,z);
}
const rondasLl=n=>n>1?Math.ceil(Math.log2(n)):0;
const rondasJug=(e,R)=>Math.min(R,e.rondas||R);
const partidosRonda=(e,r,R)=>r===R-1?(e.mejorF||(e.finalIV?2:1)):(e.mejor||(e.iv?2:1));
const fechasLlave=(e,n)=>{const R=rondasLl(n),J=rondasJug(e,R);let k=0;for(let r=0;r<J;r++)k+=partidosRonda(e,r,R);return k;};
function fechasEtapa(e,c){
  if(e.tipo==='llave')return fechasLlave(e,cantEtapa(e,c));
  const g=gruposDe(e,c),rueda=n=>n%2?n:n-1;
  if(e.partidos)return Math.max(0,...g.map(n=>Math.min(e.partidos,rueda(n))));
  return Math.max(0,...g.map(n=>rueda(n)*(e.vueltas||1)))+(g.length>1?(e.extra|0):0);
}
// revisa que las etapas tengan sentido; devuelve problemas en castellano
function revisarEtapas(c){
  const err=[],vistos=new Set();
  if(!Array.isArray(c.etapas)||!c.etapas.length)return['no tiene ninguna etapa'];
  for(const e of c.etapas){
    const q=`la etapa “${e&&(e.n||e.id)}”`;
    if(!e||typeof e.id!=='string'||!e.id||vistos.has(e.id)||e.id==='anual'){err.push(`${q} no tiene un id propio`);continue;}
    if(typeof e.n!=='string'||!e.n.trim())err.push(`${q} no tiene nombre`);
    if(e.tipo!=='todos'&&e.tipo!=='llave')err.push(`${q} tiene un tipo que no existe`);
    if(e.puestos&&!Array.isArray(e.puestos))err.push(`${q} no dice cómo se parte la tabla`);
    for(const x of e.entran||[])if(!x||(x.e!=='anual'&&!vistos.has(x.e)))err.push(`${q} toma equipos de una etapa que no se jugó antes`);
    for(const d of e.directo||[])if(!vistos.has(d))err.push(`${q} mira una etapa que no se jugó antes`);
    vistos.add(e.id);
  }
  if(!err.length)for(const e of c.etapas)if(cantEtapa(e,c)<2||(e.tipo==='todos'&&!gruposDe(e,c).length))err.push(`en la etapa “${e.n}” entra menos de dos equipos`);
  if(c.campeon&&!['anual','titulos'].includes(c.campeon)&&!vistos.has(c.campeon))err.push('el campeón sale de una etapa que no existe');
  return err;
}
function armarEtapas(c){
  const L={teams:c.teams.slice(),rounds:[],baja:null,etapas:[],campeon:c.campeon||'anual'};
  for(const e of c.etapas){const n=fechasEtapa(e,c),desde=L.rounds.length;for(let i=0;i<n;i++)L.rounds.push([]);L.etapas.push({...clone(e),desde,hasta:desde+n,n0:cantEtapa(e,c)});}
  return L;
}
const hayAnual=L=>L.etapas.some(e=>e.tipo==='todos'&&e.suma!==false);
const rondasDe=(L,e)=>L.rounds.slice(e.desde,e.hasta);
const anualDe=(L,oc)=>tabla(L.teams,oc?L.rounds.flat().filter(m=>!oc.has(m)):L.rounds.flat(),false,L.reg);
// tablas de una etapa, una por zona
function tablasEtapa(L,e,oc){
  if(e.tipo!=='todos'||!e.grupos)return[];
  const ve=m=>!oc||!oc.has(m);
  if(e.puestos){
    if(!e.arrastra||e.arrastra==='todo'){const an=anualDe(L,oc);return e.grupos.map(g=>an.filter(r=>g.includes(r.id)));}
    const ms=rondasDe(L,e).flat().filter(ve),pre=tabla(L.teams,L.rounds.slice(0,e.desde).flat(),false,L.reg),mit=e.arrastra==='mitad';
    return e.grupos.map(g=>tabla(g,ms,true,L.reg).map(r=>{const p=pre.find(x=>x.id===r.id);return mit&&p?{...r,pj:r.pj+p.pj,g:r.g+p.g,e:r.e+p.e,p:r.p+p.p,gf:r.gf+p.gf,gc:r.gc+p.gc,pts:r.pts+Math.ceil(p.pts/2),f:[...p.f,...r.f]}:r;}).sort(cmpFila));
  }
  const ms=rondasDe(L,e).flat().filter(ve);
  if(e.grupos.length===1)return[tabla(e.grupos[0],ms,true,L.reg)];
  const t=tabla(e.grupos.flat(),ms,true,L.reg);return e.grupos.map(g=>t.filter(r=>g.includes(r.id)));
}
// orden de una llave: ganador, finalista, tercero… Con rondas limitadas, primero los que pasaron
function rankLlave(e){
  if(!e.cup)return[e.gana,e.sub].filter(Boolean);
  const o=[],add=t=>{if(t&&!o.includes(t))o.push(t);},sd=(a,b)=>e.cup.seed[a]-e.cup.seed[b],ko=e.cup.ko;
  const u=ko[ko.length-1];if(u)u.ties.map(t=>t.w).filter(Boolean).sort(sd).forEach(add);
  if(u&&e.cup.ter&&e.cup.ter.w){u.ties.flatMap(t=>[t.a,t.b]).forEach(add);add(e.cup.ter.w);add(e.cup.ter.w===e.cup.ter.a?e.cup.ter.b:e.cup.ter.a);}
  for(let r=ko.length-1;r>=0;r--)ko[r].ties.filter(t=>!t.bye).map(t=>t.w===t.a?t.b:t.a).sort(sd).forEach(add);
  return o;
}
// los que ocupan ciertos puestos en una etapa ya jugada; con zonas, 1.º de cada una, 2.º de cada una…
function puestosDe(L,x){
  const a=x.desde||1,b=x.hasta||a;
  if(x.e==='anual')return anualDe(L).slice(a-1,b).map(r=>r.id);
  const e=etapaDe(L,x.e);if(!e)return[];
  if(e.tipo==='llave')return rankLlave(e).slice(a-1,b);
  const ts=tablasEtapa(L,e),o=[];for(let i=a-1;i<b;i++)for(const t of ts)if(t[i])o.push(t[i]);
  if(x.mejores&&o.length>x.mejores)return o.sort((p,q)=>q.pts/(q.pj||1)-p.pts/(p.pj||1)||(q.gf-q.gc)-(p.gf-p.gc)||q.gf-p.gf).slice(0,x.mejores).map(r=>r.id);
  return o.map(r=>r.id);
}
function entrantes(L,e){
  if((!e.entran||!e.entran.length)&&!e.total)return e.tipo==='llave'?(hayAnual(L)&&e.desde?anualDe(L).map(r=>r.id):L.teams.slice().sort((a,b)=>S.teams[b].lv-S.teams[a].lv)):L.teams.slice();
  const o=[];for(const x of e.entran||[])for(const t of puestosDe(L,x))if(!o.includes(t))o.push(t);
  if(e.total)for(const r of anualDe(L)){if(o.length>=e.total)break;if(!o.includes(r.id))o.push(r.id);}
  return o;
}
function empezarEtapa(L,e){
  e.empezo=true;
  if(e.tipo==='llave'){
    if(e.directo&&e.directo.length){const g=[...new Set(e.directo.map(d=>puestosDe(L,{e:d,desde:1})[0]))];if(g.length===1&&g[0]){e.gana=g[0];e.dir=1;return;}}
    const ts=entrantes(L,e);e.teams=ts;if(ts.length<2){e.gana=ts[0]||null;e.dir=1;return;}
    e.cup={def:{formato:'eliminacion',cruces:e.cruces||'posicion',fuentes:[]},teams:ts,seed:{},ko:[],plan:{R:rondasLl(ts.length)}};
    llaveRonda(L,e,0);return;
  }
  const ts=entrantes(L,e),tag=e.suma===false||(e.puestos&&e.arrastra&&e.arrastra!=='todo')?2:0;let gs;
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
  const rs=gs.map(g=>todosContraTodos(g,false)),largo=Math.max(...rs.map(r=>r.length));
  const ida=Array.from({length:largo},(_,i)=>{
    const ms=rs.flatMap(r=>r[i]||[]),libres=gs.map((g,k)=>rs[k][i]?g.find(t=>!rs[k][i].some(m=>m[0]===t||m[1]===t)):null).filter(Boolean);
    if(e.cruza)for(let k=0;k+1<libres.length;k+=2){const[a,b]=i%2?[libres[k+1],libres[k]]:[libres[k],libres[k+1]];ms.push([a,b,null,null]);}
    return ms;});
  const fechas=[];
  if(e.partidos)fechas.push(...ida.slice(0,e.partidos));
  else for(let v=0;v<(e.vueltas||1);v++)fechas.push(...ida.map(r=>r.map(([a,b])=>v%2?[b,a,null,null]:[a,b,null,null])));
  // fechas extra entre zonas: primero los clásicos que quedaron separados
  if(gs.length>1&&!e.partidos)for(let k=0;k<(e.extra|0);k++){
    const A=shuffle(gs.slice(0,Math.ceil(gs.length/2)).flat()),B=shuffle(gs.slice(Math.ceil(gs.length/2)).flat()),ms=[],us=new Set();
    if(!k)for(const a of A){const b=B.find(b=>!us.has(b)&&clasicoNombre(a,b));if(b){us.add(a);us.add(b);ms.push([a,b,null,null]);}}
    for(const a of A){if(us.has(a))continue;const b=B.find(b=>!us.has(b));if(!b)break;us.add(a);us.add(b);ms.push(k%2?[b,a,null,null]:[a,b,null,null]);}
    fechas.push(ms);
  }
  for(let i=0;i<fechas.length&&e.desde+i<e.hasta;i++)L.rounds[e.desde+i]=fechas[i].map(m=>tag?[...m.slice(0,4),tag]:m);
}
// quién es local en cada partido de una serie: true = el mejor ubicado (a)
const LOCAL_SERIE={1:[1],2:[0,1],3:[1,0,1],5:[1,1,0,0,1],7:[1,1,0,0,1,0,1]};
// pone en el calendario el partido j de los cruces que siguen abiertos. t.ix guarda en qué lugar de cada fecha quedó
function llavePartido(L,e,ro,j){
  const fin=ro.fin&&ro.n===1&&!e.local?1:0,loc=(LOCAL_SERIE[ro.n]||[1])[j],ms=[];
  const cruces=ro.ties.filter(t=>!t.bye&&!t.w);
  if(e.cup.ter&&ro.fin&&j===0)cruces.push(e.cup.ter);
  for(const t of cruces){(t.ix=t.ix||[])[j]=ms.length;const ter=t===e.cup.ter;ms.push(loc||ter?[t.a,t.b,null,null,1,ter?1:fin]:[t.b,t.a,null,null,1]);}
  L.rounds[ro.f+j]=ms;
}
function llaveRonda(L,e,r){
  const R=e.cup.plan.R,ro=e.cup.ko[r]=armarRonda(e.cup,r);
  let f=e.desde;for(let k=0;k<r;k++)f+=partidosRonda(e,k,R);
  ro.f=f;ro.n=partidosRonda(e,r,R);ro.fin=r===R-1;
  if(ro.fin&&e.tercero&&r>0){const p=e.cup.ko[r-1].ties.filter(t=>!t.bye).map(t=>t.w===t.a?t.b:t.a);if(p.length===2)e.cup.ter={a:p[0],b:p[1],legs:[],w:null,pen:null};}
  // ida y vuelta: las dos fechas se conocen desde el principio
  llavePartido(L,e,ro,0);if(ro.n===2)llavePartido(L,e,ro,1);
}
const penales=(a,b)=>{const ga=Math.random()<.5+(S.teams[a].lv-S.teams[b].lv)/400,p=3+Math.floor(Math.random()*3),q=Math.max(0,p-1-Math.floor(Math.random()*2));return{w:ga?a:b,pen:ga?[p,q]:[q,p]};};
// goles del cruce t en el partido j, vistos desde t.a
const golesCruce=(L,ro,t,j)=>{const m=t.ix&&t.ix[j]!=null&&L.rounds[ro.f+j]&&L.rounds[ro.f+j][t.ix[j]];return m&&m[2]!=null?(m[0]===t.a?[m[2],m[3]]:[m[3],m[2]]):null;};
function cerrarCruce(L,e,ro,t,j,solo){
  const g=golesCruce(L,ro,t,j);if(!g)return;t.legs[j]=g;
  if(solo||ro.n===1){if(g[0]!==g[1])t.w=g[0]>g[1]?t.a:t.b;else Object.assign(t,penales(t.a,t.b));return;}
  if(ro.n===2){if(j<1)return;const[x,y]=t.legs,A=x[0]+y[0],B=x[1]+y[1];
    if(A!==B)t.w=A>B?t.a:t.b;else if(e.golVis&&x[0]!==y[1]){t.w=x[0]>y[1]?t.a:t.b;t.gv=1;}else Object.assign(t,penales(t.a,t.b));return;}
  // serie: cada partido tiene ganador (con penales si empatan) y se termina cuando uno llega a la mitad más uno
  const gana=g[0]!==g[1]?(g[0]>g[1]?t.a:t.b):penales(t.a,t.b).w;t.sr=t.sr||[0,0];t.sr[gana===t.a?0:1]++;
  const ya=(ro.n+1)/2;if(t.sr[0]>=ya)t.w=t.a;else if(t.sr[1]>=ya)t.w=t.b;
}
// después de cada fecha: resuelve cruces, cierra la ronda y la etapa, y deja armada la siguiente
function avanzarEtapas(L,f){
  for(let i=0;i<L.etapas.length;i++){
    const e=L.etapas[i];
    if(e.empezo&&!e.cerro&&e.tipo==='llave'&&e.cup){
      const r=e.cup.ko.length-1,ro=e.cup.ko[r],j=f-1-ro.f;
      if(j>=0&&j<ro.n){
        ro.ties.forEach(t=>{if(!t.bye&&!t.w)cerrarCruce(L,e,ro,t,j);});
        if(e.cup.ter&&ro.fin&&j===0)cerrarCruce(L,e,ro,e.cup.ter,0,true);
        if(j<ro.n-1&&ro.n>2)llavePartido(L,e,ro,j+1);
        if(j===ro.n-1){
          if(r===e.cup.plan.R-1){const t=ro.ties.find(t=>!t.bye)||ro.ties[0];e.gana=t.w;e.sub=t.w===t.a?t.b:t.a;}
          else if(r+1<rondasJug(e,e.cup.plan.R))llaveRonda(L,e,r+1);
        }
      }
    }
    if(e.empezo&&!e.cerro&&f>=e.hasta){e.cerro=true;if(e.tipo==='todos'){const ts=tablasEtapa(L,e);if(ts.length===1||e.puestos)e.gana=ts[0][0]&&ts[0][0].id;}}
    const sig=L.etapas[i+1];if(e.cerro&&sig&&!sig.empezo)empezarEtapa(L,sig);
  }
}
"""
s=s[:i]+M+s[j:]
i=s.index("// orden sin contar títulos: la anual");j=s.index("// orden definitivo de la liga")
s=s[:i]+"""// orden sin contar títulos: la anual, o los grupos por puestos uno abajo del otro; sin tabla, quién llegó más lejos
function baseFinal(L){
  const an=anualDe(L).map(r=>r.id);if(!L.etapas)return an;
  const o=[],add=t=>{if(t&&!o.includes(t))o.push(t);};
  if(!hayAnual(L)){for(const e of[...L.etapas].reverse()){if(e.tipo==='llave')rankLlave(e).forEach(add);else{const ts=tablasEtapa(L,e);for(let i=0;ts.some(t=>t[i]);i++)ts.forEach(t=>t[i]&&add(t[i].id));}}an.forEach(add);return o;}
  const p=[...L.etapas].reverse().find(e=>e.puestos&&e.grupos);
  if(p)tablasEtapa(L,p).flat().forEach(r=>add(r.id));an.forEach(add);return o;
}
"""+s[j:]
rep("const e=etapaDe(L,L.campeon);if(e&&e.sub)add(e.sub);","const e=etapaDe(L,L.campeon);if(e&&e.tipo==='llave')rankLlave(e).slice(0,e.cup&&e.cup.ter?4:2).forEach(add);")
# armarTemporada con reglas
rep("const L=se.ligas[c.id]=armarEtapas(c);L.baja=c.baja?clone(c.baja):null;","const L=se.ligas[c.id]=armarEtapas(c);L.baja=c.baja?clone(c.baja):null;if(c.puntos||c.desempate)L.reg={p:c.puntos||null,d:c.desempate||null};")
rep("if(c.etapas&&c.etapas.length&&c.teams.length>=4&&!revisarEtapas(c).length)","if(c.etapas&&c.etapas.length&&!revisarEtapas(c).length)")
rep("se.ligas[c.id]={teams:c.teams.slice(),rounds,baja:c.baja?clone(c.baja):null};","se.ligas[c.id]={teams:c.teams.slice(),rounds,baja:c.baja?clone(c.baja):null};if(c.puntos||c.desempate)se.ligas[c.id].reg={p:c.puntos||null,d:c.desempate||null};")
# otras tablas de liga
rep("const r=tabla(L.teams,L.rounds.flat().filter(m=>!oc.has(m))).find(","const r=tabla(L.teams,L.rounds.flat().filter(m=>!oc.has(m)),false,L.reg).find(")
rep("t:tabla(g,rs.slice(0,k).flat(),true),t0:tabla(g,rs.slice(0,Math.max(0,k-1)).flat(),true)","t:tabla(g,rs.slice(0,k).flat(),true,L.reg),t0:tabla(g,rs.slice(0,Math.max(0,k-1)).flat(),true,L.reg)")
s=s.replace("t:tabla(L.teams,L.rounds.slice(0,f).flat()),t0:tabla(L.teams,L.rounds.slice(0,Math.max(0,f-1)).flat())","t:tabla(L.teams,L.rounds.slice(0,f).flat(),false,L.reg),t0:tabla(L.teams,L.rounds.slice(0,Math.max(0,f-1)).flat(),false,L.reg)")
rep("const t=tabla(L.teams,L.rounds.flat().filter(m=>!ocultos.has(m)));","const t=tabla(L.teams,L.rounds.flat().filter(m=>!ocultos.has(m)),false,L.reg);")
rep("const antes=tabla(L.teams,L.rounds.slice(0,se.fecha-1).flat());","const antes=tabla(L.teams,L.rounds.slice(0,se.fecha-1).flat(),false,L.reg);")
# vistas de la llave
i=s.index("// \"Clausura, fecha 4\"");j=s.index("function resumenEtapas(L)")
s=s[:i]+r"""// "Clausura, fecha 4" / "Playoffs: semifinales, vuelta"
const nomPartido=(n,j)=>n===1?'':n===2?(j?', vuelta':', ida'):`, partido ${j+1}`;
function nomFecha(L,r){
  if(!L.etapas)return'Fecha '+r;
  const e=L.etapas.find(e=>r>e.desde&&r<=e.hasta);if(!e)return'Fecha '+r;
  if(e.tipo==='todos')return`${e.n}, fecha ${r-e.desde}`;
  const R=e.cup?e.cup.plan.R:rondasLl(e.n0);let f=e.desde;
  for(let k=0;k<R;k++){const n=partidosRonda(e,k,R);if(r<=f+n)return(R===1||rondasJug(e,R)===1?e.n:`${e.n}: ${nomRondaPrev(e,k).toLowerCase()}`)+nomPartido(n,r-f-1);f+=n;}
  return e.n;
}
"""+s[j:]
i=s.index("function llaveEtapa(e,ocultos,L){");j=s.index("// colores de una tabla de etapa")
s=s[:i]+r"""function llaveEtapa(e,ocultos,L){
  if(e.dir)return e.gana?`<p class="et-nota">No hizo falta jugar: ${esc(nombre(e.gana))} ya había ganado lo que daba el pase.</p>`:'';
  if(!e.cup)return'';const R=e.cup.plan.R,J=rondasJug(e,R);
  const cruce=(t,ro,n)=>{
    if(t.bye)return`<div class="llave"><div class="lf">${eq(t.a)}<span class="muted" style="grid-column:2/5">pasa directo</span></div></div>`;
    const legs=[];let tapado=false;for(let j=0;j<n;j++){const m=t.ix&&t.ix[j]!=null&&L.rounds[ro.f+j]&&L.rounds[ro.f+j][t.ix[j]];if(!m||m[2]==null)continue;if(ocultos.has(m)){tapado=true;continue;}legs.push(m[0]===t.a?[m[2],m[3]]:[m[3],m[2]]);}
    const fin=t.w&&!tapado,serie=n>2;
    return`<div class="llave">${[t.a,t.b].map((id,q)=>`<div class="lf ${fin&&t.w===id?'gana':''}">${eq(id)}${(serie?legs.slice(-3):legs).map(l=>`<span>${l[q]}</span>`).join('')}${n===2&&legs.length===2?`<span class="tot">${legs[0][q]+legs[1][q]}</span>`:serie&&t.sr&&!tapado?`<span class="tot">${t.sr[q]}</span>`:''}</div>`).join('')}${fin&&t.pen&&!serie?`<div class="pen">Penales ${t.pen[0]}-${t.pen[1]}</div>`:''}${fin&&t.gv?'<div class="pen">Por gol de visitante</div>':''}</div>`;};
  let h='<div class="llaves">';
  for(let r=0;r<J;r++){const ro=e.cup.ko[r];
    h+=`<div class="ronda"><h3>${nomRondaLl(e,r)}</h3>${ro?ro.ties.map(t=>cruce(t,ro,ro.n)).join(''):'<p class="nota">Se define más adelante.</p>'}${ro&&ro.fin&&e.cup.ter?`<h3 style="margin-top:14px">Tercer puesto</h3>${cruce(e.cup.ter,ro,1)}`:''}</div>`;}
  return h+'</div>';
}
"""+s[j:]
# sin tabla anual, no se ofrece
rep("+cab('anual','Tabla anual','Suma de todo','')+","+(hayAnual(L)&&(L.etapas.filter(e=>e.tipo==='todos'&&e.suma!==false).length>1||L.etapas.some(e=>e.zonas>1))?cab('anual','Tabla anual','Suma de todo',''):'')+")
rep("?ui.etapa[id]:S.se.fin?'anual':act.id;","?ui.etapa[id]:S.se.fin&&hayAnual(L)&&!etapaDe(L,L.campeon)?'anual':act.id;")
open(f,'w').write(s)
