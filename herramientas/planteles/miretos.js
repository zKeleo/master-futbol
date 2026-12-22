/* ---------- los retos de Mi club ----------
   Un reto es una carrera de Mi club con una regla y un final. Se eligen antes de firmar (ui.mcn.paso 'retos' y 'rtclub'). Lo del reto en curso va en
   S.mc.rt: {k (cuál), t (club), y0 (año en que empezó), fin ('si', 'no' o nada), por (por qué terminó), visto (ya se mostró el cartel), y lo propio
   de cada uno: l (liga, en Ocho fechas), des (cómo era el descenso antes), cu (la copa), de (la deuda), per (derrotas de local del año), g y a (clásicos ganados
   y años con clásico), ps (países ganados), sin (clave del jugador que no puede jugar en Diez hombres)}. Las medallas van aparte, en localStorage RT_CLAVE, para que queden al empezar otra partida. */
const RT_CLAVE='master-futbol.medallas';
const RT_EMPATE=true; // en Dueño del clásico, empatar no hace perder el reto (con false casi no se puede ganar)
// [título, frase, de qué va, ganás si, con qué club, cuánto dura, años]
const RETOS={
  ocho:['Ocho fechas','Salvalo del descenso','El técnico se fue y te llaman a vos. El club está último y quedan 8 fechas.','No desciende','El que quieras','8 fechas',1],
  asc:['De abajo a la copa','','Agarrás un club del ascenso y lo llevás a jugar la copa más grande.','','Uno del ascenso','4 temporadas',4],
  can:['Solo la cantera','Campeón sin comprar','No podés comprar a nadie. Jugás con los que hay y los que suban.','Salís campeón','Uno de Primera','5 temporadas',5],
  cla:['Dueño del clásico','No pierdas ninguno en 2 años','Todos los clásicos de la liga, durante dos años. Empatar vale, perder no.','No perdés ninguno','Uno con clásico','2 temporadas',2],
  fun:['Club fundido','Pagá sin descender','El club está en rojo y no se puede fichar. Vendé, ganá y pagá.','Pagás y no bajás','El que quieras','1 temporada',1],
  inv:['Invicto','Campeón sin perder en casa','Salir campeón sin perder de local en toda la liga. Si perdés, queda el año que viene.','Campeón invicto en casa','Uno de Primera','5 temporadas',5],
  chi:['El más chico','Campeón con el peor','Agarrás al más flojo de la liga y lo llevás a lo más alto.','Salís campeón','El peor de cada liga','8 temporadas',8],
  pai:['Tres países','Campeón en tres distintos','Salís campeón, armás la valija y vas a ganar a otro lado.','Tres ligas ganadas','Uno de Primera','12 temporadas',12],
  mal:['La maldición','La copa que nunca ganó','Hay una copa que tu club nunca pudo levantar. Te trajeron para eso.','La levantás','Uno que no la tenga','5 temporadas',5],
  diez:['Diez hombres','Un año sin tu mejor jugador','Tu figura se rompió los ligamentos y no juega en todo el año. Igual te exigen.','Llegás al puesto pedido','Uno de Primera','1 temporada',1]};
// los dos extra: se ven cuando hay tienda y se juegan después de cualquier compra (rtExtra y tiHay están en miayudas.js)
const RT_X=['mal','diez'],rtAbre=()=>typeof rtExtra==='function'&&!!rtExtra(),rtSeVen=()=>rtAbre()||typeof tiHay==='function'&&!!tiHay();
const rtLos=()=>Object.keys(RETOS).filter(k=>rtSeVen()||!RT_X.includes(k)),rtCand=k=>RT_X.includes(k)&&!rtAbre();
const RT_IC={mal:'<path d="M7 4.500h10V10a5 5 0 0 1-10 0zM12 15v3M8.500 19.500h7M13 5l-2 3 2.500 1.500-2 3"/>',diez:'<circle cx="12" cy="8" r="3.500"/><path d="M5.500 19.500c.5-4 3-6 6.500-6s6 2 6.500 6M4 4l16 16"/>',cand:'<rect x="6" y="11" width="12" height="8.500" rx="2"/><path d="M8.500 11V8.500a3.500 3.500 0 0 1 7 0V11"/>',ocho:'<circle cx="12" cy="13" r="7.5"/><path d="M12 9v4l3 2M9.500 3h5"/>',asc:'<path d="M4 19h4v-4h4v-4h4V7h4"/>',can:'<path d="M12 20v-9M12 13c0-4-3-6-7-6 0 4 3 6 7 6zM12 11c0-3.500 2.500-5.500 6.500-5.500 0 3.700-2.500 5.500-6.500 5.500z"/>',cla:'<path d="M5 5l14 14M19 5L5 19"/>',fun:'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3.2"/><path d="M6.500 6.500l3.200 3.200M17.500 6.500l-3.200 3.200M6.500 17.500l3.200-3.200M17.500 17.500l-3.200-3.200"/>',inv:'<path d="M12 3.500l7 2.500v5.500c0 4.500-3 7.500-7 9-4-1.500-7-4.500-7-9V6z"/>',chi:'<path d="M4 19V9h4v10M10 19V5h4v14M16 19v-4h4v4"/>',pai:'<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c5 5 5 11 0 16M12 4c-5 5-5 11 0 16"/>',med:'<circle cx="12" cy="14.500" r="5"/><path d="M8.500 10.500L6 4M15.500 10.500L18 4"/>'};
const rtAnda=k=>{const r=S&&S.mc&&S.mc.rt;return!!r&&!r.fin&&(!k||r.k===k);};
const rtMed=()=>{try{const x=JSON.parse(localStorage.getItem(RT_CLAVE));return Array.isArray(x)?x:[];}catch(e){return[];}};
const rtTemp=n=>`${n} ${n===1?'temporada':'temporadas'}`;
/* --- con qué clubes se puede --- */
const rtClubes=l=>l.teams.filter(t=>S.teams[t]&&!S.teams[t].filial&&S.jug[t]);
const rtUltima=id=>{const L=S.se.ligas[id];if(!L)return 0;return L.etapas?Math.max(0,...L.etapas.filter(e=>e.tipo!=='llave'&&e.n0===L.teams.length).map(e=>e.hasta)):L.rounds.length;}; // la última fecha en la que juegan todos, sin las etapas de los de arriba
const rtBaja=l=>l.baja&&(l.baja.n|0)>0&&!!comp(l.baja.a);
function rtCopa(p){const L=ligas().filter(l=>l.p===p&&l.tier===1).map(l=>l.id),C=copas().filter(c=>c.p==='INT'&&c.cuando==='durante'),va=(c,d)=>c.fuentes.some(f=>L.includes(f.liga)&&(f.desde||1)<=d);return C.find(c=>va(c,1))||C.find(c=>va(c,99))||null;}
const rtRiv=(t,l)=>rivalesClasicos(t).map(x=>x[0]).filter(r=>l.teams.includes(r));
// la copa más importante que el club juega este año y nunca ganó, ni en la historia del paquete ni en la partida. A una internacional tiene que llegar con algo de equipo
function rtDebe(t,T=titulos()){
  const e=S.teams[t],I=(e.info&&e.info.tit)||{};
  return copas().filter(c=>c.cuando==='durante'&&!c.efecto&&c.tit&&(c.p==='INT'||c.p===e.p)).sort((a,b)=>(b.p==='INT')-(a.p==='INT')).find(c=>{
    const q=S.se.copas[c.id],L=q&&q.teams;if(!L||!L.includes(t)||+I[c.tit]||((T[t]||{})[c.id]||[]).length||((S.campeones&&S.campeones[c.id])||[]).some(x=>x[1]===t))return false;
    return c.p!=='INT'||L.filter(x=>S.teams[x]&&S.teams[x].lv>e.lv).length<Math.max(4,L.length*.3);})||null;
}
// Diez hombres: el mejor del plantel y el puesto que hay que alcanzar sin él
const rtFigura=t=>S.jug[t].slice().sort((a,b)=>b[5]-a[5]||valorJ(b,t)-valorJ(a,t))[0];
const RT_VARA=.7;
function rtVara(t,l){const r=l.teams.filter(x=>S.teams[x].lv>S.teams[t].lv).length+1,p=r<=2?1:Math.max(2,Math.ceil(r*RT_VARA));return{t:p===1?'Salir campeón':`Terminar entre los ${p} primeros`,pos:p};}
function rtPueden(k){ // [club, liga], por liga y del mejor al peor
  const o=[],TT=k==='mal'?titulos():null;for(const l of ligas()){if(l.p==='INT')continue;const T=rtClubes(l).sort((a,b)=>S.teams[b].lv-S.teams[a].lv);if(T.length<4)continue;const a1=l.tier===1;
    if(k==='chi'){if(a1)o.push([T[T.length-1],l]);continue;}
    if(k==='ocho'?!rtBaja(l)||rtUltima(l.id)<16:k==='fun'?!rtBaja(l):k==='asc'?a1||!rtCopa(l.p):k==='cla'?false:!a1)continue;
    for(const t of T)if((k!=='cla'||rtRiv(t,l).length)&&(k!=='mal'||rtDebe(t,TT)))o.push([t,l]);}
  return k==='pai'&&new Set(o.map(x=>x[1].p)).size<3?[]:o;
}
const rtDeuda=t=>redPl(ecNace(t).i0*.35);
/* --- empezar --- */
function rtEmpezar(k,t){
  const N=ui.mcn,m=S.mc,his=N.his=m?m.his:N.his||[];N.av='';
  if(m){rtDescenso();S.mc=null;if(S.se.fecha>0){while(!S.se.fin)jugarFecha();nuevaTemporada();}} // otro reto en la misma partida: el mundo sigue y empezás el año que viene
  if(!rtPueden(k).some(x=>x[0]===t)){N.rt=k;N.t=null;N.av=`${nombre(t)} terminó el año y ya no sirve para este reto. Elegí otro.`;return false;} // mientras tanto cambió de categoría
  let l=ligas().find(l=>l.teams.includes(t));const r={k,t,y0:S.year,fin:null},pl=RETOS[k][6];N.con=null;
  if(k==='ocho'){r.l=l.id;const d=l.descenso;if(d&&d!=='anual'){r.des=d;l.descenso='anual';}rtHundir(t,l.id);}
  l=ligas().find(l=>l.teams.includes(t));S.mcEco={};const g=k==='ocho'?rtPasado(t):null,cu=k==='mal'?rtDebe(t):null,vara=k==='diez'?rtVara(t,l):null;mcFirmar(t);const M=S.mc;M.his=his;M.rt=r;M.hasta=S.year+pl-1;
  if(g){Object.assign(M,g);mcMejores();M.pide={t:'Salvarse del descenso',pos:l.teams.length-l.baja.n};}
  if(k==='asc')r.cu=rtCopa(l.p).id;
  if(k==='fun'){r.de=rtDeuda(t);M.plata=-r.de;}
  if(k==='cla')r.g=r.a=0;if(k==='inv')r.per=0;if(k==='pai')r.ps=[];
  if(k==='mal')r.cu=cu.id;
  if(k==='diez'){r.sin=jk(rtFigura(t));M.les[r.sin]=S.se.total+1;M.pide=vara;M.on=[];mcMejores();}
  return true;
}
// juega el año hasta que falten 8 fechas. Al club le va mal hasta quedar último, pero sin despegarse tanto que no se pueda salvar
function rtHundir(t,id){
  const foto=JSON.stringify(S),F=rtUltima(id)-8,ver=()=>{const o=ordenDescenso(id),P=Object.fromEntries(posiciones(id).map(r=>[r.id,r.pts])),n=comp(id).baja.n;return{u:o[o.length-1]===t,otro:P[o[o.length-1]===t?o[o.length-2]:o[o.length-1]]-P[t],salva:P[o[o.length-n-1]]-P[t]};};
  for(let k=0;k<5;k++){ // si no quedó último, o quedó demasiado lejos, se juega de nuevo
    if(k){S=JSON.parse(foto);CLAS_DE=null;PLANT.clear();}
    const T=S.teams[t],lv0=T.lv;
    while(S.se.fecha<F){const v=ver(),q=F-S.se.fecha,bien=v.u&&S.se.fecha>3&&v.otro>=(q>5?3:1)&&v.salva>=2;T.lv=S.se.fecha<2?lv0-12:bien?(v.salva>3?lv0+30:lv0):lv0-(q<7?95:55);jugarFecha();T.lv=lv0;}
    const v=ver();if(v.u&&v.salva<=5)break;
  }
}
// lo que el club ya jugó este año sin vos: quién pudo hacer los goles y cuántos partidos lleva cada uno
function rtPasado(t){
  const P=plantelGol(t),L=S.jug[t],pg=P.map(p=>[p.n,p.ap,jk(L[p.j]),p.w,-1]),al={},pj={},J=mrcJugo(t),q=pg.map((_,i)=>i);
  for(const[cid,,a,b,ga,gb]of J)al[mcClave(cid,a,b,ga,gb)]=q;
  for(const j of L){const o=L.filter(x=>x[2]===j[2]&&x[5]>j[5]).length,O=ONCE[j[2]];pj[jk(j)]=Math.min(J.length,Math.max(Math.ceil(golesDe(t,L.indexOf(j)).g*.7),Math.round(J.length*(o<O?.85:o<O*2?.45:.1))));}
  return{pg,al,pj};
}
// en Ocho fechas baja el último de la tabla, sin promedios. Al terminar, la liga vuelve a su regla
function rtDescenso(){const r=S.mc&&S.mc.rt;if(r&&r.des){const l=comp(r.l);if(l)l.descenso=r.des;delete r.des;}}
/* --- mientras se juega --- */
function rtFin(ok,por){
  const M=S.mc,r=M.rt;r.fin=ok?'si':'no';r.por=por;r.y=S.year;r.c=M.club;if(!ok)return;
  const T=S.teams[M.club],e=T.escudo==='db'?ESC[M.club]:T.escudo,l=rtMed().filter(x=>!(x.k===r.k&&x.n===T.n));l.unshift({k:r.k,n:T.n,c:colores(T),e:e&&e.length<4e4?e:null,y:S.year});
  try{localStorage.setItem(RT_CLAVE,JSON.stringify(l.slice(0,60)));}catch(x){try{localStorage.setItem(RT_CLAVE,JSON.stringify(l.slice(0,60).map(q=>({...q,e:null}))));}catch(y){}}
}
function rtPartido(cid,h,a,gh,ga){
  if(!rtAnda()||!S.se.ligas[cid])return;const r=S.mc.rt,t=S.mc.club,d=t===h?gh-ga:ga-gh,o=t===h?a:h;
  if(r.k==='inv'&&d<0&&t===h)r.per++;
  if(r.k==='cla'&&clasicoNombre(h,a)){r.ya=S.year;if(d>0)r.g++;else if(d||!RT_EMPATE)rtFin(false,`${d?'Perdiste':'Empataste'} el clásico con ${nombre(o)}, ${t===h?gh:ga} a ${t===h?ga:gh}.`);}
}
function rtFecha(){ // Ocho fechas se define cuando termina la liga, aunque falten copas. Si su liga pone equipos en una promoción, se espera
  if(rtAnda('mal')){const r=S.mc.rt,c=S.se.copas[r.cu],n=nomComp(r.cu);if(c&&c.champ===S.mc.club)rtFin(true,`${nombre(S.mc.club)} ganó ${artCopa(n)} ${n} por primera vez.`);else if(rtQuedan()<=1&&rtCopaVa(r.cu)==='no')rtFin(false,`Era la última oportunidad y ${nombre(S.mc.club)} quedó afuera de la copa.`);return;}
  if(!rtAnda('ocho'))return;const r=S.mc.rt,l=comp(r.l),f=rtUltima(r.l);if(S.se.fin||S.se.fecha<f||Object.values(S.se.copas).some(c=>c.def.efecto&&c.def.efecto.arriba===r.l&&c.def.fuentes.some(x=>x.liga===r.l)))return;
  rtOcho(!ordenDescenso(r.l).slice(-l.baja.n).includes(S.mc.club));
}
// cómo viene el club en una copa este año: 'sin' (no la juega), 'no' (ya quedó afuera) o 'si'
function rtCopaVa(id){const c=S.se.copas[id],t=S.mc.club;if(!c||!c.teams)return'si';if(!c.teams.includes(t))return'sin';if(c.champ)return c.champ===t?'si':'no';const K=(c.ko||[]).filter(Boolean);
  if(K.length&&!K[0].ties.some(x=>x.a===t||x.b===t))return'no';return K.some(R=>R.ties.some(x=>!x.bye&&(x.a===t||x.b===t)&&x.w&&x.w!==t))?'no':'si';}
const rtOcho=ok=>rtFin(ok,ok?`${nombre(S.mc.club)} se queda en ${comp(S.mc.rt.l).name}. Nadie daba nada por ustedes.`:`${nombre(S.mc.club)} se fue al descenso.`);
function rtCierre(h){
  if(rtAnda()){const M=S.mc,r=M.rt,t=M.club,id=Object.keys(h.ligas).find(k=>h.ligas[k].tabla.some(x=>x[0]===t)),l=id&&h.ligas[id],camp=!!l&&l.tier===1&&campeonesDe(l).includes(t),bajo=!!l&&l.desc.includes(t),q=rtQuedan()-1,no=x=>rtFin(false,x);
    if(r.k==='ocho')rtOcho(!bajo);
    else if(r.k==='fun'){if(bajo)no(`${nombre(t)} se fue al descenso.`);else if(M.plata>=0)rtFin(true,`Pagaste los ${plata(r.de)} y el club sigue en ${l.name}.`);else no(`Terminó el año y todavía debés ${plata(-M.plata)}.`);}
    else if(r.k==='cla'){if(r.ya===S.year)r.a++;if(r.a>=2)rtFin(true,`Dos años sin perder un clásico${r.g?`, y ganaste ${r.g}`:''}. No se habla de otra cosa.`);else if(S.year-r.y0>=3)no('Hace mucho que no hay clásico: ya no están en la misma liga.');}
    else if(r.k==='pai'){const p=S.teams[t].p;if(camp&&!r.ps.includes(p))r.ps.push(p);if(r.ps.length>=3)rtFin(true,`Campeón en ${r.ps.map(x=>PAISES[x]||x).join(', ').replace(/, ([^,]*)$/,' y $1')}.`);else if(q<=0)no(`Se terminó el tiempo: ganaste en ${r.ps.length} ${r.ps.length===1?'país':'países'}.`);}
    else if(r.k==='mal'){const c=h.copas[r.cu],n=nomComp(r.cu);if(c&&c.champ===t)rtFin(true,`${nombre(t)} ganó ${artCopa(n)} ${n} por primera vez.`);else if(q<=0)no('Se terminó el tiempo y la copa sigue sin aparecer.');}
    else if(r.k==='diez'){const p=l?l.tabla.findIndex(x=>x[0]===t)+1:99,s=r.sin.split('|')[0],ok=camp||p<=M.pide.pos;if(ok&&!(M.pide.pos===1&&!camp))rtFin(true,camp?`Campeón de ${l.name} sin ${s}.`:`Terminaste ${p}.º sin ${s}. Pedían ${M.pide.pos===2?'el 2.º puesto':`entre los ${M.pide.pos} primeros`}.`);else no(camp||M.pide.pos>1?`Terminaste ${p}.º y pedían entre los ${M.pide.pos} primeros.`:`Había que salir campeón y terminaste ${p}.º.`);}
    else if(r.k!=='asc'){
      if(camp&&(r.k!=='inv'||!r.per))rtFin(true,{can:`Campeón de ${l.name} sin comprar a nadie.`,inv:`Campeón de ${l.name} sin perder en casa.`,chi:`El más chico salió campeón de ${l.name}.`}[r.k]);
      else if(q<=0)no(r.k==='inv'&&camp?'Saliste campeón, pero perdiste en casa.':'Se terminó el tiempo y no llegó el título.');if(r.k==='inv')r.per=0;}
    if(r.k!=='pai'){if(!r.fin){M.ofs=[];if(M.fuera){M.fuera=false;M.conf=30;}}} // firmaste por todo el reto: no te echan ni te vienen a buscar
    else if(!r.fin&&!M.fuera&&r.ps.includes(S.teams[t].p))rtAfuera();}
  rtDescenso();
}
// en Tres países, el que ya ganó en uno siempre recibe un llamado de otro
function rtAfuera(){
  const M=S.mc,r=M.rt,yo=S.teams[M.club],C=ligas().filter(l=>l.tier===1&&l.p!=='INT'&&!r.ps.includes(l.p)).flatMap(l=>rtClubes(l)).filter(t=>Math.abs(S.teams[t].lv-yo.lv)<=12||0).sort((a,b)=>(contClub(S.teams[a].p)!==contClub(yo.p))-(contClub(S.teams[b].p)!==contClub(yo.p))||Math.abs(S.teams[a].lv-yo.lv-2)-Math.abs(S.teams[b].lv-yo.lv-2)).slice(0,8);
  if(M.ofs.some(o=>!r.ps.includes(S.teams[o.t].p)))return;const T=C.length?C:ligas().filter(l=>l.tier===1&&l.p!=='INT'&&!r.ps.includes(l.p)).map(l=>rtClubes(l)[0]).filter(Boolean);if(!T.length)return;
  const t=T[Math.floor(Math.random()*T.length)];M.ofs=[M.hasta<=S.year?{t,v:0}:{t,v:M.cl,p:1},...M.ofs.slice(0,1)];
}
function rtNueva(){
  if(!rtAnda())return;const M=S.mc,r=M.rt;if(r.k==='pai')return;
  if(M.hasta<r.y0+RETOS[r.k][6]-1)M.hasta=r.y0+RETOS[r.k][6]-1;
  if(r.k!=='asc')return;const c=S.se.copas[r.cu],n=nomComp(r.cu);
  if(c&&c.teams&&c.teams.includes(M.club))rtFin(true,`${nombre(M.club)} juega la ${n} este año.`);else if(rtQuedan()<=0)rtFin(false,`Pasaron 4 temporadas y ${nombre(M.club)} no llegó a la ${n}.`);
}
const rtQuedan=()=>{const r=S.mc.rt;return r.y0+RETOS[r.k][6]-S.year;}; // las temporadas que faltan, contando esta
// la fila de La semana: cómo viene el reto
function rtFila(){
  if(!rtAnda())return[];const M=S.mc,r=M.rt,t=M.club,q=rtQuedan(),l=mcLiga(),pz=q===1?'Es la última temporada':`Quedan ${rtTemp(q)}`;let a='',b=pz;
  if(r.k==='ocho'){const f=rtUltima(r.l)-S.se.fecha,o=ordenDescenso(r.l),n=comp(r.l).baja.n,P=Object.fromEntries(posiciones(r.l).map(x=>[x.id,x.pts])),i=o.indexOf(t),aba=i>=o.length-n,d=Math.abs(P[o[aba?o.length-n-1:o.length-n]]-P[t]);
    const pt=`${d} ${d===1?'punto':'puntos'}`;a=aba?(d?`Estás a ${pt} de salvarte`:'Estás abajo por la diferencia de goles'):d?`Hoy te salvás por ${pt}`:'Hoy te salvás por la diferencia de goles';b=f>0?`${f===1?'Queda 1 fecha':`Quedan ${f} fechas`}`:'Falta la promoción';}
  else if(r.k==='can')a='Salí campeón sin comprar a nadie';
  else if(r.k==='chi')a='Salí campeón con el más chico';
  else if(r.k==='inv')a=r.per?'Ya perdiste en casa este año. Queda el próximo':'Seguís invicto en casa';
  else if(r.k==='fun'){a=M.plata<0?`Debés ${plata(-M.plata)}`:'No debés nada. Falta no descender';b='Se define al terminar el año';}
  else if(r.k==='asc'){a=l&&l.tier>1?`Hay que subir y llegar a la ${esc(nomComp(r.cu))}`:`Clasificá a la ${esc(nomComp(r.cu))}`;}
  else if(r.k==='pai'){const g=r.ps.length;a=g?`Ganaste en ${r.ps.map(x=>PAISES[x]||x).join(' y ')}. Te ${g===2?'falta 1':'faltan 2'}`:'Todavía no ganaste en ningún país';}
  else if(r.k==='mal'){const n=nomComp(r.cu),v=rtCopaVa(r.cu);a=`Ganá ${artCopa(n)} ${esc(n)}`;b=v==='sin'?`Este año no la jugás. ${pz}`:v==='no'?`Quedaste afuera. ${pz}`:pz;}
  else if(r.k==='diez'){const p=mcPos(t);a=M.pide.pos===1?'Salí campeón':`Terminá entre los ${M.pide.pos} primeros`;b=`Sin ${esc(r.sin.split('|')[0])}${p?`. Vas ${p[0]}.º`:''}`;}
  else if(r.k==='cla'){let x=null;for(const id in S.se.ligas){const R=S.se.ligas[id].rounds;for(let f=S.se.fecha;f<R.length&&!x;f++)for(const m of R[f]||[])if((m[0]===t||m[1]===t)&&clasicoNombre(m[0],m[1]))x=[f+1,m[0]===t?m[1]:m[0]];if(x)break;}
    a=r.g?`Ganaste ${r.g} y no perdiste ninguno`:'No pierdas ningún clásico';b=x?`El próximo es con ${esc(nombre(x[1]))}, en la fecha ${x[0]}`:r.a+(r.ya===S.year?1:0)>=2?'Ya no quedan. Terminá el año':'Este año ya no hay más';}
  return[`<div class="mc-f rt-f">${ICO(RT_IC[r.k],22)}<span><small>Reto: ${RETOS[r.k][0]}</small>${a}<small>${b}</small></span></div>`];
}
/* --- lo que se ve --- */
const rtEsc=(m,w=26)=>m.e?`<img src="${esc(m.e)}" alt="${esc(m.n)}" width="${w}" style="height:${Math.round(w*1.15)}px">`:`<i class="dot" role="img" aria-label="${esc(m.n)}" style="--c1:${esc(m.c[0])};--c2:${esc(m.c[1])};width:${w}px;height:${Math.round(w*1.15)}px"></i>`;
const rtCuando=p=>{const c=rtCopa(p)||copas().find(c=>c.p==='INT'&&c.cuando==='durante');return c?c.name:'copa';};
function vRetos(){
  const N=ui.mcn,V=rtLos(),k=N.rt=V.includes(N.rt)?N.rt:'ocho',ca=rtCand(k),M=rtMed().filter(m=>V.includes(m.k)),cp=rtCuando(N.dt.p),R=RETOS[k],mias=M.filter(m=>m.k===k),hay=!ca&&rtPueden(k).length;
  const ga=new Set(M.map(m=>m.k)).size;
  return`<div class="mcw"><header class="mc-top">${CASA_BTN('rtAtras','','Volver')}<div class="mc-tit"><h1>Retos</h1><p>Una carrera con un objetivo y un final</p></div><div class="rt-cu"><b class="num">${ga}</b><small>de ${V.length} ganados</small></div></header>
<div class="rt-g"><section class="rt-l${V.length>8?' mas':''}" role="group" aria-label="Retos">${V.map(x=>`<button data-act="rtVer" data-v="${x}" aria-pressed="${x===k}"${RT_X.includes(x)?' class="ex"':''}>${ICO(RT_IC[x],24)}<span><b>${RETOS[x][0]}</b><small>${x==='asc'?`Del ascenso a la ${esc(cp.replace(/^Copa (?=Libertadores)/,''))}`:RETOS[x][1]}</small></span>${M.some(m=>m.k===x)?`<em role="img" aria-label="Ganado">${ICO(RT_IC.med,20)}</em>`:rtCand(x)?`<em role="img" aria-label="Cerrado">${ICO(RT_IC.cand,18)}</em>`:''}</button>`).join('')}</section>
<section class="rt-d"><h2>${R[0]}</h2><p>${R[2]}</p><dl><div><dt>Ganás si</dt><dd>${k==='asc'?'Jugás esa copa':R[3]}</dd></div><div><dt>Con qué club</dt><dd>${R[4]}</dd></div><div><dt>Cuánto dura</dt><dd>${R[5]}</dd></div>${ca?'':`<div>${mias.length?`<dt>Lo ganaste con</dt><dd class="rt-e">${mias.slice(0,4).map(m=>rtEsc(m,20)).join('')}</dd>`:'<dt>Si ganás</dt><dd>Medalla, y podés seguir</dd>'}</div>`}</dl>${ca?'<p class="rt-ab">Se abre con cualquier compra</p><button class="btn" data-act="tiAbrir">Ver la tienda</button>':`<button class="btn prim" data-act="rtElegir" ${hay?'':'disabled'}>${hay?'Elegir el club':k==='pai'?'Falta un paquete con 3 países':'No se puede con este paquete'}</button>`}</section></div></div>`;
}
function vRtClubes(){
  const N=ui.mcn,k=N.rt,A=rtPueden(k),ps=[...new Set(A.map(x=>x[1].p))],un=k==='chi',p=N.p=ps.includes(N.p)?N.p:ps.includes(N.dt.p)?N.dt.p:ps[0],ls=[...new Set(A.filter(x=>x[1].p===p).map(x=>x[1]))],l=ls.find(x=>x.id===N.l)||ls[0];if(l)N.l=l.id;
  const V=un?A.slice().sort((a,b)=>(b[1].p===p)-(a[1].p===p)):A.filter(x=>x[1]===l);if(!V.some(x=>x[0]===N.t))N.t=V.length?V[0][0]:null;
  const nota=k==='ocho'&&l&&l.descenso&&l.descenso!=='anual'?'<p class="rt-n">En este reto baja el último de la tabla, sin promedios.</p>':'';
  const TT=k==='mal'?titulos():null,extra=(t,l)=>{const T=rtClubes(l).sort((a,b)=>S.teams[b].lv-S.teams[a].lv),r=T.indexOf(t)+1;return k==='fun'?`<small>Debe</small>${plata(rtDeuda(t))}`:k==='mal'?`<small>Nunca ganó</small>${esc(rtDebe(t,TT).name)}`:k==='diez'?`<small>Lo jugás sin</small>${esc(rtFigura(t)[0])}`:k==='cla'?`<small>Su clásico</small>${esc(rtRiv(t,l).slice(0,2).map(nombre).join(' y '))}`:un?`<small>${esc(PAISES[l.p]||'')}</small>${esc(l.name)}`:`<small>Su plantel</small>${r===1?'Es el mejor':r===T.length?'Es el peor':`Es el ${r}.º de ${T.length}`}`;};
  return`<div class="mcw"><header class="mc-top">${CASA_BTN('rtAtras','retos','Volver')}<div class="mc-tit"><h1>¿Con qué club?</h1><p>${N.av?esc(N.av):`Reto: ${RETOS[k][0]}`}</p></div><button class="btn prim" data-act="rtYa" ${N.t?'':'disabled'}>${N.t?'Empezar con '+esc(nombre(N.t)):'No hay clubes'}</button></header>
${un?'':`<div class="mc-filtro"><select data-ch="mcPais" aria-label="País">${ps.map(q=>`<option value="${q}"${q===p?' selected':''}>${esc(PAISES[q]||q)}</option>`).join('')}</select><div class="chips linea">${ls.map(x=>chip('mcLiga',x.id,x.name,x===l)).join('')}</div>${nota}</div>`}
<div class="mc-clubes">${V.map(([t,l])=>`<button class="mc-c" data-act="mcClub" data-v="${t}" aria-pressed="${N.t===t}">${dot(t)}<b>${esc(nombre(t))}</b><span><i class="num">${lv(t)}</i> nivel</span>${k==='fun'||k==='ocho'?'':`<span>Fichajes: ${k==='can'?'ninguno':plata(mcCaja(t))}</span>`}<em>${extra(t,l)}</em></button>`).join('')}</div></div>`;
}
// el cartel del final: aparece al volver a La semana o al cierre
const rtCartel=()=>{const r=S&&S.mc&&S.mc.rt;return!!r&&!!r.fin&&!r.visto&&!ui.partidas&&(ui.tab==='mcSem'||ui.tab==='temporada');};
function vRtFin(){
  const M=S.mc,r=M.rt,ok=r.fin==='si',t=S.teams[r.c]?r.c:M.club,[a,b]=colores(S.teams[t]);
  const cinta=ok?`<svg class="rt-ci" viewBox="0 0 200 230" aria-hidden="true"><path d="M34 0h44l38 84-34 18z" fill="${a}"/><path d="M166 0h-44L84 84l34 18z" fill="${b}"/><circle cx="100" cy="150" r="74" fill="#F2C230"/><circle cx="100" cy="150" r="62" fill="#172548"/></svg>`:'';
  return`<div class="mcw rt-fin"><div class="rt-c"><div class="rt-m${ok?' si':''}">${cinta}${dot(t)}</div><div class="rt-t"><h1>${ok?'Ganaste el reto':'Perdiste el reto'}</h1><b>${RETOS[r.k][0]}</b><p>${esc(r.por)}</p><p>${ok?`La medalla queda guardada con el escudo de ${esc(nombre(t))}.`:M.fuera?'Podés buscar otro club o empezar un reto nuevo.':'Podés probar de nuevo o seguir la carrera sin el reto.'}</p><div class="rt-b"><button class="btn" data-act="rtOtro">${ok?'Elegir otro reto':'Volver a intentarlo'}</button><button class="btn prim" data-act="rtSigue">Seguir la carrera</button></div></div></div></div>`;
}
function rtAct(a,v){ // devuelve true si hay que volver a dibujar
  const N=ui.mcn;
  if(a==='rtLista'){N.paso='retos';return true;}
  if(a==='rtVer'){N.rt=v;return true;}
  if(a==='rtElegir'){N.paso='rtclub';N.t=null;return true;}
  if(a==='rtAtras'){if(v)N.paso=v;else if(S.mc){delete S.mcN;ui.mcn=null;ui.tab=S.se.fin?'temporada':'mcSem';}else{N.paso='club';N.t=null;}return true;}
  if(a==='rtYa'){if(ui.rtEsp)return false;ui.rtEsp=true;const b=$('[data-act=rtYa]');if(b)b.textContent=N.rt==='ocho'||S.mc?'Jugando las fechas':'Firmando';setTimeout(()=>{try{rtEmpezar(N.rt,N.t);guardarYa();}finally{ui.rtEsp=false;}scrollTo(0,0);render();},30);return false;}
  S.mc.rt.visto=1;
  if(a==='rtOtro'){const r=S.mc.rt;S.mcN=1;ui.mcn={paso:r.fin==='si'?'retos':'rtclub',rt:r.k,dt:S.mc.dt,p:S.teams[r.t]?S.teams[r.t].p:S.teams[S.mc.club].p,t:r.t};const l=ligas().find(l=>l.teams.includes(r.t));if(l){ui.mcn.l=l.id;if(ui.mcn.paso==='rtclub'&&!rtPueden(r.k).some(x=>x[0]===r.t))ui.mcn.l=null;}ui.tab='inicio';}
  guardar();return true;
}
