/* ---------- las pantallas de los paquetes ----------
   Elegir mundo, ver un paquete antes de cargarlo, y el creador. ui.pk = {v:'elegir'|'ver'|'crear'|'club', ...}. No guardan nada: los datos son de mipaq.js (los importados) y micreador.js (los propios). */
const pkLapiz=(t=18)=>ICO('<path d="M4 20l1-4.500L16.500 4l3.500 3.500L8.500 19 4 20zM14 6.500l3.500 3.500"/>',t);
const pkMB=b=>b<104858?`${Math.max(1,Math.round(b/1024))} KB`:mbTxt(b)+' MB';
const pkMil=n=>n.toLocaleString('es-UY');
// los escudos de muestra del mundo inventado: siempre enteros, nunca cortados por el borde
const pkEsc=(M,n)=>`<div class="pk-es" aria-hidden="true">${M.slice(0,n).map((m,i)=>`<i>${typeof m==='string'?`<img src="${esc(m)}" alt="">`:escudoMuro(m,'p'+i+n)}</i>`).join('')}</div>`;
const pkCab=(t,der='')=>`<header class="pk-cab"><h1>${t}</h1><div class="acciones">${der}</div></header>`;
const pkFondo=h=>`<div class="inicio">${escenaEstadio()}<div class="bv-velo"></div><div class="pk">${h}</div></div>`;
/* --- 1. con qué mundo jugás --- */
function vPkElegir(){
  const K=ui.pk,L=K.lista||[],e=K.sel||'mundo',fila=p=>`<button class="pk-f" data-act="pkSel" data-v="${esc(p.id)}" aria-pressed="${e===p.id}"><i class="pk-ch">${p.escudos&&p.escudos[0]?(typeof p.escudos[0]==='string'?`<img src="${esc(p.escudos[0])}" alt="">`:escudoMuro(p.escudos[0],'f'+esc(p.id))):escudoMuro(['#2A3F70','#A7B2C8','l'],'v'+esc(p.id))}</i><span class="no"><b>${esc(p.nombre)}</b><small>${p.mio?'Lo hiciste vos':'Hecho por '+esc(p.autor||'alguien que no puso su nombre')}</small></span><span class="pk-kb num">${pkMB(p.peso)}</span></button>`;
  const der=K.imp?`<h2>Importar un paquete</h2><label class="pk-in"><span>Link</span><input type="url" inputmode="url" data-pk="link" placeholder="Pegá el link" value="${esc(K.link||'')}" autocomplete="off"></label>${K.err?`<p class="bv-error" role="alert">${esc(K.err)}</p>`:'<p class="pk-no">Sirven los de Drive, Dropbox y OneDrive. Antes de cargarlo vas a ver qué trae.</p>'}<div class="pk-bs"><button class="btn" data-act="pkArchivo">Buscar un archivo</button><button class="btn lleno" data-act="pkLink">Ver qué trae</button></div>`
    :`<h2>Tus paquetes</h2>${L.length?`<div class="pk-li">${L.map(fila).join('')}</div>`:'<p class="pk-no">Todavía no tenés ninguno. Un paquete cambia los clubes, los torneos y los jugadores: podés importar el de otra persona o crear el tuyo.</p>'}`;
  const p=L.find(x=>x.id===e);
  return pkFondo(`${pkCab('¿Con qué mundo jugás?',`<button class="btn" data-act="pkImp" aria-pressed="${!!K.imp}">${K.imp?'Ver los tuyos':'Importar'}</button><button class="btn" data-act="pkCrear">Crear el mío</button>`)}
<div class="pk-2"><button class="mc-p pk-mu" data-act="pkSel" data-v="mundo" aria-pressed="${e==='mundo'}"><b>Mundo Master</b><span>${K.paises||128} países y ${pkMil(K.clubes||1634)} clubes inventados</span>${pkEsc(MURO,16)}<span>Cada partida nueva tiene otros clubes y otros grandes</span></button><section class="mc-p pk-de">${der}</section></div>
<footer class="pk-pie"><button class="bv-volver" data-act="bvModo">Volver</button>${p?`<button class="btn" data-act="pkVer" data-v="${esc(p.id)}">${p.mio?'Editarlo':'Ver qué trae'}</button>`:''}<button class="btn prim" data-act="pkJugar">Jugar</button></footer>`);
}
/* --- 2. qué trae, antes de cargarlo --- */
function vPkVer(){
  const P=ui.pk.p,c=(n,t)=>`<div><b class="num">${n}</b><span>${t}</span></div>`;
  return pkFondo(`${pkCab(esc(P.nombre))}
<div class="pk-2"><section class="mc-p pk-qu"><b class="pk-au">Hecho por ${esc(P.autor||'alguien que no puso su nombre')}</b><p>${esc(P.descripcion||'No escribió ninguna descripción.')}</p>${P.escudos&&P.escudos.length?pkEsc(P.escudos,12):''}</section>
<section class="mc-p pk-tr"><h2>Qué trae</h2><div class="pk-nu">${c(P.paises,P.paises===1?'país':'países')}${c(P.torneos,'torneos')}${c(pkMil(P.clubes),'clubes')}${c(pkMil(P.jugadores),'jugadores')}${c(pkMB(P.peso),'de peso')}</div>${(P.avisos||[]).slice(0,1).map(a=>`<p class="pk-av">${esc(a)}</p>`).join('')}<p class="pk-av">Lo hizo otra persona y no lo revisamos. Tus partidas no se tocan.</p></section></div>
<footer class="pk-pie"><button class="bv-volver" data-act="pkVolver">Volver</button><button class="bv-volver" data-act="pkRepo">Reportar</button><button class="btn" data-act="pkGuarda">Guardarlo para después</button><button class="btn prim" data-act="pkEmpieza">Empezar con este paquete</button></footer>`);
}
/* --- 3. el creador --- */
const PK_TABS=[['clubes','Clubes'],['torneos','Torneos'],['clasicos','Clásicos'],['datos','Datos']];
const pkPais=()=>{const H=CDP.p.H,K=ui.pk,con=new Set(cdpLigas().map(l=>l.p));return con.has(K.pais)?K.pais:(K.pais=con.has('URU')?'URU':[...con][0]);};
const pkLiga=()=>{const K=ui.pk,L=cdpLigas().filter(l=>l.p===pkPais()).sort((a,b)=>(a.tier||1)-(b.tier||1)),l=L.find(x=>x.id===K.liga)||L[0];K.liga=l&&l.id;return[l,L];};
const pkSel=(k,l,ops,v)=>`<label class="pk-se"><span>${l}</span><select data-pk="${k}">${ops.map(([a,b])=>`<option value="${esc(a)}"${a===v?' selected':''}>${esc(b)}</option>`).join('')}</select></label>`;
// el orden que se ve es el mismo que usa la lista pegada. Se fija al entrar a la liga, así no saltan mientras se edita
function pkOrden(l){const K=ui.pk;if(!l)return[];if(!K.or||K.or.l!==l.id||K.or.n!==l.teams.length)K.or={l:l.id,n:l.teams.length,o:l.teams.slice().sort((a,b)=>cdpT(b).lv-cdpT(a).lv)};return K.or.o.map(cdpT).filter(Boolean);}
function vPkCrear(){
  const K=ui.pk,H=CDP.p.H,[l,L]=pkLiga(),ps=[...new Set(cdpLigas().map(x=>x.p))].sort((a,b)=>String(H.paises[a]).localeCompare(H.paises[b]));
  const T=pkOrden(l);
  const ra=(a,t,s)=>`<button class="pk-ra" data-act="${a}"><b>${t}</b><span>${s}</span></button>`;
  const der=K.pega?`<h2>Pegar una lista de nombres</h2><p class="pk-no">Un nombre por renglón, en el orden de la lista. Los que falten quedan como están.</p><textarea data-pk="lista" rows="5" placeholder="Un club por renglón" aria-label="Nombres de los clubes">${esc(K.lista0||'')}</textarea>${K.err?`<p class="bv-error" role="alert">${esc(K.err)}</p>`:''}<div class="pk-bs"><button class="btn" data-act="pkPega">Cancelar</button><button class="btn lleno" data-act="pkPone">Cambiar los nombres</button></div>`
    :`<h2>Hacerlo rápido</h2><div class="pk-rs">${ra('pkPega','Pegar una lista de nombres','Cambia toda la liga de una vez')}${ra('pkCsv','Cargar una planilla','Desde Excel o Google Sheets')}${ra('pkComp','Completar con inventados','El juego llena lo que te falte')}</div>`;
  return`<div class="pkc"><div class="top">${CASA_BTN('pkSale','','Salir del creador')}<div class="pk-no0"><button data-act="pkTab" data-v="datos"><b>${esc(H.nombre)}</b>${pkLapiz(16)}</button><small>${CDP.falla?esc(CDP.falla):'Guardado'}</small></div><div class="acciones"><button class="btn" data-act="pkProbar">Probarlo</button><button class="btn prim" data-act="pkComparte">Compartir</button></div></div>
<nav class="tabs">${PK_TABS.map(([k,t])=>`<button data-act="pkTab" data-v="${k}" aria-current="${(K.tab||'clubes')===k}">${t}</button>`).join('')}</nav>
<div class="pk-2 pk-cu"><section class="mc-p pk-cl"><div class="pk-fi">${pkSel('pais','País',ps.map(p=>[p,H.paises[p]||p]),l&&l.p)}${pkSel('liga','Liga',L.map(x=>[x.id,x.name]),l&&l.id)}</div><div class="pk-li">${T.map(t=>`<button class="pk-f" data-act="pkClub" data-v="${esc(t.id)}">${kitCam(cdpKit(t),{w:34,borde:1})}<span class="no"><b>${esc(t.n)}</b></span><span class="nv ${nvC(Math.round(t.lv))}">${Math.round(t.lv)}</span><i class="pk-la">${pkLapiz()}</i></button>`).join('')}</div></section><section class="mc-p pk-de">${der}</section></div></div>`;
}
/* --- 4. un club --- */
function vPkClub(){
  const K=ui.pk,t=cdpT(K.club),I=t.info||{},k=cdpKit(t),e=(t.k||'l').split(':')[0],P=cdpPlantel(t.id).map((j,i)=>[j,i]).sort((a,b)=>'PDMA'.indexOf(a[0][2])-'PDMA'.indexOf(b[0][2])||b[0][5]-a[0][5]);
  const ca=(c,l,v,m)=>`<label class="pk-in"><span>${l}</span><input type="text" data-pk="${c}" value="${esc(v||'')}" maxlength="${m}" autocomplete="off"></label>`,co=(c,l)=>`<label class="pk-co"><input type="color" data-pk="${c}" value="${esc(t[c]||(c==='c1'?k.a:k.b))}"><span>${l}</span></label>`;
  return`<div class="pkc pkl"><header class="pk-cab">${CASA_BTN('mcAtras','pk','Volver a los clubes').replace('data-act="mcAtras"','data-act="pkAtras"')}<h1>${esc(t.n)}</h1><div class="acciones"><button class="btn" data-act="pkDeshacer"${CDP.p.un&&CDP.p.un.length?'':' disabled'}>Deshacer</button><button class="btn prim" data-act="pkAtras">Listo</button></div></header>
<div class="pk-3"><section class="mc-p pk-ca">${kitCam(k,{w:150,borde:1})}<div class="pk-eq">${t.escudo?`<img src="${esc(t.escudo)}" alt="Escudo">`:escudoMuro([k.a,k.b,{l:'l',r:'f',x:'b',z:'b',m:'m',a:'h',h:'h'}[e]||'l'],'cl')}</div><button class="btn chico" data-act="pkFoto">${t.escudo?'Cambiar imagen':'Poner una imagen'}</button></section>
<section class="mc-p pk-da">${ca('n','Nombre',t.n,CDP_LIM.club)}<div class="pk-d2">${ca('s','Sigla',t.s,3)}${ca('ciudad','Ciudad',I.ciudad,CDP_LIM.ciudad)}</div><div class="pk-cs">${co('c1','Color 1')}${co('c2','Color 2')}</div><span class="pk-en">Camiseta: <b>${esc(KIT_N[e])}</b></span><div class="pk-est" role="group" aria-label="Estilo de camiseta">${CDP_EST.map(x=>`<button data-act="pkEst" data-v="${x.k}" aria-pressed="${x.k===e}" aria-label="${esc(x.n)}">${kitCam({...k,e:x.k},{w:46,borde:1})}</button>`).join('')}</div></section>
<section class="mc-p pk-ju"><div class="pk-jt"><h2>Jugadores</h2><button class="btn chico" data-act="pkPegaJ">Pegar una lista</button></div><div class="pk-li">${P.map(([j,i])=>`<button class="pk-f" data-act="pkJug" data-v="${i}"><span class="d num">${j[1]||''}</span><span class="no"><b>${esc((w=>w===j[0]?w:j[0][0]+'. '+w)(apellidoJ(j[0],j[3])))}</b></span>${puj(j)}<span class="nv ${nvC(j[5])}">${j[5]}</span></button>`).join('')}</div></section></div></div>`;
}
// después de dibujar: la tira de camisetas queda en la elegida, y la lista donde estaba
function pkTras(){const K=ui.pk,e=$('.pk-est'),b=e&&e.querySelector('[aria-pressed=true]'),l=$('.pk-cl .pk-li');if(b)e.scrollLeft=K.x!=null?K.x:b.offsetLeft-e.offsetLeft-60;if(e&&b&&(b.offsetLeft-e.offsetLeft<e.scrollLeft||b.offsetLeft-e.offsetLeft+60>e.scrollLeft+e.clientWidth))e.scrollLeft=b.offsetLeft-e.offsetLeft-60;K.x=null;if(l&&K.y)l.scrollTop=K.y;}
const vPk=()=>(setTimeout(pkTras),{elegir:vPkElegir,ver:vPkVer,crear:vPkCrear,club:vPkClub}[ui.pk.v]||vPkElegir)();
function pkAct(a,v){
  const K=ui.pk;K.err='';
  if(a==='pkSel')K.sel=v;else if(a==='pkImp')K.imp=!K.imp;else if(a==='pkVer'){const p=K.lista.find(x=>x.id===v);if(p&&!p.mio){K.p=p;K.v='ver';}}
  else if(a==='pkVolver')K.v='elegir';else if(a==='pkTab')K.tab=v;else if(a==='pkClub'){K.y=($('.pk-cl .pk-li')||{}).scrollTop||0;K.club=v;K.v='club';}
  else if(a==='pkAtras'){K.v='crear';}else if(a==='pkPega'){K.pega=!K.pega;K.lista0='';}
  else if(a==='pkPone'){const v=cdpRenombraVe(K.liga,($('[data-pk=lista]')||{}).value||'');if(!v.mal){const T=pkOrden(cdpC(K.liga));v.pares=v.pares.map(([,,n],i)=>[T[i].id,T[i].n,n]);}const r=v.mal?v:cdpRenombra(K.liga,v);if(r.mal)K.err=r.mal;else K.pega=0;}
  else if(a==='pkEst'){K.x=($('.pk-est')||{}).scrollLeft||0;cdpClub(K.club,{e:v});}
}
document.addEventListener('change',e=>{const k=e.target.dataset&&e.target.dataset.pk,K=ui.pk;if(!k||!K)return;const v=e.target.value;
  if(k==='pais'||k==='liga'){K[k]=v;if(k==='pais')K.liga=null;}else if(k==='link'){K.link=v;return;}else if(k==='lista'){K.lista0=v;return;}
  else{const r=cdpClub(K.club,{[k]:v});if(r.mal)alert(r.mal);}render();});
