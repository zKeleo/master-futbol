/* ---------- la estrategia ----------
   S.mc.tac = {alt, sal, por, int: ajustes (0, 1 o 2), rol: {puesto en la cancha: rol}, pen, tl, cor, cap: quién le pega y capitán, pg, pp: qué idea usar los últimos
   15 minutos si vas ganando o perdiendo}. La idea de juego está en S.mc.dt.es. */
const PIZ={toque:['alto',null,[[34,38,50,50],[54,50,54,76],[56,76,70,82],[54,24,70,18]]],presion:['alto',[58,98],[[74,18,88,30],[74,50,90,50],[74,82,88,70]]],contra:['medio',[16,46],[[56,18,90,34],[56,82,90,66]]],directo:['medio',null,[[22,50,80,46,1],[40,24,74,40],[40,76,74,58]]],cerrojo:['bajo',[4,34],[[40,50,66,50,1]]],parejo:['medio',null,[[40,50,66,50],[56,18,80,24]]]};
function pizarra(k,w,h){
  const[b,z,F]=PIZ[k],L={bajo:[14,25,36],medio:[20,36,54],alto:[32,52,72]}[b],X=x=>x*w/100,Y=y=>y*h/100,n=v=>v.toFixed(1),p=[...[14,38,62,86].map(y=>[L[0]+(y===14||y===86?3:0),y]),...[24,50,76].map(y=>[L[1],y]),...[18,50,82].map(y=>[L[2],y])];
  return`<svg class="piz" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" aria-hidden="true"><rect width="${w}" height="${h}" rx="8" fill="#1F6B45"/><g fill="none" stroke="#F2F4F8" stroke-opacity=".32" stroke-width="1.200"><path d="M${w/2} 0V${h}M0 ${Y(25)}H${X(13)}V${Y(75)}H0M${w} ${Y(25)}H${X(87)}V${Y(75)}H${w}"/><circle cx="${w/2}" cy="${h/2}" r="${n(h*.16)}"/></g>${z?`<rect x="${X(z[0])}" y="${Y(6)}" width="${X(z[1]-z[0])}" height="${Y(88)}" rx="6" fill="#F2F4F8" fill-opacity=".17"/>`:''}${F.map(([x1,y1,x2,y2,d])=>{const t=Math.atan2(Y(y2)-Y(y1),X(x2)-X(x1)),e=X(x2),f=Y(y2),q=a=>`${n(e-5.5*Math.cos(t+a))} ${n(f-5.5*Math.sin(t+a))}`;return`<path d="M${n(X(x1))} ${n(Y(y1))}L${n(e)} ${n(f)}"${d?' stroke-dasharray="4 4"':''} fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/><path d="M${q(-.6)}L${n(e)} ${n(f)}L${q(.6)}" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>`;}).join('')}${p.map(([x,y])=>`<circle cx="${n(X(x))}" cy="${n(Y(y))}" r="${n(w*.021)}" fill="#F2C200" stroke="#0E1A36" stroke-width="1.200"/>`).join('')}</svg>`;
}
// lo que muestran las barras: goles a favor, goles en contra y cansancio, de 1 a 5
const IDEA_B={toque:[4,3,2],presion:[5,4,5],contra:[3,2,3],directo:[3,3,3],cerrojo:[1,1,2],parejo:[3,3,3]};
const IDEA_PC={toque:['El rival corre atrás de la pelota.','Contra uno mejor, la perdés seguido.'],presion:['Más chances cerca del arco rival.','Dejás espacio atrás y cansa.'],contra:['Ideal contra los grandes.','Le cuesta si el otro se encierra.'],directo:['Achica la diferencia con los mejores.','También con los peores.'],cerrojo:['Te hacen pocos goles.','Vos también hacés pocos.'],parejo:['Sin puntos flojos.','Sin sorpresas para nadie.']};
const vIdeas=(sel,act)=>`<div class="mos">${Object.keys(IDEAS).map(k=>`<button data-act="${act}" data-v="${k}" aria-pressed="${k===sel}">${pizarra(k,98,98)}<b>${IDEAS[k][0]}</b><small>${IDEAS[k][1]}</small></button>`).join('')}</div><p class="mo-ex"><b>${IDEAS[sel][0]}.</b> ${IDEAS[sel][2]}</p>`;
const vMcIdea=()=>{const D=ui.mcn.dt;return`<div class="mcw"><header class="mc-top">${CASA_BTN('mcAtras','dt','Volver')}<div class="mc-tit"><h1>Tu idea de juego</h1><p>Cómo juegan los equipos de ${esc(D.n)}. Después la podés cambiar</p></div><button class="btn prim" data-act="mcVerClubes">Elegir club</button></header>${vIdeas(D.es,'mcIdeaN')}</div>`;};
/* --- roles: [clave, nombre, qué hace, goles que hace ese puesto, goles a favor, goles en contra] --- */
const ROLES={
  arq:['el arquero',[['area','De área','Se queda bajo el arco. Más seguro',1,1,1],['lib','Arquero líbero','Juega lejos del arco. Si te parás arriba, ayuda',1,1,1]]],
  zag:['el zaguero',[['stop','Stopper','Sale a cortar y marca fuerte',1,1,.99],['lib','Líbero','Cubre la espalda de los demás',.8,1,.99],['sale','Sale jugando','Arranca las jugadas desde atrás',1.2,1.01,1.01]]],
  lat:['el lateral',[['queda','Se queda','Primero defiende',.7,.99,.985],['pasa','Pasa al ataque','Más llegada, menos marca',2,1.015,1.015],['carr','Carrilero','Hace toda la banda y se cansa más',1.6,1.02,1]]],
  cin:['el cinco',[['clas','Cinco clásico','Corta y la toca fácil',.8,1,.99],['tapon','Tapón','Solo marca. Te hacen menos goles',.3,.98,.965],['arma','Armador','Maneja los tiempos y los pases',1.2,1.02,1.01]]],
  int:['el volante',[['ida','Ida y vuelta','Ayuda en las dos áreas',1,1,1],['llega','Llega al área','Un volante con gol',2,1.02,1.02],['arma','Armador','Maneja los tiempos y los pases',1.1,1.02,1.01]]],
  eng:['el enganche',[['eng','Enganche','Juega suelto, atrás del nueve',1.6,1.025,1.02],['llega','Llega al área','Pisa el área como un delantero',2.2,1.02,1.02],['tapa','Tapa la salida','Molesta al cinco rival',.8,.99,.98]]],
  pun:['el puntero',[['desb','Desborda','Encara por afuera y tira el centro',.8,1.01,1],['cierra','Cierra al medio','Busca el arco. Hace más goles',1.35,1.01,1.01],['baja','Ayuda a marcar','Te hacen menos goles',.6,.98,.975]]],
  nue:['el nueve',[['area','Nueve de área','Más goles si le llegan centros',1.35,1,1],['falso','Falso nueve','Baja a jugar y abre espacios',.75,1.01,1],['esp','Pica al espacio','Le gana la espalda a la defensa',1.2,1.01,1.005],['piv','Pivotea','La aguanta y descarga de espaldas',.9,1.01,1]]]};
// los que mejor le quedan a cada idea: juntos suman un poco de nivel
const ROL_IDEA={toque:['lib','sale','arma','eng','falso','cierra'],presion:['lib','carr','pasa','llega','tapa','esp'],contra:['stop','queda','tapon','desb','esp','llega'],directo:['stop','clas','llega','desb','area','piv'],cerrojo:['area','stop','queda','tapon','baja','tapa'],parejo:['area','stop','lib','pasa','clas','ida','eng','desb']};
function mcTipo(f,i){const S0=mcSlots(f),[p,x,y]=S0[i],n=S0.filter(s=>s[0]===p).length;if(p==='P')return'arq';if(p==='D')return(n>=4)&&(y<20||y>80)?'lat':'zag';
  if(p==='A')return n>=3&&(y<20||y>80)?'pun':'nue';if(f==='4-2-3-1')return x>55?(y<20||y>80?'pun':'eng'):'cin';if(n===5&&(y<20||y>80))return'lat';if(n===4)return y<20||y>80?'int':'cin';return y===50?'cin':'int';}
const mcTac=()=>S.mc.tac=S.mc.tac||{alt:1,sal:1,por:1,int:1,rol:{},pg:'',pp:''};
function mcRol(i){const t=mcTipo(S.mc.f,i),L=ROLES[t][1],r=mcTac().rol[S.mc.f+i],b=ROL_IDEA[mcEs()];return L.find(x=>x[0]===r)||L.find(x=>b.includes(x[0]))||L[0];}
const mcQuimica=()=>{const b=ROL_IDEA[mcEs()];let n=0;for(let i=0;i<11;i++)if(b.includes(mcRol(i)[0]))n++;return n;};
function mcAjustes(dif){ // cuánto cambian los goles a favor y en contra por los ajustes y los roles
  const T=mcTac();let f=[.95,1,1.05][T.alt]*[1,1,1][T.sal],c=[.95,1,1.05][T.alt];
  if(T.sal===0){f*=1.02;c*=dif>=-1?1:1.05;}else if(T.sal===2){f*=.985;c*=.975;}
  const R=Array.from({length:11},(_,i)=>mcRol(i));for(const r of R){f*=r[4];c*=r[5];}
  if(R[0][0]==='lib')c*=T.alt===2?.97:1.03;const cen=R.filter(r=>r[0]==='desb'||r[0]==='pasa'||r[0]==='carr').length,area=R.some(r=>r[0]==='area'&&r[1]==='Nueve de área');if(T.por===2)f*=cen>=2&&area?1.04:.99;if(T.por===0)f*=R.some(r=>r[0]==='eng'||r[0]==='falso')?1.035:.99;
  f*=[.96,1,1.05][T.int];c*=[1.02,1,.98][T.int];return[f,c];
}
// un partido del club: 75 minutos con la idea de siempre y 15 con el plan que corresponda
function mcJugar(h,a,d,k){
  const loc=S.mc.club===h,T=mcTac(),es=S.mc.dt.es,dif=nvP(S.mc.club)-nvP(loc?a:h),[f,c]=mcAjustes(dif),tr=(p)=>{const g=mcGoles(h,a,d,k);return loc?[poisson(g[0]*f*p),poisson(g[1]*c*p)]:[poisson(g[0]*c*p),poisson(g[1]*f*p)];};
  const r=tr(.83),x=loc?r[0]-r[1]:r[1]-r[0],pl=x>0?T.pg:x<0?T.pp:'';if(pl)S.mc.dt.es=pl;const q=tr(.17);S.mc.dt.es=es;return[Math.min(9,r[0]+q[0]),Math.min(9,r[1]+q[1])];
}
const mcPeso=(k,i)=>{const T=mcTac();return mcRol(i)[3]*(T.pen===k?1.18:1)*(T.tl===k?1.1:1);};
const mcPiernasT=()=>[-3,0,4][mcTac().int]+(typeof mcPiernas==='function'?0:0);
/* --- lo que se ve --- */
const MCE_T=[['once','Los once'],['como','Cómo jugamos'],['rol','Roles'],['quieta','Pelota quieta']];
const vEstTabs=(t,d='')=>`<div class="mc-sub"><div class="seg mc-pasos">${MCE_T.map(([k,n])=>`<button data-act="estT" data-v="${k}" aria-pressed="${t===k}">${n}</button>`).join('')}</div><span>${d}</span></div>`;
function vMcEst(){
  const t=ui.estT||'once',m=S.mc,T=mcTac(),es=mcEs();
  if(t==='once')return vEstTabs(t,`Equipo de nivel <b class="num">${Math.round(mcFuerza())}</b><button class="btn chico" data-act="mcAuto">Poner a los mejores</button>`)+vMcEq();
  if(t==='como'){
    if(ui.estI)return`<div class="mc-sub"><button class="btn chico" data-act="estI">Volver</button><span>Tocá una para elegirla</span></div>`+vIdeas(es,'estIdea');
    const q=mcQuimica(),B=IDEA_B[es],bar=(n,v)=>`<div class="est-b"><span>${n}</span><i role="img" aria-label="${v} de 5">${[1,2,3,4,5].map(i=>`<u class="${i<=v?'si':''}"></u>`).join('')}</i></div>`,aj=(k,n,o,e)=>`<div class="est-a"><div><b>${n}</b><small>${e[T[k]]}</small></div><div class="seg mc-pasos lleno">${o.map((x,i)=>`<button data-act="estAj" data-id="${k}" data-v="${i}" aria-pressed="${T[k]===i}">${x}</button>`).join('')}</div></div>`;
    return vEstTabs(t,q>=8?'Tus roles van perfecto con la idea':q>=5?'Tus roles acompañan bien':'Hay roles que no van con la idea')+`<div class="est"><section class="mc-p"><button class="est-i" data-act="estI" data-v="1"><span><small>Idea de juego</small><b>${IDEAS[es][0]}</b></span>${MCI('<path d="M6 9l6 6 6-6"/>')}</button><div class="est-m">${pizarra(es,136,84)}<div>${bar('Goles a favor',B[0])}${bar('Goles en contra',B[1])}${bar('Cansancio',Math.max(1,Math.min(5,B[2]+T.int-1)))}</div></div><p><b class="sb">A favor</b> ${IDEA_PC[es][0]}</p><p><b class="bj">En contra</b> ${IDEA_PC[es][1]}</p></section>
<section class="mc-p">${aj('alt','Dónde te parás',['Atrás','Medio','Arriba'],['Cerca de tu área','En la mitad de la cancha','Dejás la espalda libre'])}${aj('sal','La salida',['Jugando','Mixta','Larga'],['Limpia, pero con riesgo','Según cómo venga','Sin riesgo, pero la dividís'])}${aj('por','Por dónde',['Medio','Parejo','Bandas'],['Mejor con un enganche','Atacás por todos lados','Mejor con centros y un nueve'])}${aj('int','Intensidad',['Cuidar','Normal','A morir'],['Llegan más enteros','Nadie termina fundido','Más empuje, más cansancio'])}</section></div>`;
  }
  if(t==='rol'){
    const s=ui.estR==null?10:ui.estR,ty=mcTipo(m.f,s),j=m.on[s]&&mcJ(m.on[s]),r=mcRol(s),b=ROL_IDEA[es];
    return vEstTabs(t,j?`${esc(j[0])}, ${ROLES[ty][0]}`:'')+`<div class="est rol"><div class="cancha">${CANCHA}${mcSlots(m.f).map(([p,x,y],i)=>{const k=m.on[i],q=k&&mcJ(k);return`<button class="ju${i===s?' sel':''}" style="left:${x}%;top:${y}%" data-act="estR" data-v="${i}" aria-pressed="${i===s}">${q?camiseta(m.club,q[1]||'',q[2]==='P',27)+`<span>${esc(apellidoJ(q[0],q[3]))}</span><em class="ro">${mcRol(i)[1]}</em>`:'<span>Vacío</span>'}</button>`;}).join('')}</div><section class="mc-p">${ROLES[ty][1].map(x=>`<button data-act="estRol" data-v="${x[0]}" aria-pressed="${x===r}"><b>${x[1]}</b><small>${x[2]}${b.includes(x[0])?'. Va con tu idea':''}</small></button>`).join('')}</section></div>`;
  }
  const L=m.on.map(k=>k&&mcJ(k)).filter(Boolean),mejor=(k)=>L.filter(j=>j[2]!=='P').sort((a,b)=>(k==='cap'?edadJ(b)*2+b[5]-edadJ(a)*2-a[5]:({A:3,M:k==='pen'?1:4,D:0}[b[2]]+b[5]-({A:3,M:k==='pen'?1:4,D:0}[a[2]])-a[5])))[0];
  const fila=(k,n)=>{const j=T[k]&&L.find(j=>jk(j)===T[k])||mejor(k);return`<div class="est-q"><span>${n}</span>${j?camiseta(m.club,j[1]||'',j[2]==='P',34):''}<select data-ch="estQ" data-id="${k}" aria-label="${n}">${L.map(x=>`<option value="${esc(jk(x))}"${x===j?' selected':''}>${esc(x[0])}</option>`).join('')}</select></div>`;};
  const plan=(k,n)=>`<div class="est-p"><span>${n}</span><select data-ch="estQ" data-id="${k}" aria-label="${n}"><option value="">Seguir igual</option>${Object.keys(IDEAS).filter(q=>q!==es).map(q=>`<option value="${q}"${T[k]===q?' selected':''}>${IDEAS[q][0]}</option>`).join('')}</select></div>`;
  return vEstTabs(t)+`<div class="est dos"><section class="mc-p"><h2>Quién le pega</h2>${fila('pen','Penales')}${fila('tl','Tiros libres')}${fila('cor','Córners')}${fila('cap','Capitán')}</section><section class="mc-p"><h2>Los últimos 15 minutos</h2>${plan('pg','Si vamos ganando')}${plan('pp','Si vamos perdiendo')}<p class="nota">El equipo cambia solo durante el partido.</p></section></div>`;
}
