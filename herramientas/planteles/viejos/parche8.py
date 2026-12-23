f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# ---------- base de datos del celular: escudos, partidas y paquetes bajados ----------
i=s.index("function escDB(){");j=s.index("function estadoDesdePack(pk,ritmo){")
s=s[:i]+r"""/* tres cajones: 'e' escudos (clave "partida|equipo"), 'partidas' (las que no están abiertas) y 'packs' (paquetes ya bajados) */
function escDB(){return new Promise((ok,mal)=>{if(!window.indexedDB)return mal();const r=indexedDB.open('master-futbol-escudos',2);r.onupgradeneeded=()=>{for(const k of['e','partidas','packs'])if(!r.result.objectStoreNames.contains(k))r.result.createObjectStore(k);};r.onsuccess=()=>ok(r.result);r.onerror=()=>mal(r.error);r.onblocked=()=>mal(new Error('ocupada'));});}
async function dbHacer(caja,modo,fn){const db=await escDB();try{return await new Promise((ok,mal)=>{const tx=db.transaction(caja,modo),q=fn(tx.objectStore(caja));tx.oncomplete=()=>ok(q&&q.result);tx.onerror=tx.onabort=()=>mal(tx.error);});}finally{db.close();}}
const dbLeer=(caja,k)=>dbHacer(caja,'readonly',st=>st.get(k)),dbPoner=(caja,k,v)=>dbHacer(caja,'readwrite',st=>st.put(v,k)),dbSacar=(caja,k)=>dbHacer(caja,'readwrite',st=>st.delete(k));
const rangoEsc=g=>IDBKeyRange.bound(g+'|',g+'|\uffff');
async function escGuardar(mapa){const g=S.gid||'p1';try{await dbHacer('e','readwrite',st=>{st.delete(rangoEsc(g));for(const k in mapa)st.put(mapa[k],g+'|'+k);});}catch(e){}}
async function escCargar(){const g=S.gid||'p1',ids=Object.keys(S.teams).filter(k=>S.teams[k].escudo==='db');if(!ids.length)return;
  try{const db=await escDB();await new Promise(ok=>{const tx=db.transaction('e','readonly'),st=tx.objectStore('e');tx.oncomplete=tx.onerror=ok;for(const k of ids){const r=st.get(g+'|'+k);r.onsuccess=()=>{if(r.result)ESC[k]=r.result;else{const v=st.get(k);v.onsuccess=()=>{if(v.result)ESC[k]=v.result;};}};}});db.close();if((S.gid||'p1')===g)render();}catch(e){}}

/* ---------- varias partidas ----------
   La abierta vive en localStorage, como siempre. Las demás esperan en la caja 'partidas'. PT es la lista que se muestra. */
const PT_CLAVE='master-futbol.partidas',PT_LUGARES=2;
let PT={act:'p1',l:[]};
function ptCargar(){try{const x=JSON.parse(localStorage.getItem(PT_CLAVE));if(x&&Array.isArray(x.l))PT=x;}catch(e){}}
function ptAnotar(){
  if(!S||S.sinElegir)return;const g=S.gid||'p1';let x=PT.l.find(p=>p.id===g);if(!x)PT.l.push(x={id:g});
  const mp=S.miPais,h=S.hist[S.hist.length-1],lp=ligas().find(l=>l.p===mp)||ligas()[0],u=h&&lp&&h.ligas[lp.id];
  const top=Object.values(S.teams).filter(t=>!mp||t.p===mp).sort((a,b)=>b.lv-a.lv).slice(0,3);
  Object.assign(x,{pack:S.pack.nombre,pais:mp&&PAISES[mp]!==S.pack.nombre?PAISES[mp]||'':'',year:S.year,hist:S.hist.length,f:S.se.fecha,tot:S.se.total,fin:!!S.se.fin,camp:u?nombre(campeonesDe(u)[0]):'',top:top.map(t=>({c:colores(t),e:t.escudo==='db'?ESC[t.id]||null:null})),t:Date.now()});
  PT.act=g;try{localStorage.setItem(PT_CLAVE,JSON.stringify(PT));}catch(e){}
}
async function ptGuardarActual(){if(S.sinElegir)return;guardarYa();await dbPoner('partidas',S.gid||'p1',JSON.stringify(S));}
function ptPoner(st){S=st;for(const k in ESC)delete ESC[k];Object.assign(ui,{rev:null,ronda:{},panel:null,etapa:{},elige:null,cr:null,bv:null,cambiaPack:false,partidas:false,tab:'inicio'});CLAS_DE=null;PLANT.clear();ajustarUi();}
async function ptAbrir(id){
  if(id===(S.gid||'p1')&&!S.sinElegir){ui.partidas=false;return render();}
  try{const t=await dbLeer('partidas',id);if(!t)throw 0;await ptGuardarActual();ptPoner(normalizar(JSON.parse(t)));S.gid=id;usarMiPais();guardarYa();render();escCargar();}
  catch(e){alert('No se pudo abrir esa partida.');}
}
async function ptNueva(){
  if(PT.l.length>=PT_LUGARES)return;
  try{await ptGuardarActual();}catch(e){return alert('No se pudo guardar la partida actual, así que no empecé una nueva.');}
  let k=1;while(PT.l.some(p=>p.id==='p'+k))k++;const st=inicial();ptPoner(st);S.gid='p'+k;armarTemporada();render();
}
async function ptBorrar(id){
  const x=PT.l.find(p=>p.id===id);if(!x||!confirm(`¿Borrar la partida “${x.n||x.pais||x.pack}”? No se puede recuperar.`))return;
  PT.l=PT.l.filter(p=>p.id!==id);try{localStorage.setItem(PT_CLAVE,JSON.stringify(PT));}catch(e){}
  try{await dbSacar('partidas',id);await dbHacer('e','readwrite',st=>st.delete(rangoEsc(id)));}catch(e){}
  if(id===(S.gid||'p1')){const o=PT.l[0],t=o&&await dbLeer('partidas',o.id).catch(()=>null);if(t){ptPoner(normalizar(JSON.parse(t)));S.gid=o.id;usarMiPais();guardarYa();escCargar();}else{ptPoner(inicial());S.gid='p1';armarTemporada();guardarYa();}ui.partidas=!!PT.l.length;}
  render();
}
"""+s[j:]
rep("st.sinElegir","st.sinElegir",0) if False else None
rep("function aplicarPack(pk){\n  const err=validarPack(pk);if(err.length)return err;\n  ESC_NUEVOS=null;S=estadoDesdePack(pk,S&&S.config.ritmo);","function aplicarPack(pk){\n  const err=validarPack(pk);if(err.length)return err;\n  const gid=S&&S.gid;ESC_NUEVOS=null;S=estadoDesdePack(pk,S&&S.config.ritmo);if(gid)S.gid=gid;")
rep("function guardarYa(){try{localStorage.setItem(CLAVE,JSON.stringify(S));}catch(e){}}","""// si el celular no tiene más lugar hay que avisar: antes se perdía lo jugado sin decir nada
let avisoLugar=false;
function guardarYa(){try{localStorage.setItem(CLAVE,JSON.stringify(S));avisoLugar=false;}catch(e){if(!avisoLugar&&e&&/quota/i.test(e.name+e.message)){avisoLugar=true;alert('Tu partida ya no entra en el lugar que da el celular, así que lo nuevo no se está guardando. Guardala en un archivo desde Armado.');}}try{ptAnotar();}catch(e){}}""")
rep("S=cargar();\n","ptCargar();S=cargar();\n")
# ---------- pantalla ----------
rep("/* crear los torneos propios */","""/* tus partidas */
.pa{position:relative;z-index:1;display:flex;flex-direction:column;gap:16px}
.pa-cab{display:flex;align-items:center;gap:14px}.pa-cab h1{font:800 clamp(30px,4vw,44px)/1 var(--tit);margin:0}
.pa-fila{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:auto 0;max-width:1080px;width:100%}
.pa-c{min-height:236px;border-radius:18px;background:rgba(23,37,72,.96);padding:16px;display:flex;flex-direction:column;gap:3px;min-width:0}
.pa-c.act{box-shadow:inset 0 0 0 2px var(--texto)}
.pa-esc{display:flex;gap:8px;height:44px;align-items:center;margin-bottom:8px}
.pa-esc img{width:38px;height:42px;object-fit:contain}.pa-esc .dot{width:30px;height:36px;border-radius:4px 4px 15px 15px;box-shadow:0 0 0 2px #fff}
.pa-n{border:0;border-bottom:1.5px solid transparent;background:none;color:var(--texto);font:800 25px/1.05 var(--tit);padding:0;width:100%;text-overflow:ellipsis;border-radius:0}.pa-n:hover{border-color:var(--marca)}.pa-n:focus{outline:none;border-color:var(--texto)}
.pa-c p{margin:0;font-size:13px;line-height:1.4;color:var(--texto2)}
.pa-c footer{margin-top:auto;display:flex;align-items:center;gap:8px;padding-top:10px}
.pa-c footer .btn{flex:1;min-height:46px;border-radius:12px;font:700 18px/1 var(--tit)}.pa-c footer .btn.prim{box-shadow:0 4px 0 #8FB22C;font-weight:800}
.pa-c .q{flex:none;min-width:44px;min-height:44px;border:0;background:none;color:var(--texto2);font-size:13px;cursor:pointer;text-decoration:underline;text-underline-offset:3px}
button.pa-c{border:2px dashed rgba(242,244,248,.4);background:rgba(14,26,54,.6);color:var(--texto);align-items:flex-start;justify-content:center;text-align:left;cursor:pointer;gap:6px;transition:transform var(--rapida) var(--salida)}button.pa-c:active{transform:scale(.98)}
.pa-c b.t{font:800 25px/1.05 var(--tit)}
.pa-c.mas{background:rgba(14,26,54,.6);justify-content:center;gap:6px}.pa-c.mas em{align-self:flex-start;font-style:normal;font-size:11px;font-weight:700;padding:3px 10px;border-radius:99px;border:1px solid var(--marca);color:var(--texto2);margin-bottom:4px}
.pa-cambiar{margin-left:auto;align-self:flex-start;min-height:44px;margin-top:-10px;margin-right:-6px;padding:0 6px;border:0;background:none;color:var(--texto2);font-size:13px;cursor:pointer;text-decoration:underline;text-underline-offset:3px}
.ini-partida-cab.con{flex-direction:row;align-items:flex-start}.ini-partida-cab.con>div{display:flex;flex-direction:column;min-width:0}
body.fija .pa{height:100%;overflow:hidden auto;overscroll-behavior:none;scrollbar-width:none;padding:max(14px,env(safe-area-inset-top)) max(3vw,24px,env(safe-area-inset-right)) max(14px,env(safe-area-inset-bottom)) max(3vw,24px,env(safe-area-inset-left))}
@media(max-height:360px){.pa-c{min-height:200px;padding:12px 14px}.pa-esc{height:36px;margin-bottom:4px}}
@media(max-width:700px){.pa-fila{gap:8px}.pa-c{padding:12px}}
/* lista de paquetes */
.bv-packs{display:grid;gap:6px;margin:0;border:0;padding:0}
.bv-pk{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 12px;align-items:center;min-height:54px;padding:7px 14px;border:2px solid transparent;border-radius:14px;background:rgba(23,37,72,.92);color:var(--texto);text-align:left;cursor:pointer}
.bv-pk b{font:800 21px/1.05 var(--tit)}.bv-pk span{font-size:12.5px;color:var(--texto2);grid-column:1}.bv-pk em{font-style:normal;font-size:12px;color:var(--texto2);grid-column:2;grid-row:1/3}
.bv-pk[aria-pressed=true]{border-color:var(--texto);background:var(--panel2)}
/* crear los torneos propios */""")
V=r"""/* ---------- tus partidas ---------- */
function vPartidas(){
  const esc3=x=>`<div class="pa-esc" aria-hidden="true">${(x.top||[]).map(t=>t.e?`<img src="${esc(t.e)}" alt="">`:`<i class="dot" style="--c1:${esc(t.c[0])};--c2:${esc(t.c[1])}"></i>`).join('')}</div>`;
  const c=PT.l.map(x=>{const act=x.id===(S.gid||'p1')&&!S.sinElegir;
    return`<article class="pa-c${act?' act':''}">${esc3(x)}<input class="pa-n" type="text" maxlength="24" value="${esc(x.n||x.pais||x.pack)}" data-ch="ptNombre" data-id="${x.id}" aria-label="Nombre de la partida"><p>${esc(x.pack)}${x.pais&&x.n?', '+esc(x.pais):''}</p><p>Temporada ${x.year}${x.fin?', terminada':x.f?`, fecha ${x.f} de ${x.tot}`:', por empezar'}</p><p>${x.hist?`${x.hist} ${x.hist===1?'temporada jugada':'temporadas jugadas'}${x.camp?`. Último campeón: ${esc(x.camp)}`:''}`:'Primera temporada'}</p><footer><button class="btn${act?' prim':''}" data-act="ptAbrir" data-v="${x.id}">${act?'Seguir':'Abrir'}</button><button class="q" data-act="ptBorrar" data-v="${x.id}">Borrar</button></footer></article>`;});
  if(PT.l.length<PT_LUGARES)c.push(`<button class="pa-c" data-act="ptNueva"><b class="t">Nueva partida</b><p>Con un paquete o con tus propios torneos. La que tenés queda guardada.</p></button>`);
  c.push(`<div class="pa-c mas"><em>Pronto</em><b class="t">Más lugares</b><p>Para tener más de ${PT_LUGARES} partidas a la vez.</p></div>`);
  return`<div class="inicio">${escenaEstadio()}<div class="bv-velo"></div><div class="pa"><div class="pa-cab"><button class="casa" data-act="ptVolver" aria-label="Volver al inicio"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button><h1>Tus partidas</h1></div><div class="pa-fila">${c.join('')}</div></div></div>`;
}
/* ---------- elegir paquete ---------- */"""
rep("/* ---------- elegir paquete ---------- */",V)
rep("  if(ui.cr)return vCrear();\n","  if(ui.partidas)return vPartidas();\n  if(ui.cr)return vCrear();\n")
rep("""<div class="ini-partida-cab"><span>Tu partida</span><b>${estado}</b></div>""","""<div class="ini-partida-cab con"><div><span>${esc((PT.l.find(p=>p.id===(S.gid||'p1'))||{}).n||'Tu partida')}</span><b>${estado}</b></div><button class="pa-cambiar" data-act="partidas">Partidas</button></div>""")
rep("    case'cambiarPack':ui.cambiaPack=true;","""    case'partidas':ptAnotar();ui.partidas=true;break;
    case'ptVolver':ui.partidas=false;break;
    case'ptAbrir':ptAbrir(v);return;
    case'ptNueva':ptNueva();return;
    case'ptBorrar':ptBorrar(v);return;
    case'cambiarPack':ui.cambiaPack=true;""")
rep("    case'crNom':if(v.trim())","    case'ptNombre':{const x=PT.l.find(p=>p.id===id);if(x){x.n=v.trim();try{localStorage.setItem(PT_CLAVE,JSON.stringify(PT));}catch(e){}}break;}\n    case'crNom':if(v.trim())")
# ---------- varios paquetes ----------
i=s.index("function vBienvenida(){");j=s.index("const enBienvenida=")
s=s[:i]+r"""const PQ=()=>ui.bvLista||[{...PAQUETE,id:'sudamerica',nombre:'Sudamérica'}];
const pqSel=()=>PQ().find(p=>p.id===ui.pq)||PQ()[0];
const mbTxt=b=>(b/1048576).toFixed(1).replace('.',',');
const pqBajado=q=>(ui.bvTengo||{})[q.id]===(q.actualizado||'')&&!!ui.bvTengo&&q.id in ui.bvTengo;
function vBienvenida(){
  const B=ui.bv||(ui.bv={fase:'oferta',p:0}),L=PQ(),Q=pqSel(),M=Q.muro&&Q.muro.length>=MURO.length?Q.muro:MURO,n=MURO.length,on=B.fase==='bajando'?Math.floor(B.p*n):n;
  const reales=B.fase==='listo'?B.reales:null,ya=pqBajado(Q);
  let i=0;const muro=FILAS_MURO.map(k=>`<div class="bv-fila">${Array.from({length:k},()=>{const j=i++,r=reales&&reales[j];return`<span class="bv-esc${j>=on?' falta':''}${r?' llega':''}"${r?` style="animation-delay:${j*18}ms"`:''}>${r?`<img src="${esc(r)}" alt="">`:escudoMuro(M[j],j)}</span>`;}).join('')}</div>`).join('');
  const sin=`<button class="btn sec" data-act="bvSin"><b>Crear mis torneos</b><span>Tus clubes, tus reglas</span></button>`;
  const flecha=ICO('<path d="M12 4v11M7 10.5l5 5 5-5M5 20h14"/>',26);
  const cont={
    oferta:()=>L.length<2?`<h1>${esc(Q.nombre)}, con sus clubes de verdad</h1><p>${Q.clubes} clubes de ${Q.paises} países, con sus escudos, sus ligas, sus copas y sus clásicos.</p>
<div><button class="btn prim" data-act="bvBajar">${ya?`Empezar con ${esc(Q.nombre)}`:flecha+'Descargar el paquete'}</button><p class="bv-peso">${ya?'Ya lo tenés en tu celular':`Pesa ${mbTxt(Q.bytes)} MB y se baja una sola vez`}</p></div>${sin}`
    :`<h1>¿Dónde querés jugar?</h1><div class="bv-packs" role="group" aria-label="Paquetes">${L.map(p=>`<button class="bv-pk" data-act="bvElegir" data-v="${esc(p.id)}" aria-pressed="${p===Q}"><b>${esc(p.nombre)}</b><span>${p.clubes} clubes de ${p.paises} países</span><em>${pqBajado(p)?'En tu celular':mbTxt(p.bytes)+' MB'}</em></button>`).join('')}</div>
<button class="btn prim" data-act="bvBajar">${ya?`Empezar con ${esc(Q.nombre)}`:`${flecha}Descargar ${esc(Q.nombre)}`}</button>${sin}`,
    bajando:()=>`<h1>Bajando ${esc(Q.nombre)}</h1><p>Cuando termine elegís tu país y empezás a jugar, aunque te quedes sin internet.</p>
<div class="bv-barra" role="progressbar" aria-label="Descarga del paquete" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${Math.round(B.p*100)}"><i style="transform:scaleX(${B.p})"></i></div><div class="bv-est"><span class="num" id="bvMb">${mbTxt(B.p*Q.bytes)} de ${mbTxt(Q.bytes)} MB</span><b class="num" id="bvPct">${Math.round(B.p*100)} %</b></div><button class="bv-volver" data-act="bvCancelar">Cancelar</button>`,
    listo:()=>`<h1>Ya están todos</h1><p>${Q.clubes} clubes guardados en tu celular.</p>`,
    error:()=>`<h1>No se pudo bajar</h1><p class="bv-error" role="alert">${esc(B.err||'Se cortó la conexión.')} Revisá que tengas internet y probá de nuevo.</p>
<button class="btn prim" data-act="bvBajar">Probar de nuevo</button>${sin}`}[B.fase]();
  const vuelve=B.fase==='bajando'||B.fase==='listo'?'':!S.sinElegir?'<button class="bv-volver" data-act="bvVolver">Volver a mi partida</button>':PT.l.length?'<button class="bv-volver" data-act="partidas">Volver a mis partidas</button>':'';
  return`<div class="inicio">${escenaEstadio()}<div class="bv-velo"></div><div class="bv"><section class="bv-izq">${L.length<2||B.fase!=='oferta'?'<p class="bv-marca">Master Fútbol</p>':''}${cont}${vuelve}</section><div class="bv-muro" aria-hidden="true">${muro}</div></div></div>`;
}
"""+s[j:]
i=s.index("function bvAvance(){");j=s.index("function bvTermina(){")
s=s[:i]+r"""function bvAvance(){
  const B=ui.bv,Q=pqSel(),i=$('.bv-barra i');if(!i)return;
  i.style.transform=`scaleX(${B.p})`;i.parentNode.setAttribute('aria-valuenow',Math.round(B.p*100));
  $('#bvMb').textContent=`${mbTxt(B.p*Q.bytes)} de ${mbTxt(Q.bytes)} MB`;$('#bvPct').textContent=Math.round(B.p*100)+' %';
  const on=Math.floor(B.p*MURO.length);document.querySelectorAll('.bv-esc').forEach((e,j)=>e.classList.toggle('falta',j>=on));
}
let bvCorte=null;
// lista de paquetes (nombre, peso, cantidad de clubes) desde el repositorio de paquetes: así se suman sin tocar el juego
async function bvPreguntar(){
  if(ui.bvPregunto)return;ui.bvPregunto=true;let cambio=false;
  try{const g=await dbLeer('packs','tengo');ui.bvTengo=g||{};cambio=!!g;}catch(e){ui.bvTengo={};}
  try{const r=await fetch(PAQUETES+'paquetes.json',{cache:'no-cache'});if(r.ok){
    const l=(await r.json()).paquetes.filter(x=>x&&/^[\w.-]+\.json$/.test(x.archivo)&&x.nombre&&+x.bytes>0&&+x.clubes>0&&+x.paises>0).map(x=>({id:String(x.archivo).replace(/\.json$/,''),nombre:String(x.nombre).slice(0,30),archivo:x.archivo,bytes:+x.bytes,clubes:+x.clubes,paises:+x.paises,actualizado:String(x.actualizado||''),muro:Array.isArray(x.muro)?x.muro.filter(m=>Array.isArray(m)&&HEX.test(m[0])&&HEX.test(m[1])&&'lfbmh'.includes(m[2])):null}));
    if(l.length){ui.bvLista=l;cambio=true;try{localStorage.setItem('master-futbol.lista',JSON.stringify(l));}catch(e){}}}}
  catch(e){try{const l=JSON.parse(localStorage.getItem('master-futbol.lista'));if(l&&l.length){ui.bvLista=l;cambio=true;}}catch(x){}}
  if(cambio&&enBienvenida()&&(!ui.bv||ui.bv.fase==='oferta')&&ui.tab==='inicio'&&!ui.cr&&!ui.partidas)render();
}
async function bvBajar(){
  const Q=pqSel(),corte=bvCorte=new AbortController();
  let pk=null;
  if(pqBajado(Q)){try{pk=JSON.parse(await dbLeer('packs',Q.id));if(validarPack(pk).length)pk=null;}catch(e){pk=null;}}
  if(!pk){
    ui.bv={fase:'bajando',p:0};render();
    try{
      const r=await fetch(PAQUETES+Q.archivo,{cache:'no-cache',signal:corte.signal});
      if(!r.ok)throw new Error(`El sitio de los paquetes respondió con un error (${r.status}).`);
      const partes=[];let van=0;
      if(r.body&&r.body.getReader){const L=r.body.getReader();for(;;){const{done,value}=await L.read();if(done)break;partes.push(value);van+=value.length;ui.bv.p=Math.min(.99,van/Q.bytes);bvAvance();}}
      else partes.push(await r.arrayBuffer());
      const txt=await new Blob(partes).text();pk=JSON.parse(txt);
      const err=validarPack(pk);if(err.length)throw new Error('El paquete llegó con errores.');
      try{await dbPoner('packs',Q.id,txt);const g={...(ui.bvTengo||{}),[Q.id]:Q.actualizado||''};await dbPoner('packs','tengo',g);ui.bvTengo=g;}catch(e){}
    }catch(e){
      if(corte.signal.aborted)return;
      ui.bv={fase:'error',err:e instanceof TypeError?'Se cortó la conexión.':e instanceof SyntaxError?'El paquete llegó incompleto.':e.message};return render();
    }
    if(corte.signal.aborted)return;
  }
  // los escudos de colores pasan a ser los de verdad y se sigue con la elección del país
  const mejores=pk.equipos.filter(t=>/^data:image\//.test(t.escudo||'')).sort((a,b)=>b.lv-a.lv),porPais={};
  const sel=mejores.filter(t=>(porPais[t.p]=(porPais[t.p]||0)+1)<=3).slice(0,MURO.length).map(t=>t.escudo);
  ui.bv={fase:'listo',p:1,reales:sel};render();
  await new Promise(ok=>setTimeout(ok,reduceMov()?500:1700));
  aplicarPack(pk);bvTermina();
}
"""+s[j:]
rep("    case'bvBajar':","    case'bvElegir':ui.pq=v;break;\n    case'bvBajar':")
open(f,'w').write(s)
