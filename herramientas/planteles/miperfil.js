/* ===== Mi perfil y Configuración =====
   El perfil es la cuenta del que juega, no la de un técnico: suma lo jugado en todas las partidas y no se pierde al borrar una.
   Vive en localStorage, aparte de las partidas: {n (nombre), e (escudo, igual que al fundar un club), d (año en que empezó),
   sim y mc (temporadas en cada modo), pj, g, ti (partidos, ganados y títulos en Mi club), lg (logros ganados), cl (clubes dirigidos)}.
   Se suma al cerrar cada temporada (pfCierre). ui.pf dice qué pantalla se ve: perfil, edit, conf, packs o cred. */
const PF_CLAVE='master-futbol.perfil',AJ_CLAVE='master-futbol.ajustes';
let PF=null,AJ={};try{AJ=JSON.parse(localStorage.getItem(AJ_CLAVE))||{};}catch(e){}
const ajPone=(k,v)=>{AJ[k]=v;try{localStorage.setItem(AJ_CLAVE,JSON.stringify(AJ));}catch(e){}};
const pfPone=()=>{try{localStorage.setItem(PF_CLAVE,JSON.stringify(PF));}catch(e){}};
const pfTemp=()=>PF.sim+PF.mc;
const PF_I={copa:'<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5c0 3 1.3 4.5 3.2 4.8M16 6h3c0 3-1.3 4.5-3.2 4.8"/><path d="M12 13v4M8.5 20h7M10 17h4v3h-4z"/>',sube:'<path d="M12 20V5M6 11l6-6 6 6"/>',esc:'<path d="M12 3l7 3v5c0 5-3.2 8.3-7 10-3.8-1.7-7-5-7-10V6z"/>',reloj:'<circle cx="12" cy="12" r="8"/><path d="M12 7.5V12l3 2"/>',estr:'<path d="M12 4l2.4 5 5.6.7-4.1 3.8 1.1 5.5-5-2.8-5 2.8 1.1-5.500L4 9.700 9.600 9z"/>',dos:'<path d="M7 9l5-5 5 5M7 15l5-5 5 5M7 21l5-5 5 5"/>',meta:'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3.5"/>',casa:'<path d="M4 11l8-7 8 7M6 10v10h12V10"/>',mano:'<path d="M5 13l4 4L19 7"/>',mapa:'<path d="M12 21s6-5.5 6-11a6 6 0 0 0-12 0c0 5.500 6 11 6 11z"/><circle cx="12" cy="10" r="2"/>'};
// [clave, nombre, ícono, cómo se gana]
const LOGROS=[['uno','Primer título','copa','Ganá una liga o una copa en Mi club'],['asc','Ascenso','sube','Subí de categoría con tu club'],['t10','10 temporadas','reloj','Jugá 10 temporadas, en cualquier modo'],['inv','Invicto','esc','Terminá la liga sin perder un partido'],['int','Internacional','estr','Ganá una copa internacional'],['bi','Bicampeón','dos','Ganá la liga dos años seguidos con el mismo club'],
  ['g100','100 ganados','mano','Ganá 100 partidos en Mi club'],['reto','Un reto','meta','Cumplí un reto'],['r5','Cinco retos','meta','Cumplí cinco retos'],['c3','Tres clubes','mapa','Dirigí tres clubes distintos'],['fun','Club propio','casa','Jugá una temporada con un club que fundaste'],['t50','50 temporadas','reloj','Jugá 50 temporadas, en cualquier modo']];
function pfNuevo(){return{n:'',e:{c1:'#F4EFE2',c2:'#7FC4EE',pat:2,forma:0,ini:''},d:new Date().getFullYear(),sim:0,mc:0,pj:0,g:0,ti:0,lg:[],cl:[]};}
// lo que ya estaba jugado cuando apareció el perfil
function pfDe(st){const H=st.hist.length,m=st.mc;if(!m){PF.sim+=H;return;}const h=m.his||[];PF.mc+=h.length;PF.sim+=Math.max(0,H-h.length);for(const x of h){PF.pj+=x.b?x.b[0]:0;PF.g+=x.b?x.b[1]:0;PF.ti+=(x.camp?1:0)+(x.cop||[]).length;if(!PF.cl.includes(x.t))PF.cl.push(x.t);}
  if(h.some((x,i)=>i&&x.camp&&h[i-1].camp&&x.t===h[i-1].t))pfLogro('bi');}
function pfLogro(k){if(!PF.lg.includes(k))PF.lg.push(k);}
function pfRevisa(){if(PF.ti)pfLogro('uno');if(pfTemp()>=10)pfLogro('t10');if(pfTemp()>=50)pfLogro('t50');if(PF.g>=100)pfLogro('g100');if(PF.cl.length>=3)pfLogro('c3');const r=typeof rtMed==='function'?rtMed().length:0;if(r)pfLogro('reto');if(r>=5)pfLogro('r5');}
async function pfIniciar(){
  try{PF=JSON.parse(localStorage.getItem(PF_CLAVE));}catch(e){}
  if(PF&&PF.lg){pfRevisa();if(ui.tab==='inicio'&&!document.querySelector('.it'))render();return;}
  PF=pfNuevo();if(!S.sinElegir)pfDe(S);
  for(const x of PT.l)if(x.id!==(S.gid||'p1')||S.sinElegir)try{const t=await dbLeer('partidas',x.id);if(t)pfDe(JSON.parse(t));}catch(e){}
  pfRevisa();pfPone();if(ui.tab==='inicio')render();
}
function pfCierre(h){
  if(!PF||S.pfY===h.year)return;S.pfY=h.year;const m=S.mc;
  if(!m)PF.sim++;
  else{PF.mc++;const x=m.his[m.his.length-1];if(x&&x.y===h.year){const a=m.his[m.his.length-2],l=Object.values(h.ligas).find(l=>l.tabla.some(r=>r[0]===m.club));PF.pj+=x.b[0];PF.g+=x.b[1];PF.ti+=(x.camp?1:0)+x.cop.length;if(!PF.cl.includes(m.club))PF.cl.push(m.club);
    if(x.camp&&a&&a.camp&&a.t===x.t&&a.y===x.y-1)pfLogro('bi');if(l&&l.asc&&l.asc.includes(m.club))pfLogro('asc');
    const r=l&&l.tabla.find(r=>r[0]===m.club);if(r&&r[2]+r[3]>9&&!r[4])pfLogro('inv');
    if(Object.entries(h.copas).some(([id,c])=>c.champ===m.club&&(comp(id)||{}).p==='INT'))pfLogro('int');if(/^mio\d/.test(m.club))pfLogro('fun');}}
  pfRevisa();pfPone();
}
const pfEsc=()=>fuEscudo(PF.e);
const pfCab=(t,a='pfSale')=>`<div class="pa-cab"><button class="casa" data-act="${a}" aria-label="Volver">${ICO('<path d="M15 5l-7 7 7 7"/>',22)}</button><h1>${t}</h1></div>`;
const pfMarco=(cab,c)=>`<div class="inicio">${escenaEstadio()}<div class="bv-velo"></div><div class="pa pf-pa">${cab}${c}</div></div>`;
function pfTop(){
  if(!PF)return'';const t=PF.ti?`${PF.ti} ${PF.ti===1?'título':'títulos'}`:pfTemp()?`${pfTemp()} ${pfTemp()===1?'temporada':'temporadas'}`:'';
  return`<div class="it"><button class="ih cf" data-act="cfAbre" aria-label="Configuración">${ICO('<path d="M10.19 5.24L10.33 2.55 13.67 2.55 13.81 5.24 15.50 5.94 17.50 4.13 19.87 6.50 18.06 8.50 18.76 10.19 21.45 10.33 21.45 13.67 18.76 13.81 18.06 15.50 19.87 17.50 17.50 19.87 15.50 18.06 13.81 18.76 13.67 21.45 10.33 21.45 10.19 18.76 8.50 18.06 6.50 19.87 4.13 17.50 5.94 15.50 5.24 13.81 2.55 13.67 2.55 10.33 5.24 10.19 5.94 8.50 4.13 6.50 6.50 4.13 8.50 5.94z"/><circle cx="12" cy="12" r="3"/>',24)}</button><button class="ih pf" data-act="pfAbre"><span><b>${esc(PF.n||'Mi perfil')}</b>${t?`<small>${t}</small>`:''}</span><i>${pfEsc()}</i></button></div>`;
}
const pfMed=([k,n,i,como])=>{const si=PF.lg.includes(k);return`<button class="lg${si?'':' no'}" data-act="pfLg" data-v="${k}" aria-pressed="${ui.pfL===k}"><svg width="44" height="44" viewBox="0 0 46 46" aria-hidden="true"><circle cx="23" cy="23" r="21" fill="${si?'#F0C534':'#22366A'}"/>${si?'<path d="M2 23a21 21 0 0 1 42 0z" fill="#FADB66"/>':''}<circle cx="23" cy="23" r="16.5" fill="none" stroke="${si?'#A97F0E':'#3B568F'}" stroke-width="1.5"/><g transform="translate(12.5 12.5) scale(.875)" fill="none" stroke="${si?'#4A3604':'#7F97CC'}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${PF_I[i]}</g></svg><span>${n}</span></button>`;};
function vPerfil(){
  if(ui.pf==='conf'||ui.pf==='packs'||ui.pf==='cred')return vConf();
  if(ui.pf==='edit'){const F=PF.e;return pfMarco(pfCab('Editar perfil','pfAbre'),`<div class="p2 pfg"><section class="pfy"><i class="pf-e">${pfEsc()}</i><b>${esc(PF.n||'Tu nombre')}</b></section><section class="mc-form pf-ed"><label><span>Tu nombre</span><input type="text" maxlength="16" value="${esc(PF.n)}" placeholder="Cómo te llamamos" data-ch="pfN" autocomplete="off"></label><span>Colores del escudo</span>${['c1','c2'].map(q=>`<div class="fu-col">${FU_COL.map(c=>`<button data-act="pfC" data-id="${q}" data-v="${c}" aria-pressed="${F[q]===c}" aria-label="Color ${c}" style="background:${c}"></button>`).join('')}</div>`).join('')}<div class="pf-dos"><div><span>Diseño</span><div class="fu-op">${[0,1,2,3,4].map(k=>`<button data-act="pfPat" data-v="${k}" aria-pressed="${F.pat===k}" aria-label="Diseño ${k+1}">${fuEscudo(F,k,F.forma,'')}</button>`).join('')}</div></div><div><span>Forma</span><div class="fu-op">${[0,1,2].map(k=>`<button data-act="pfFor" data-v="${k}" aria-pressed="${F.forma===k}" aria-label="Forma ${k+1}">${fuEscudo(F,0,k,'')}</button>`).join('')}</div></div></div></section></div>`);}
  const L=LOGROS.slice().sort((a,b)=>PF.lg.includes(b[0])-PF.lg.includes(a[0])),q=LOGROS.find(x=>x[0]===ui.pfL),nt=n=>`${n} ${n===1?'temporada':'temporadas'}`,mil3=n=>n.toLocaleString('es-UY');
  return pfMarco(pfCab('Mi perfil'),`<div class="p2 pfg"><section class="pfy"><i class="pf-e">${pfEsc()}</i><b>${esc(PF.n||'Tu nombre')}</b><p>Jugás desde ${PF.d}</p><button class="btn" data-act="pfEdit">Editar perfil</button><dl><div><dt>Simulador</dt><dd>${nt(PF.sim)}</dd></div><div><dt>Mi club</dt><dd>${nt(PF.mc)}</dd></div><div><dt>Mi jugador</dt><dd>Pronto</dd></div></dl></section>
<div class="pfd"><div class="pn"><div><b>${mil3(pfTemp())}</b><span>${pfTemp()===1?'temporada':'temporadas'}</span></div><div><b>${mil3(PF.pj)}</b><span>partidos dirigidos</span></div><div class="or"><b>${mil3(PF.ti)}</b><span>${PF.ti===1?'título':'títulos'}</span></div></div>
<section class="mc-p"><h2>Logros, ${PF.lg.length} de ${LOGROS.length}</h2>${q?`<p class="pf-q"><b>${q[1]}</b> ${PF.lg.includes(q[0])?'Ya lo tenés.':q[3]+'.'}</p>`:''}<div class="lgs">${L.map(pfMed).join('')}</div></section></div></div>`);
}
/* --- configuración --- */
function vConf(){
  if(ui.pf==='cred')return pfMarco(pfCab('Créditos y privacidad','cfAbre'),`<div class="p2 cfg"><section><h2>Quién hizo qué</h2><p>Master Fútbol es un juego de Keleo. La letra de los títulos es Saira Condensed, de Omnibus-Type, con licencia SIL Open Font. El logo y el ícono se hicieron con inteligencia artificial.</p><p>Los nombres y escudos de los clubes son de sus dueños. El juego no tiene relación con ellos ni con ninguna liga.</p></section><section><h2>Tus datos</h2><p>Tus partidas, tu perfil y tu configuración se guardan solo en este celular. El juego no los manda a ningún lado.</p><p>Se conecta a internet para bajar paquetes de clubes y versiones nuevas del juego.</p></section></div>`);
  if(ui.pf==='packs'){const T=PQ().filter(p=>!p.une&&pqBajado(p));return pfMarco(pfCab('Paquetes bajados','cfAbre'),`<div class="p2"><section><p>Borrar un paquete no toca tus partidas. Si lo volvés a necesitar, se baja de nuevo.</p>${T.length?T.map(p=>`<div class="cr2"><span>${esc(p.nombre)}<small>${p.clubes} clubes, ${mbTxt(p.bytes)} MB</small></span><button class="btn chico" data-act="cfBorra" data-v="${esc(p.id)}">Borrar</button></div>`).join(''):'<div class="cr2"><span>Todavía no bajaste ninguno</span></div>'}</section></div>`);}
  const r=AJ.ritmo||(!S.sinElegir&&S.config.ritmo)||'auto',T=PQ().filter(p=>!p.une&&pqBajado(p)),fila=(t,s,b)=>`<div class="cr2"><span>${t}${s?`<small>${s}</small>`:''}</span>${b||''}</div>`,bot=(a,t)=>`<button class="btn chico" data-act="${a}">${t}</button>`;
  return pfMarco(pfCab('Configuración'),`<div class="p2 cfg"><section><h2>El juego</h2><div class="cr2 col"><span>Cómo aparecen los resultados</span><div class="seg">${[['auto','De a uno'],['toque','Tocando'],['todos','Todos juntos']].map(([k,t])=>`<button data-act="cfRitmo" data-v="${k}" aria-pressed="${r===k}">${t}</button>`).join('')}</div></div><div class="cr2"><span>Animaciones</span><button class="sw" role="switch" aria-checked="${!AJ.quieto}" data-act="cfAnim" aria-label="Animaciones"><i></i></button></div>${fila('Paquetes bajados',T.length?`${T.map(p=>esc(p.nombre)).join(', ')}, ${mbTxt(T.reduce((a,p)=>a+(p.bytes||0),0))} MB`:'Ninguno por ahora',bot('cfPacks','Ver'))}</section>
<section><h2>Tus partidas</h2>${S.sinElegir?'':fila('Guardar una copia','La partida abierta, en un archivo',bot('partidaGuardar','Guardar'))}${fila('Abrir una copia','Desde un archivo que guardaste',bot('partidaArchivo','Abrir'))}${tiApp()&&tiApp().restaurar?fila('Recuperar compras','',bot('cfCompras','Recuperar')):''}${tiApp()?'':fila('Google Play','Vas a poder conectar tu cuenta en la app de Android')}${fila('Créditos y privacidad','',bot('cfCred','Leer'))}<input type="file" accept=".json,application/json" data-ch="fPartida" id="fPartida" hidden>${ui.packMsg?`<p class="${ui.packMsg.err?'aviso':'nota'}" role="status">${esc(ui.packMsg.t)}</p>`:''}</section></div>`);
}
const ajAplica=()=>document.documentElement.classList.toggle('quieto',!!AJ.quieto);ajAplica();
function pfAct(a,v,id){
  if(a==='pfAbre'){ui.pf='perfil';ui.pfL=null;return true;}
  if(a==='pfSale'){ui.pf=null;return true;}
  if(a==='pfEdit'){ui.pf='edit';return true;}
  if(a==='pfLg'){ui.pfL=ui.pfL===v?null:v;return true;}
  if(a==='pfC')PF.e[id]=v;else if(a==='pfPat')PF.e.pat=+v;else if(a==='pfFor')PF.e.forma=+v;
  if(/^pf(C|Pat|For)$/.test(a)){pfPone();return true;}
  if(a==='cfAbre'){ui.pf='conf';ui.packMsg=null;setTimeout(bvPreguntar);return true;}
  if(a==='cfPacks'){ui.pf='packs';return true;}
  if(a==='cfCred'){ui.pf='cred';return true;}
  if(a==='cfRitmo'){ajPone('ritmo',v);if(!S.sinElegir){S.config.ritmo=v;guardar();}return true;}
  if(a==='cfAnim'){ajPone('quieto',!AJ.quieto);ajAplica();return true;}
  if(a==='cfCompras'){tiApp().restaurar();return false;}
  if(a==='cfBorra'){(async()=>{try{await dbSacar('packs',v);const g={...(ui.bvTengo||{})};delete g[v];await dbPoner('packs','tengo',g);ui.bvTengo=g;}catch(e){}render();})();return false;}
  return false;
}
/* --- escudos corregidos: las partidas empezadas antes guardan su propia copia de cada escudo --- */
const ESC_PACK={'Sudamérica':['sudamerica'],Europa:['europa'],'Norteamérica':['norteamerica'],'Asia y Oceanía':['asia'],'África':['africa'],Mundo:['sudamerica','europa','norteamerica','asia','africa']};
async function escArregla(){
  const st=S,g=S.gid||'p1',L=ESC_PACK[S.pack&&S.pack.nombre];if(S.sinElegir||S.escV===1)return;if(!L){S.escV=1;return;}
  try{const N={};for(const k of L){const r=await fetch(PAQUETES+'escudos-'+k+'.json');if(!r.ok)return;Object.assign(N,await r.json());}
    if(S!==st)return;let n=0;for(const t of Object.values(S.teams)){const x=N[t.p+'|'+t.n];if(!x||t.escudo!=='db'||!ESC[t.id]||ESC[t.id].length!==x[0])continue;ESC[t.id]=x[1];await dbPoner('e',g+'|'+t.id,x[1]);n++;}
    S.escV=1;guardar();if(n)render();}catch(e){}
}
