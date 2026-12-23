f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# tabla de cada zona: contar también los cruces con la otra zona
rep("return e.grupos.map(g=>tabla(g,ms,true));\n","const t=tabla(e.grupos.flat(),ms,true);return e.grupos.map(g=>t.filter(r=>g.includes(r.id)));\n")
# ---------- estilos ----------
rep("/* elegir paquete: lo primero","""/* ligas por etapas: el camino de la temporada, que también sirve para moverse */
.et-camino{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;margin:0 0 14px;padding:2px}
.et{flex:0 0 auto;min-width:112px;min-height:52px;display:flex;flex-direction:column;justify-content:center;gap:3px;padding:7px 14px;border:0;border-radius:12px;background:var(--panel);color:var(--texto);text-align:left;cursor:pointer;position:relative;overflow:hidden}
.et b{font:700 17px/1 var(--tit);white-space:nowrap}
.et span{display:flex;align-items:center;gap:5px;font-size:12px;line-height:1.2;color:var(--texto2);white-space:nowrap}
.et .dot,.et .dot.esc{width:14px;height:15px;margin:0}
.et i.av{position:absolute;left:0;bottom:0;height:3px;background:var(--lima)}
.et.falta b{color:var(--texto2)}
.et[aria-pressed=true]{background:var(--texto);color:var(--fondo)}.et[aria-pressed=true] span,.et[aria-pressed=true] b{color:var(--fondo)}
.et[aria-pressed=true] i.av{background:var(--marca)}
.et-zona{font:700 18px/1 var(--tit);margin:16px 0 8px}.et-zona:first-child{margin-top:0}
.et-nota{font-size:13px;color:var(--texto2);margin:0 0 12px;max-width:60ch}
.et-gana{display:flex;align-items:center;gap:10px;background:var(--panel);border-radius:14px;padding:10px 14px;margin-bottom:12px;font-size:13px;color:var(--texto2)}
.et-gana .eq{font:800 21px/1 var(--tit);color:var(--texto)}.et-gana .dot.esc{width:28px;height:30px}
/* editor de etapas */
.em-lista{display:grid;gap:8px;margin:0 0 10px;padding:0;list-style:none}
.em{background:var(--panel2);border-radius:12px}
.em-cab{display:flex;align-items:center;gap:4px;padding:4px 4px 4px 12px}
.em-abrir{flex:1;min-width:0;min-height:48px;border:0;background:none;color:var(--texto);text-align:left;cursor:pointer;padding:6px 0}
.em-abrir b{display:block;font:700 18px/1.1 var(--tit)}.em-abrir span{display:block;font-size:12px;line-height:1.35;color:var(--texto2)}
.em-cab button.m{width:40px;height:44px;border:0;background:none;color:var(--texto2);font-size:17px;cursor:pointer;border-radius:8px}.em-cab button.m:disabled{opacity:.3}
.em-cuerpo{padding:4px 12px 12px;border-top:1px solid var(--marca)}.em-cuerpo .campo{margin:10px 0 0}
.em-entra{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:6px;font-size:13px}
.em-entra input{width:58px!important;min-height:40px;padding:4px 8px;border:1px solid var(--marca);background:var(--hondo);border-radius:var(--r);font-size:16px}
.em-entra select{flex:1 1 130px;min-height:40px;padding:4px 8px;border:1px solid var(--marca);background:var(--hondo);border-radius:var(--r);font-size:15px}
.em-mod{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-bottom:14px}
.em-mod button{min-height:62px;padding:9px 12px;border:2px solid transparent;border-radius:12px;background:var(--panel2);color:var(--texto);text-align:left;cursor:pointer}
.em-mod b{display:block;font:700 17px/1.1 var(--tit)}.em-mod span{display:block;font-size:12px;line-height:1.3;color:var(--texto2);margin-top:2px}
.em-mod button[aria-pressed=true]{border-color:var(--texto);background:var(--resalta)}
/* elegir paquete: lo primero""")
# ---------- vista de la liga ----------
UI=r"""/* ---------- ligas por etapas: lo que se ve ---------- */
const etapaActual=(L,f)=>{let k=null;for(const e of L.etapas)if(f>e.desde||(!k))k=e;return k;};
const nomRondaLl=(e,r)=>{const s=1<<(e.cup.plan.R-r);return{2:'Final',4:'Semifinales',8:'Cuartos de final',16:'Octavos de final',32:'Dieciseisavos'}[s]||`Ronda de ${s}`;};
function nomRondaPrev(e,r){const R=Math.ceil(Math.log2(Math.max(2,e.n0)));const s=1<<(R-r);return{2:'Final',4:'Semifinales',8:'Cuartos de final',16:'Octavos de final',32:'Dieciseisavos'}[s]||`Ronda de ${s}`;}
// "Clausura, fecha 4" / "Playoffs: semifinales, vuelta"
function nomFecha(L,r){
  if(!L.etapas)return'Fecha '+r;
  const e=L.etapas.find(e=>r>e.desde&&r<=e.hasta);if(!e)return'Fecha '+r;
  if(e.tipo==='todos')return`${e.n}, fecha ${r-e.desde}`;
  const R=Math.ceil(Math.log2(Math.max(2,e.n0)));let f=e.desde;
  for(let k=0;k<R;k++){const iv=k===R-1?e.finalIV:e.iv,n=iv?2:1;if(r<=f+n){const v=iv?(r===f+1?', ida':', vuelta'):'';return R===1?e.n+v:`${e.n}: ${nomRondaPrev(e,k).toLowerCase()}${v}`;}f+=n;}
  return e.n;
}
function resumenEtapas(L){return lista(L.etapas.map(e=>e.n));}
function llaveEtapa(e,ocultos,L){
  if(e.dir)return e.gana?`<p class="et-nota">No hizo falta jugar: ${esc(nombre(e.gana))} ya había ganado lo que daba el pase.</p>`:'';
  if(!e.cup)return'';let h='<div class="llaves">';
  for(let r=0;r<e.cup.plan.R;r++){
    const ro=e.cup.ko[r];h+=`<div class="ronda"><h3>${nomRondaLl(e,r)}</h3>`;
    if(!ro)h+='<p class="nota">Se define más adelante.</p>';
    else{let k=0;h+=ro.ties.map(t=>{
      if(t.bye)return`<div class="llave"><div class="lf">${eq(t.a)}<span class="muted" style="grid-column:2/5">pasa directo</span></div></div>`;
      const x=L.rounds[ro.f][k],y=ro.iv?L.rounds[ro.f+1][k]:null;k++;
      const legs=[];const ver=m=>m&&m[2]!=null&&!ocultos.has(m);
      if(ro.iv){if(ver(x))legs.push([x[3],x[2]]);if(ver(y))legs.push([y[2],y[3]]);}else if(ver(x))legs.push([x[2],x[3]]);
      const fin=t.w&&legs.length===(ro.iv?2:1);
      return`<div class="llave">${[t.a,t.b].map((id,q)=>`<div class="lf ${fin&&t.w===id?'gana':''}">${eq(id)}${legs.map(l=>`<span>${l[q]}</span>`).join('')}${legs.length===2?`<span class="tot">${legs[0][q]+legs[1][q]}</span>`:''}</div>`).join('')}${fin&&t.pen?`<div class="pen">Penales ${t.pen[0]}-${t.pen[1]}</div>`:''}</div>`;}).join('');}
    h+='</div>';
  }
  return h+'</div>';
}
// colores de una tabla de etapa: a dónde lleva cada puesto
function zonasEtapa(L,e,n){
  const z=Array(n).fill(null),ley=[];
  if(e.titulo&&n)(z[0]='var(--campeon)',ley.push(['var(--campeon)','Gana el '+e.titulo]));
  L.etapas.forEach((q,k)=>(q.entran||[]).forEach(x=>{if(x.e!==e.id)return;const c=ZC[k%4];let puso=false;for(let i=(x.desde||1)-1;i<(x.hasta||x.desde||1)&&i<n;i++)if(!z[i]&&!((x.hasta||1)>=L.teams.length)){z[i]=c;puso=true;}if(puso)ley.push([c,`Pasa a: ${q.n}`]);}));
  return{z,ley};
}
// quiénes bajarían hoy (con promedios no son los últimos de la tabla)
function bajanHoy(id){const b=bajaDe(id);return new Set(b&&b.n?ordenDescenso(id).slice(-b.n):[]);}
function cuerpoEtapas(id,ocultos,ultimo){
  const L=S.se.ligas[id],d=comp(id),act=etapaActual(L,S.se.fecha);
  const sel=ui.etapa&&ui.etapa[id]&&(['anual','prom'].includes(ui.etapa[id])||etapaDe(L,ui.etapa[id]))?ui.etapa[id]:S.se.fin?'anual':act.id;
  const hayOc=ocultos.size>0,prom=d&&d.descenso&&d.descenso!=='anual'&&bajaDe(id);
  const cab=(k,nm,sub,cl,av)=>`<button class="et ${cl}" data-act="etapa" data-v="${k}" aria-pressed="${k===sel}"><b>${esc(nm)}</b><span>${sub}</span>${av!=null?`<i class="av" style="width:${av}%"></i>`:''}</button>`;
  let h=`<div class="et-camino" role="group" aria-label="Partes de la temporada">`+L.etapas.map(e=>{
    const jug=Math.max(0,Math.min(S.se.fecha,e.hasta)-e.desde),n=e.hasta-e.desde,enCurso=e===act&&hayOc;
    if(e.cerro&&!enCurso)return cab(e.id,e.n,e.gana&&(e.tipo==='llave'||!e.puestos)?`${dot(e.gana)}${esc(nombre(e.gana))}`:'Terminada','');
    if(jug)return cab(e.id,e.n,e.tipo==='todos'?`Fecha ${jug} de ${n}`:'Se está jugando','',jug/n*100);
    return cab(e.id,e.n,`${n} ${n===1?'fecha':'fechas'}`,'falta');
  }).join('')+cab('anual','Tabla anual','Suma de todo','')+(prom?cab('prom','Promedios','Para el descenso',''):'')+'</div>';
  const marca=x=>ultimo&&(ultimo[0]===x.id||ultimo[1]===x.id);
  const tablaH=(t,z)=>`<div class="scroll"><table class="t">${cabTabla()}<tbody>${t.map((x,i)=>filaTabla(x,i,z[i],null,marca(x),i>0&&(z[i]||'')!==(z[i-1]||''))).join('')}</tbody></table></div>`;
  const leyH=ley=>ley.length?`<div class="leyenda">${ley.map(([c,l])=>`<span><i style="--z:${c}"></i>${esc(l)}</span>`).join('')}</div>`:'';
  let c='';
  if(sel==='anual'){
    const t=anualDe(L,ocultos),{z,ley}=zonas(id,t.length,t.map(r=>r.id));c=tablaH(t,z)+leyH(ley)+cuadroRachas(t);
  }else if(sel==='prom'){
    const pr=promedios(id),b=bajanHoy(id);
    c=`<p class="et-nota">Puntos por partido en las últimas ${Math.max(1,d.promTemp||3)} temporadas en esta liga. ${d.descenso==='mixto'?'Baja el último de acá, y los demás descensos salen de la tabla anual.':'Bajan los últimos.'}</p><div class="scroll"><table class="t"><thead><tr><th class="n">#</th><th>Equipo</th><th class="n">Pts</th><th class="n">PJ</th><th class="n">Promedio</th></tr></thead><tbody>${pr.map((r,i)=>`<tr><td class="pos n" style="--z:${b.has(r.id)?'var(--desc)':'transparent'}">${i+1}</td><td>${eq(r.id)}</td><td class="n">${r.pts}</td><td class="n">${r.pj}</td><td class="n pts">${r.prom.toFixed(3).replace('.',',')}</td></tr>`).join('')}</tbody></table></div>${leyH([['var(--desc)','Bajaría hoy']])}`;
  }else{
    const e=etapaDe(L,sel);
    if(e.cerro&&e.gana&&!(e===act&&hayOc))c+=`<div class="et-gana">${eq(e.gana)}<span>${e.id===L.campeon||e.titulo?`Campeón, ${esc(e.titulo||e.n)}`:`Ganó: ${esc(e.n)}`}</span></div>`;
    if(!e.empezo)c+=`<p class="et-nota">${esc(textoEntran(e,L.etapas))} Se arma cuando termine lo anterior.</p>`;
    else if(e.tipo==='llave')c+=llaveEtapa(e,ocultos,L);
    else{const ts=tablasEtapa(L,e,ocultos);let ley=[];
      c+=ts.map((t,k)=>{const Z=e.puestos?{z:Array(t.length).fill(null),ley:[]}:zonasEtapa(L,e,t.length);
        if(e.puestos){const an=zonas(id,L.teams.length,baseFinal(L));const off=ts.slice(0,k).reduce((s,x)=>s+x.length,0);Z.z=an.z.slice(off,off+t.length);Z.ley=an.ley;}
        ley=[...ley,...Z.ley.filter(x=>!ley.some(y=>y[1]===x[1]))];
        return`${ts.length>1?`<h3 class="et-zona">${esc(e.nombres&&e.nombres[k]||`Zona ${String.fromCharCode(65+k)}`)}</h3>`:''}${tablaH(t,Z.z)}`;}).join('')+leyH(ley);}
  }
  return h+'\u0001'+c;
}
const nomEt=(id,ets)=>id==='anual'?'la tabla anual':((ets||[]).find(e=>e.id===id)||{n:'?'}).n;
function textoEntran(e,ets){
  if(e.puestos)return`Se divide la tabla: ${lista(e.puestos.map(([a,b])=>`del ${a}.º al ${b}.º`))}.`;
  if(!e.entran||!e.entran.length)return'La juegan todos.';
  return'Entran '+lista(e.entran.map(x=>{const o=ets.find(q=>q.id===x.e),z=o&&(o.zonas>1),a=x.desde||1,b=x.hasta||a;return o&&o.tipo==='llave'?`el ganador de ${o.n}`:a===b?`${a===1?'el primero':`el ${a}.º`} de ${z?'cada zona de ':''}${nomEt(x.e,ets)}`:`del ${a}.º al ${b}.º de ${z?'cada zona de ':''}${nomEt(x.e,ets)}`;}))+(e.total?`, hasta completar ${e.total} con la tabla anual`:'')+'.';
}

"""
rep("function vLigas(){",UI+"function vLigas(){")
rep("  const {z,ley}=zonas(ui.liga,t.length),fmt=d.formato==='iv'?'ida y vuelta':'solo ida';","  const {z,ley}=zonas(ui.liga,t.length),fmt=d.formato==='iv'?'ida y vuelta':'solo ida',ET=L.etapas?cuerpoEtapas(ui.liga,ocultos,ultimo).split('\\u0001'):null;")
rep("${t.length} equipos, ${fmt}, ${nR} fechas.</p>${PT.boton}</div>`;","${t.length} equipos, ${ET?'':fmt+', '}${nR} fechas.</p>${PT.boton}</div>${ET?ET[0]:''}`;")
rep("""<div class="liga-grid con-portal"><div><div class="scroll"><table class="t">${cabTabla()}""","""<div class="liga-grid con-portal"><div>${ET?ET[1]:`<div class="scroll"><table class="t">${cabTabla()}""")
rep("""en la última fecha</span>':''}</div>${cuadroGoleadores(ui.liga,ocultos)}${cuadroRachas(t)}</div>`;""","""en la última fecha</span>':''}</div>`}${cuadroGoleadores(ui.liga,ocultos)}${ET?'':cuadroRachas(t)}</div>`;""")
rep("<b>Fecha ${r}${r>jug?","<b>${esc(nomFecha(L,r))}${r>jug?")
rep("  h+=L.rounds[r-1].map((m,i)=>partido(m,","  if(!L.rounds[r-1].length){const e=L.etapas&&L.etapas.find(e=>r>e.desde&&r<=e.hasta);h+=`<p class=\"nota\">${e&&!e.empezo?esc(textoEntran(e,L.etapas)):e&&e.dir?`No se juega: ${esc(nombre(e.gana))} ya lo tenía ganado.`:e&&e.tipo==='llave'&&!e.cerro?'Los cruces salen de la ronda anterior.':'No hay partidos.'}</p>`;}\n  h+=L.rounds[r-1].map((m,i)=>partido(m,")
# zonas con ids (descenso por promedio) y campeón que no sale de la tabla
rep("function zonas(id,n){\n  const d=comp(id),","function zonas(id,n,ids){\n  const Lz=S.se.ligas[id],d=comp(id),")
rep("  if(!sube.length)poner(0,'var(--campeon)','Campeón');","  if(Lz&&Lz.etapas){if(Lz.campeon==='anual'&&!sube.length)poner(0,'var(--campeon)','Campeón');Lz.etapas.forEach(q=>(q.entran||[]).forEach(x=>{if(x.e==='anual')for(let i=(x.desde||1)-1;i<(x.hasta||x.desde||1);i++)poner(i,'var(--campeon)','Juega: '+q.n);}));}\n  else if(!sube.length)poner(0,'var(--campeon)','Campeón');")
rep("const bd=bajaDe(id);if(bd){const low=comp(bd.a);for(let i=n-bd.n;i<n;i++)poner(i,'var(--desc)','Desciende a '+(low?low.name:''));}","const bd=bajaDe(id);if(bd){const low=comp(bd.a),txt='Desciende a '+(low?low.name:'');if(ids&&Lz&&Lz.etapas&&d.descenso&&d.descenso!=='anual'){const b=bajanHoy(id);ids.forEach((t,i)=>{if(b.has(t)){z[i]='var(--desc)';if(!ley.some(x=>x[1]===txt))ley.push(['var(--desc)',txt+' (por promedio)']);}});const k=ley.filter(x=>x[1].startsWith(txt));k.slice(1).forEach(x=>ley.splice(ley.indexOf(x),1));}else for(let i=n-bd.n;i<n;i++)poner(i,'var(--desc)',txt);}")
rep("    case'otros':ui.miOtros=","    case'etapa':(ui.etapa=ui.etapa||{})[ui.liga]=v;break;\n    case'otros':ui.miOtros=")
# al jugar, volver a la etapa en curso
rep("    case'jugar':jugarFecha();","    case'jugar':ui.etapa={};jugarFecha();")
# ---------- portal ----------
rep("  const nR=L.rounds.length;let f=Math.min(se.fecha,nR);\n","  const nR=L.rounds.length;let f=Math.min(se.fecha,nR);const pasada=se.fecha>nR;\n")
rep("  return{id,L,nR,f,F:se.fecha<=nR?f:se.fecha,","""  if(L.etapas){
    const oc=new Set(L.rounds.slice(f).flat()),F=pasada?se.fecha:f,ronda=f?L.rounds[f-1]:[];
    const e=f?L.etapas.find(e=>f>e.desde&&f<=e.hasta):L.etapas[0],rs=e.tipo==='todos'&&e.grupos&&e.grupos.length===1&&!pasada?rondasDe(L,e):null;
    if(rs){const g=e.grupos[0],k=f-e.desde;return{id,L:{...L,rounds:rs,baja:null},nR:rs.length,f:k,F,fg:f,ronda,t:tabla(g,rs.slice(0,k).flat(),true),t0:tabla(g,rs.slice(0,Math.max(0,k-1)).flat(),true),oc,et:e,pasada};}
    return{id,L:{...L,baja:null},nR,f,F,fg:f,ronda,t:tabla(L.teams,L.rounds.slice(0,f).flat()),t0:tabla(L.teams,L.rounds.slice(0,Math.max(0,f-1)).flat()),oc,et:e,corto:true,pasada};
  }
  return{id,L,nR,f,pasada,F:se.fecha<=nR?f:se.fecha,""")
rep("  if(se.fecha>V.nR){out.push(...itemsCopa(p,se.fecha));const col=columnaTemporada(ligaId,V);","  if(V.et&&(V.corto||V.pasada))return portalCorto(ligaId,V,p);\n  if(V.pasada){out.push(...itemsCopa(p,se.fecha));const col=columnaTemporada(ligaId,V);")
rep("} en ${f} fechas. ${tx}`","} en ${V.fg||f} fechas. ${tx}`")
rep("  if(q===0){s.push(`Terminó la liga y ${nombre(L0.id)} es el campeón, con","  if(q===0){s.push(`${V.et?`Terminó ${artEt(V.et.n)} ${V.et.n} y lo ganó ${nombre(L0.id)}`:`Terminó la liga y ${nombre(L0.id)} es el campeón`}, con")
rep("s.push(`${nombre(L0.id)} ya es campeón: le saca","s.push(`${nombre(L0.id)} ya ${V.et?`ganó ${artEt(V.et.n)} ${V.et.n}`:'es campeón'}: le saca")
rep("  const cupF=copas()","  const cupF=V.et?null:copas()") if s.count("  const cupF=copas()")==1 else None
rep("function columnaTemporada(id,V){",r"""const artEt=n=>/^(fase|final|semifinal)/i.test(n)?'la':/^(playoffs|cuadrangulares)/i.test(n)?'los':'el';
// zonas, cuadrangulares, playoffs y finales: qué pasó y qué viene
function portalCorto(id,V,p){
  const out=[...itemsClasico(V),...itemsCopa(p,V.F)],L=S.se.ligas[id],e=V.et,f=V.fg;
  const col=(titulo,texto,equipos,peso)=>texto&&out.push({tipo:'dato',titulo,texto,equipos,peso});
  if(V.pasada||(e.cerro&&f===e.hasta)){
    const u=V.pasada?L.etapas[L.etapas.length-1]:e;
    if(u.gana)col(`${nombre(u.gana)} ${u.id===L.campeon||u.titulo?'campeón':'ganó'}`,`${u.sub?`Le ganó a ${nombre(u.sub)} en ${artEt(u.n)} ${u.n}.`:`Se quedó con ${artEt(u.n)} ${u.n}.`}`,[u.gana,u.sub].filter(Boolean),95);
    const sg=L.etapas[L.etapas.indexOf(e)+1];if(!V.pasada&&sg)col(`Se viene: ${sg.n}`,sg.dir?`${nombre(sg.gana)} ya lo tiene ganado, así que no se juega.`:textoEntran(sg,L.etapas),[],60);
  }
  if(e.tipo==='todos'&&e.grupos&&!V.pasada){
    const ts=tablasEtapa(L,e,V.oc),pr=ts.filter(t=>t[0]&&t[0].pj);
    if(pr.length)out.push({tipo:'temporada',titulo:'Cómo viene',texto:pr.map((t,i)=>{const g=t[1]?t[0].pts-t[1].pts:0;return`${e.nombres?e.nombres[i]:'Zona '+String.fromCharCode(65+i)}: ${nombre(t[0].id)} es primero con ${t[0].pts} puntos${t[1]?g?`, ${cant(g,'punto')} más que ${nombre(t[1].id)}`:`, igual que ${nombre(t[1].id)}`:''}.`;}).join(' '),equipos:pr.map(t=>t[0].id),peso:50});
  }
  const gol=V.ronda.filter(m=>m[2]!=null).sort((a,b)=>Math.abs(b[2]-b[3])-Math.abs(a[2]-a[3]))[0];
  if(gol&&Math.abs(gol[2]-gol[3])>=3&&!V.pasada){const w=gol[2]>gol[3]?0:1;col(`Goleada de ${nombre(gol[w])}`,`${Mayus(fraseRes(deEquipo(gol[w],[gol]),1))}${w===0?' en su cancha':' de visitante'}.`,[gol[w],gol[1-w]],55);
    const g=itemGente('golGano',gol[w],f,{r:deEquipo(gol[w],[gol])},`Después del ${Math.max(gol[2],gol[3])}-${Math.min(gol[2],gol[3])} a ${nombre(gol[1-w])}`,46);if(g)out.push(g);}
  return out.sort((a,b)=>b.peso-a.peso).slice(0,6);
}
function columnaTemporada(id,V){""")
rep("  out.push({tipo:'dato',titulo:`${nombre(c)}, campeón ${h.year}`,texto:","  if(l.camp&&l.camp.length){const k=l.camp.length;out.push({tipo:'dato',titulo:k>1?`Los campeones de ${h.year}`:`${nombre(c)}, campeón ${h.year}`,texto:k>1?l.camp.map(([n,t])=>`${n==='Campeón'?'Tabla anual':n}: ${nombre(t)}.`).join(' '):`Ganó ${artLiga(l.name)} ${l.name}.${nt>1?` Es su título número ${nt} en el juego.`:''}`,equipos:[...new Set(l.camp.map(x=>x[1]))],peso:100});}\n  else out.push({tipo:'dato',titulo:`${nombre(c)}, campeón ${h.year}`,texto:")
# cierre: todos los campeones
rep("""</span></td><td>${eq(l.tabla[0][0])}</td><td class="opt">${l.tabla[1]?eq(l.tabla[1][0]):''}</td><td class="n pts">${l.tabla[0][1]}</td></tr>`;
  s+=`</tbody></table></div>`+resumenRecords""","""</span></td><td>${l.camp&&l.camp.length>1?l.camp.map(([n,t])=>`${eq(t)} <span class="muted" style="font-size:12px">${n==='Campeón'?'Tabla anual':esc(n)}</span>`).join('<br>'):eq(l.tabla[0][0])}</td><td class="opt">${l.camp&&l.camp.length>1?'':l.tabla[1]?eq(l.tabla[1][0]):''}</td><td class="n pts">${l.tabla[0][1]}</td></tr>`;
  s+=`</tbody></table></div>`+resumenRecords""")
rep("det:copa?x.fin:x.camp&&x.camp.length>1?ti:","det:copa?x.fin:x.camp&&x.camp.length>1?(ti==='Campeón'?'Tabla anual':ti):")
# ---------- editor ----------
ED=r"""/* ---------- armar una liga por etapas ---------- */
const MODELOS=[
['iv','Ida y vuelta','Todos contra todos, dos ruedas',()=>null],
['i','Solo ida','Todos contra todos, una rueda',()=>null],
['uru','Apertura, Clausura y final','A la uruguaya: los ganadores juegan una semifinal y el que pasa va contra el primero de la anual',n=>({campeon:'final',etapas:[{id:'ap',n:'Apertura',tipo:'todos',vueltas:1},{id:'cl',n:'Clausura',tipo:'todos',vueltas:1},{id:'semi',n:'Semifinal',tipo:'llave',entran:[{e:'ap',desde:1,hasta:1},{e:'cl',desde:1,hasta:1}]},{id:'final',n:'Final',tipo:'llave',finalIV:true,directo:['ap','cl'],entran:[{e:'semi',desde:1,hasta:1},{e:'anual',desde:1,hasta:1}]}]})],
['arg','Zonas y playoffs','A la argentina: dos torneos con zonas, y playoffs para definir cada uno',n=>{const k=n>=28?8:n>=14?4:2;return{campeon:'titulos',etapas:[['ap','Apertura'],['cl','Clausura']].flatMap(([i,nm])=>[{id:i,n:nm,tipo:'todos',vueltas:1,zonas:2,extra:n%4===2?1:0},{id:i+'p',n:`Playoffs del ${nm}`,tipo:'llave',titulo:'Torneo '+nm,entran:[{e:i,desde:1,hasta:k}]}])};}],
['cuad','Cuadrangulares y final','A la colombiana: los 8 mejores van a dos grupos y los ganadores juegan la final',n=>({campeon:'fin',etapas:[{id:'reg',n:'Fase regular',tipo:'todos',vueltas:2},{id:'cua',n:'Cuadrangulares',tipo:'todos',vueltas:2,zonas:2,reparto:'orden',suma:false,entran:[{e:'reg',desde:1,hasta:Math.min(8,n)}]},{id:'fin',n:'Final',tipo:'llave',finalIV:true,entran:[{e:'cua',desde:1,hasta:1}]}]})],
['liguilla','Liguilla final','A la ecuatoriana: la tabla se parte y cada grupo juega por algo distinto, con los puntos que traía',n=>{const a=Math.max(2,Math.round(n*.375));return{campeon:'anual',etapas:[{id:'reg',n:'Fase inicial',tipo:'todos',vueltas:2},{id:'lig',n:'Fase final',tipo:'todos',vueltas:2,puestos:[[1,a],[a+1,n]],nombres:['Por el título','Por no descender']}]};}]];
function ponerModelo(l,k){
  const m=MODELOS.find(x=>x[0]===k),r=m[3](l.teams.length);
  if(!r){l.formato=k;delete l.etapas;delete l.campeon;}else{l.etapas=r.etapas;l.campeon=r.campeon;}
  l.modelo=k;
}
const modeloDe=l=>l.etapas?l.modelo&&JSON.stringify((MODELOS.find(x=>x[0]===l.modelo)||[0,0,0,()=>({})])[3](l.teams.length).etapas)===JSON.stringify(l.etapas)?l.modelo:'medida':l.formato;
function detalleEtapa(e,l){
  const n=fechasEtapa(e,l),q=cantEtapa(e,l);
  const base=e.puestos?`${e.puestos.length} grupos según la tabla`:e.tipo==='llave'?`Eliminatoria de ${q}`:e.zonas>1?`${e.zonas} grupos, ${e.vueltas===2?'ida y vuelta':'solo ida'}`:`Todos contra todos, ${e.vueltas===2?'ida y vuelta':'solo ida'}`;
  return`${base}, ${n} ${n===1?'fecha':'fechas'}. ${textoEntran(e,l.etapas)}`;
}
function editorEtapas(l){
  const mod=modeloDe(l),n=l.teams.length;
  let h=`<h2>Cómo se juega</h2><div class="em-mod">${MODELOS.map(([k,a,b])=>`<button data-act="emModelo" data-v="${k}" aria-pressed="${k===mod}"><b>${a}</b><span>${b}</span></button>`).join('')}</div>`;
  if(!l.etapas)return h+`<div class="acciones"><button class="btn chico" data-act="emMedida">Armarla por etapas</button></div><p class="nota">Con etapas podés inventar cualquier torneo: grupos, liguillas, playoffs, finales, en el orden que quieras.</p>`;
  const err=revisarEtapas(l),tot=err.length?0:l.etapas.reduce((s,e)=>s+fechasEtapa(e,l),0);
  h+=`<h3>Etapas</h3><ol class="em-lista">${l.etapas.map((e,i)=>{
    const ab=ui.emAb===e.id,ant=l.etapas.slice(0,i),op=(v,t,c)=>`<option value="${esc(v)}" ${v===c?'selected':''}>${esc(t)}</option>`;
    let c='';
    if(ab){
      const tipo=e.puestos?'puestos':e.tipo;
      c=`<div class="em-cuerpo"><label class="campo"><span>Nombre</span><input type="text" value="${esc(e.n)}" data-ch="emN" data-i="${i}"></label>
<div class="campo"><span>Qué es</span>${segm('emTipo',[['todos','Todos contra todos'],['llave','Eliminatoria'],...(i?[['puestos','Liguilla por puestos']]:[])],tipo,`data-i="${i}"`)}</div>`;
      if(e.puestos)c+=`<div class="campo"><span>Cómo se parte la tabla</span>${e.puestos.map(([a,b],k)=>`<div class="em-entra">Del <input type="number" min="1" max="${n}" value="${a}" data-ch="emPA" data-i="${i}" data-k="${k}" aria-label="Desde"> al <input type="number" min="1" max="${n}" value="${b}" data-ch="emPB" data-i="${i}" data-k="${k}" aria-label="Hasta">${e.puestos.length>1?`<button class="x" data-act="emPQ" data-i="${i}" data-k="${k}" aria-label="Quitar">×</button>`:''}</div>`).join('')}<div><button class="btn chico" data-act="emPM" data-i="${i}">Agregar grupo</button></div></div>`;
      if(e.tipo==='todos')c+=`<div class="campo"><span>Ruedas</span>${segm('emV',[['1','Solo ida'],['2','Ida y vuelta']],e.vueltas===2?'2':'1',`data-i="${i}"`)}</div>`;
      if(e.tipo==='todos'&&!e.puestos){
        c+=`<div class="fila"><label class="campo"><span>Grupos</span><input type="number" min="1" max="8" value="${e.zonas||1}" data-ch="emZ" data-i="${i}"></label>${e.zonas>1?`<label class="campo"><span>Fechas entre grupos</span><input type="number" min="0" max="10" value="${e.extra||0}" data-ch="emX" data-i="${i}"></label>`:''}</div>`;
        if(e.zonas>1)c+=`<div class="campo"><span>Los grupos se arman</span>${segm('emR',[['sorteo','Por sorteo'],['orden','Según el puesto']],e.reparto||'sorteo',`data-i="${i}"`)}</div>`;
        c+=`<div class="campo"><span>¿Suma para la tabla anual?</span>${segm('emS',[['si','Sí'],['no','No']],e.suma===false?'no':'si',`data-i="${i}"`)}</div>`;
      }
      if(e.tipo==='llave')c+=`<div class="campo"><span>Cruces</span>${segm('emIV',[['no','Partido único'],['si','Ida y vuelta']],e.iv?'si':'no',`data-i="${i}"`)}</div><div class="campo"><span>Final</span>${segm('emF',[['no','Única, en cancha neutral'],['si','Ida y vuelta']],e.finalIV?'si':'no',`data-i="${i}"`)}</div>`;
      if(!e.puestos&&i)c+=`<div class="campo"><span>Quiénes la juegan</span>${(e.entran||[]).map((x,k)=>{const o=ant.find(q=>q.id===x.e);return`<div class="em-entra">${o&&o.tipo==='llave'?'El ganador':`Del <input type="number" min="1" max="${n}" value="${x.desde||1}" data-ch="emEA" data-i="${i}" data-k="${k}" aria-label="Desde"> al <input type="number" min="1" max="${n}" value="${x.hasta||x.desde||1}" data-ch="emEB" data-i="${i}" data-k="${k}" aria-label="Hasta">`} de <select data-ch="emEE" data-i="${i}" data-k="${k}" aria-label="Etapa">${ant.map(q=>op(q.id,q.n+(q.zonas>1?' (cada grupo)':''),x.e)).join('')}${op('anual','la tabla anual',x.e)}</select><button class="x" data-act="emEQ" data-i="${i}" data-k="${k}" aria-label="Quitar">×</button></div>`;}).join('')||'<p class="nota">Todos los equipos.</p>'}<div><button class="btn chico" data-act="emEM" data-i="${i}">${e.entran&&e.entran.length?'Agregar más':'Que entren solo algunos'}</button></div></div>`;
      c+=`<div class="campo"><span>¿Ganarla vale un título?</span>${segm('emT',[['no','No'],['si','Sí']],e.titulo?'si':'no',`data-i="${i}"`)}</div></div>`;
    }
    return`<li class="em"><div class="em-cab"><button class="em-abrir" data-act="emAbrir" data-v="${e.id}" aria-expanded="${ab}"><b>${esc(e.n)}</b><span>${err.length?'':esc(detalleEtapa(e,l))}</span></button><button class="m" data-act="emSube" data-i="${i}" ${i?'':'disabled'} aria-label="Subir ${esc(e.n)}">↑</button><button class="m" data-act="emBaja" data-i="${i}" ${i<l.etapas.length-1?'':'disabled'} aria-label="Bajar ${esc(e.n)}">↓</button><button class="m" data-act="emQuita" data-i="${i}" ${l.etapas.length>1?'':'disabled'} aria-label="Quitar ${esc(e.n)}">×</button></div>${c}</li>`;}).join('')}</ol>`;
  h+=err.length?`<p class="aviso">Así no se puede jugar: ${esc(err.join('; '))}. Mientras tanto la liga se juega como todos contra todos.</p>`:`<p class="nota">En total son ${tot} fechas.</p>`;
  h+=`<div class="acciones"><button class="btn chico" data-act="emMas" data-v="todos">Agregar todos contra todos</button><button class="btn chico" data-act="emMas" data-v="llave">Agregar eliminatoria</button></div>`;
  h+=`<div class="fila" style="margin-top:14px"><label class="campo"><span>El campeón es</span><select data-ch="emC">${[['anual','El primero de la tabla anual'],['titulos','Uno por torneo (los que valen título)'],...l.etapas.map(e=>[e.id,'El que gana: '+e.n])].map(([v,t])=>`<option value="${v}" ${v===(l.campeon||'anual')?'selected':''}>${esc(t)}</option>`).join('')}</select></label>`;
  if(l.baja)h+=`<label class="campo"><span>Bajan según</span><select data-ch="emD">${[['anual','La tabla anual'],['promedio','Los promedios'],['mixto','Uno por promedio, el resto por la anual']].map(([v,t])=>`<option value="${v}" ${v===(l.descenso||'anual')?'selected':''}>${t}</option>`).join('')}</select></label>${l.descenso&&l.descenso!=='anual'?`<label class="campo"><span>Temporadas del promedio</span><input type="number" min="1" max="6" value="${l.promTemp||3}" data-ch="emP"></label>`:''}`;
  return h+'</div>';
}
function pLiga(id){"""
rep("function pLiga(id){",ED)
rep("""</select></label><div class="campo"><span>Formato</span>${segm('lFormato',[['iv','Ida y vuelta'],['i','Solo ida']],l.formato)}</div></div>`;""","""</select></label></div>`;
  h+=editorEtapas(l);""")
rep("    case'fcEd':","""    case'emModelo':ponerModelo(L,v);ui.emAb=null;cambioDeArmado();break;
    case'emMedida':L.etapas=[{id:'e1',n:'Fase regular',tipo:'todos',vueltas:L.formato==='iv'?2:1}];L.campeon='anual';ui.emAb='e1';cambioDeArmado();break;
    case'emAbrir':ui.emAb=ui.emAb===v?null:v;break;
    case'emSube':case'emBaja':{const i=+b.dataset.i,j=a==='emSube'?i-1:i+1;[L.etapas[i],L.etapas[j]]=[L.etapas[j],L.etapas[i]];cambioDeArmado();break;}
    case'emQuita':{const q=L.etapas.splice(+b.dataset.i,1)[0];L.etapas.forEach(e=>{if(e.entran)e.entran=e.entran.filter(x=>x.e!==q.id);if(e.directo)e.directo=e.directo.filter(x=>x!==q.id);});if(L.campeon===q.id)L.campeon='anual';cambioDeArmado();break;}
    case'emMas':{let k=1;while(L.etapas.some(e=>e.id==='e'+k))k++;const u=L.etapas[L.etapas.length-1];L.etapas.push(v==='llave'?{id:'e'+k,n:'Playoffs',tipo:'llave',entran:[{e:u.tipo==='todos'?u.id:'anual',desde:1,hasta:Math.min(4,L.teams.length)}]}:{id:'e'+k,n:'Fase '+(L.etapas.length+1),tipo:'todos',vueltas:1});ui.emAb='e'+k;cambioDeArmado();break;}
    case'emTipo':{const e=L.etapas[+b.dataset.i],n=L.teams.length;delete e.puestos;delete e.nombres;e.tipo=v==='llave'?'llave':'todos';if(v==='puestos'){const m=Math.ceil(n/2);e.puestos=[[1,m],[m+1,n]];delete e.entran;delete e.zonas;}if(v==='llave'&&!(e.entran&&e.entran.length)){const i=+b.dataset.i;e.entran=[{e:i?L.etapas[i-1].id:'anual',desde:1,hasta:4}];}cambioDeArmado();break;}
    case'emV':L.etapas[+b.dataset.i].vueltas=+v;cambioDeArmado();break;
    case'emR':L.etapas[+b.dataset.i].reparto=v;cambioDeArmado();break;
    case'emS':if(v==='no')L.etapas[+b.dataset.i].suma=false;else delete L.etapas[+b.dataset.i].suma;cambioDeArmado();break;
    case'emIV':L.etapas[+b.dataset.i].iv=v==='si';cambioDeArmado();break;
    case'emF':L.etapas[+b.dataset.i].finalIV=v==='si';cambioDeArmado();break;
    case'emT':{const e=L.etapas[+b.dataset.i];if(v==='si')e.titulo=e.n;else delete e.titulo;cambioDeArmado();break;}
    case'emEM':{const i=+b.dataset.i,e=L.etapas[i];(e.entran=e.entran||[]).push({e:L.etapas[i-1].id,desde:1,hasta:L.etapas[i-1].tipo==='llave'?1:4});cambioDeArmado();break;}
    case'emEQ':L.etapas[+b.dataset.i].entran.splice(+b.dataset.k,1);cambioDeArmado();break;
    case'emPM':{const e=L.etapas[+b.dataset.i],u=e.puestos[e.puestos.length-1],n=L.teams.length;if(u[1]-u[0]>=3){const m=Math.floor((u[0]+u[1])/2);e.puestos.push([m+1,u[1]]);u[1]=m;}else if(u[1]<n-1)e.puestos.push([u[1]+1,n]);delete e.nombres;cambioDeArmado();break;}
    case'emPQ':{const e=L.etapas[+b.dataset.i];e.puestos.splice(+b.dataset.k,1);delete e.nombres;cambioDeArmado();break;}
    case'fcEd':""") if s.count("    case'fcEd':") else rep("    case'cambiarPack':","""    case'emModelo':ponerModelo(L,v);ui.emAb=null;cambioDeArmado();break;
    case'emMedida':L.etapas=[{id:'e1',n:'Fase regular',tipo:'todos',vueltas:L.formato==='iv'?2:1}];L.campeon='anual';ui.emAb='e1';cambioDeArmado();break;
    case'emAbrir':ui.emAb=ui.emAb===v?null:v;break;
    case'emSube':case'emBaja':{const i=+b.dataset.i,j=a==='emSube'?i-1:i+1;[L.etapas[i],L.etapas[j]]=[L.etapas[j],L.etapas[i]];cambioDeArmado();break;}
    case'emQuita':{const q=L.etapas.splice(+b.dataset.i,1)[0];L.etapas.forEach(e=>{if(e.entran)e.entran=e.entran.filter(x=>x.e!==q.id);if(e.directo)e.directo=e.directo.filter(x=>x!==q.id);});if(L.campeon===q.id)L.campeon='anual';cambioDeArmado();break;}
    case'emMas':{let k=1;while(L.etapas.some(e=>e.id==='e'+k))k++;const u=L.etapas[L.etapas.length-1];L.etapas.push(v==='llave'?{id:'e'+k,n:'Playoffs',tipo:'llave',entran:[{e:u.tipo==='todos'?u.id:'anual',desde:1,hasta:Math.min(4,L.teams.length)}]}:{id:'e'+k,n:'Fase '+(L.etapas.length+1),tipo:'todos',vueltas:1});ui.emAb='e'+k;cambioDeArmado();break;}
    case'emTipo':{const e=L.etapas[+b.dataset.i],n=L.teams.length;delete e.puestos;delete e.nombres;e.tipo=v==='llave'?'llave':'todos';if(v==='puestos'){const m=Math.ceil(n/2);e.puestos=[[1,m],[m+1,n]];delete e.entran;delete e.zonas;}if(v==='llave'&&!(e.entran&&e.entran.length)){const i=+b.dataset.i;e.entran=[{e:i?L.etapas[i-1].id:'anual',desde:1,hasta:4}];}cambioDeArmado();break;}
    case'emV':L.etapas[+b.dataset.i].vueltas=+v;cambioDeArmado();break;
    case'emR':L.etapas[+b.dataset.i].reparto=v;cambioDeArmado();break;
    case'emS':if(v==='no')L.etapas[+b.dataset.i].suma=false;else delete L.etapas[+b.dataset.i].suma;cambioDeArmado();break;
    case'emIV':L.etapas[+b.dataset.i].iv=v==='si';cambioDeArmado();break;
    case'emF':L.etapas[+b.dataset.i].finalIV=v==='si';cambioDeArmado();break;
    case'emT':{const e=L.etapas[+b.dataset.i];if(v==='si')e.titulo=e.n;else delete e.titulo;cambioDeArmado();break;}
    case'emEM':{const i=+b.dataset.i,e=L.etapas[i];(e.entran=e.entran||[]).push({e:L.etapas[i-1].id,desde:1,hasta:L.etapas[i-1].tipo==='llave'?1:4});cambioDeArmado();break;}
    case'emEQ':L.etapas[+b.dataset.i].entran.splice(+b.dataset.k,1);cambioDeArmado();break;
    case'emPM':{const e=L.etapas[+b.dataset.i],u=e.puestos[e.puestos.length-1],n=L.teams.length;if(u[1]-u[0]>=3){const m=Math.floor((u[0]+u[1])/2);e.puestos.push([m+1,u[1]]);u[1]=m;}else if(u[1]<n-1)e.puestos.push([u[1]+1,n]);delete e.nombres;cambioDeArmado();break;}
    case'emPQ':{const e=L.etapas[+b.dataset.i];e.puestos.splice(+b.dataset.k,1);delete e.nombres;cambioDeArmado();break;}
    case'cambiarPack':""")
rep("    case'lTier':L.tier=+v;","""    case'emN':if(v.trim()){const e=L.etapas[i];if(e.titulo===e.n)e.titulo=v.trim();e.n=v.trim();}cambioDeArmado();break;
    case'emZ':L.etapas[i].zonas=num(v,1,8);cambioDeArmado();break;
    case'emX':L.etapas[i].extra=num(v,0,10);cambioDeArmado();break;
    case'emEA':{const x=L.etapas[i].entran[+el.dataset.k];x.desde=num(v,1,99);if((x.hasta||1)<x.desde)x.hasta=x.desde;cambioDeArmado();break;}
    case'emEB':{const x=L.etapas[i].entran[+el.dataset.k];x.hasta=Math.max(x.desde||1,num(v,1,99));cambioDeArmado();break;}
    case'emEE':{const x=L.etapas[i].entran[+el.dataset.k],q=L.etapas.find(e=>e.id===v);x.e=v;if(q&&q.tipo==='llave')x.desde=x.hasta=1;cambioDeArmado();break;}
    case'emPA':{const p=L.etapas[i].puestos[+el.dataset.k];p[0]=num(v,1,99);if(p[1]<=p[0])p[1]=p[0]+1;cambioDeArmado();break;}
    case'emPB':{const p=L.etapas[i].puestos[+el.dataset.k];p[1]=Math.max(p[0]+1,num(v,2,99));cambioDeArmado();break;}
    case'emC':L.campeon=v;cambioDeArmado();break;
    case'emD':L.descenso=v;cambioDeArmado();break;
    case'emP':L.promTemp=num(v,1,6);cambioDeArmado();break;
    case'lTier':L.tier=+v;""")
rep("""<td class="opt">${l.formato==='iv'?'Ida y vuelta':'Solo ida'}</td>""","""<td class="opt" style="white-space:normal">${l.etapas?esc(l.etapas.map(e=>e.n).join(', ')):l.formato==='iv'?'Ida y vuelta':'Solo ida'}</td>""")
open(f,'w').write(s)
