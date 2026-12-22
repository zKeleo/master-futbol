/* ---------- Mi club ----------
   Es una partida aparte del mismo mundo, con S.mc: {dt, club, plata, hasta, cl (cláusula), pide:{t,pos}, conf, f (formación), on (los once, por
   clave de jugador), en (energía de 0 a 100), les (hasta qué fecha está lesionado), pg (todos los que jugaron este año, para los goles),
   al (quiénes jugaron cada partido), pj, bal:[pj,g,e,p], his}. La clave de un jugador es su nombre y su año de nacimiento, porque su lugar en
   la lista cambia con los pases. Los partidos del club salen de los once elegidos, no del nivel guardado del club. */
const jk=j=>j[0]+'|'+j[4],mcMio=t=>!!(S&&S.mc&&S.mc.club===t);
const FORMAS={'4-3-3':[4,3,3],'4-4-2':[4,4,2],'4-2-3-1':[4,5,1],'3-5-2':[3,5,2],'5-3-2':[5,3,2]};
const mcSlots=f=>{const[d,m,a]=FORMAS[f]||FORMAS['4-3-3'],o=[['P',9.5,50]],col=(p,n,x)=>{for(let i=0;i<n;i++){const y=n===1?50:14+72*i/(n-1),borde=n>2&&(i===0||i===n-1)?p==='A'?-5:3:0;o.push([p,x+borde,y]);}};
  col('D',d,25);if(f==='4-2-3-1'){o.push(['M',43,34],['M',43,66],['M',63,16],['M',61,50],['M',63,84]);}else col('M',m,51);col('A',a,f==='4-2-3-1'?82:78);return o;};
const mcL=()=>S.jug[S.mc.club],mcJ=k=>mcL().find(j=>jk(j)===k);
const mcEn=k=>S.mc.en[k]==null?100:S.mc.en[k],mcLes=k=>(S.mc.les[k]||0)>S.se.fecha;
function mcRinde(j,p){const k=jk(j),e=mcEn(k),q=j[2]===p?0:(j[2]==='P')!==(p==='P')?34:(p==='D'&&j[2]==='A')||(p==='A'&&j[2]==='D')?14:7;return j[5]-q-Math.max(0,75-e)/6;}
function mcFuerza(){const m=S.mc,sl=mcSlots(m.f);let s=0;sl.forEach(([p],i)=>{const j=m.on[i]&&mcJ(m.on[i]);s+=j&&!mcLes(m.on[i])?mcRinde(j,p):S.teams[m.club].lv-18;});return s/11;}
function mcMejores(solo){ // solo: cambia nada más que los que no pueden jugar
  const m=S.mc,sl=mcSlots(m.f),usa=new Set(),on=sl.map(()=>null);
  if(solo)sl.forEach((_,i)=>{const k=m.on[i];if(k&&mcJ(k)&&!mcLes(k)&&!usa.has(k)){on[i]=k;usa.add(k);}});
  const L=mcL().filter(j=>!mcLes(jk(j)));
  for(const p of['P','D','M','A'])sl.forEach(([q],i)=>{if(q!==p||on[i])return;let b=null,bv=-1e9;for(const j of L){const k=jk(j);if(usa.has(k))continue;const v=mcRinde(j,p);if(v>bv){bv=v;b=k;}}if(b){on[i]=b;usa.add(b);}});
  const cam=on.filter((k,i)=>k!==m.on[i]&&m.on[i]);m.on=on;return cam;
}
const nvP=id=>mcMio(id)?mcFuerza():S.teams[id].lv;
// las ideas de juego: [nombre, frase, qué tiene de bueno y de malo]. mcIdea da cuánto cambia los goles a favor y en contra, y mcPiernas el cansancio
const IDEAS={toque:['Toque y posesión','La pelota es nuestra. Pases cortos y paciencia','Rinde contra equipos iguales o peores. Contra uno mejor, la perdés seguido.'],presion:['Presión alta','Asfixiar arriba y robarla cerca del arco','Más goles tuyos, pero dejás espacio atrás y el equipo se cansa.'],contra:['Contragolpe','Esperar, robar y salir disparados','Ideal contra los grandes. Le cuesta contra los que se encierran.'],directo:['Juego directo','Pelota larga al nueve y ganar la segunda','Empareja: achica la diferencia con los mejores, y también con los peores.'],cerrojo:['Cerrojo','Todos atrás, cerca del área. Que no pasen','Pocos goles en contra y pocos a favor. Sirve para rascar empates.'],parejo:['Equilibrado','El de siempre. Sin puntos flojos ni sorpresas','No gana ni pierde nada contra nadie.']};
const MC_IDEA_VIEJA={ataque:'presion',defensa:'cerrojo'};
const mcEs=()=>IDEAS[S.mc.dt.es]?S.mc.dt.es:MC_IDEA_VIEJA[S.mc.dt.es]||'parejo';
function mcIdea(dif){return{toque:dif>=-2?[1.07,.95]:[.94,1.05],presion:[1.13,1.09],contra:dif<-2?[1.09,.92]:[.94,.95],directo:[1.03,1.03],cerrojo:[.76,.79],parejo:[1,1]}[mcEs()];}
const mcPiernas=()=>({presion:3,toque:-1,cerrojo:-1}[mcEs()]||0);
function mcGoles(h,a,d,k){const loc=S.mc.club===h,e=mcEs(),dif=nvP(S.mc.club)-nvP(loc?a:h),[f,c]=mcIdea(dif),x=e==='directo'?d*.82:d,g=[1.25*Math.exp(k*x),1.25*Math.exp(-k*x)];return loc?[g[0]*f,g[1]*c]:[g[0]*c,g[1]*f];}
const mcClave=(cid,a,b,ga,gb)=>cid+'|'+[a+':'+ga,b+':'+gb].sort().join('|');
// los que hicieron goles: solo pueden ser los que jugaron ese partido
function mcPlantel(){const m=S.mc,ix={};mcL().forEach((j,i)=>ix[jk(j)]=i);return(m.pg||[]).map(([n,ap,k,w])=>({n,ap,w,j:ix[k]==null?-1:ix[k]}));}
function mcPartido(cid,h,a,gh,ga){
  const m=S.mc;if(m.club!==h&&m.club!==a)return;const quien=[];
  m.on.forEach((k,i)=>{const j=k&&mcJ(k);if(!j)return;let x=m.pg.findIndex(q=>q[2]===k);
    if(x<0){const B={P:0,D:1.1,M:3.6,A:10}[j[2]],gol=j[7]>30?Math.min(1.7,.65+1.4*j[8]/j[7]*(j[2]==='A'?1.6:j[2]==='M'?4:12)):1;x=m.pg.push([j[0],apellidoJ(j[0],j[3]),k,+(B*Math.pow(1.09,j[5]-S.teams[m.club].lv)*gol).toFixed(3)])-1;}
    quien.push(x);m.pj[k]=(m.pj[k]||0)+1;const v=edadJ(j);m.en[k]=Math.max(20,Math.round(mcEn(k)-10-mcPiernas()-Math.random()*4-Math.max(0,v-31)*.5));
    if(Math.random()<.011*(mcEn(k)<60?2:1)){const d=1+Math.floor(Math.pow(Math.random(),2)*9);m.les[k]=S.se.fecha+d;m.nov.unshift({k:'les',j:k,d});}});
  m.al[mcClave(cid,h,a,gh,ga)]=quien;const d=m.club===h?gh-ga:ga-gh;m.bal[0]++;m.bal[d>0?1:d?3:2]++;
  m.conf=Math.max(0,Math.min(100,m.conf+(d>0?2.2:d?-2.4:-.2)*(clasicoNombre(h,a)?1.8:1)));
  if(m.club===h)m.plata+=Math.round(valorJug(m.club)*.0016);
}
const valorJug=t=>S.jug[t].reduce((s,j)=>s+valorJ(j,t),0);
function mcAntes(){const m=S.mc;m.nov=[];if(m.on.some((k,i)=>!k||!mcJ(k)||mcLes(k))){const c=mcMejores(true);c.forEach(k=>m.nov.push({k:'sale',j:k}));}
  // el ayudante saca solo al que ya no da más, si hay uno en el banco que rinda mejor
  const sl=mcSlots(m.f);m.on.forEach((k,i)=>{if(!k||mcEn(k)>=52)return;const j=mcJ(k),p=sl[i][0];let b=null,bv=mcRinde(j,p);for(const x of mcL()){const q=jk(x);if(m.on.includes(q)||mcLes(q)||mcEn(q)<60)continue;const v=mcRinde(x,p);if(v>bv){bv=v;b=q;}}if(b){m.on[i]=b;m.nov.push({k:'rota',j:b,s:k});}});}
function mcDespues(){const m=S.mc;canFecha();for(const j of mcL()){const k=jk(j);if(m.en[k]!=null){m.en[k]=Math.min(100,m.en[k]+(edadJ(j)>32?10:11));if(m.en[k]>=100)delete m.en[k];}}}
const mcLiga=()=>ligas().find(l=>l.teams.includes(S.mc.club));
function mcPide(t){const l=ligas().find(l=>l.teams.includes(t));if(!l)return{t:'Hacer una buena temporada',pos:99};
  const n=l.teams.length,r=l.teams.slice().sort((a,b)=>S.teams[b].lv-S.teams[a].lv).indexOf(t)+1,b=l.baja?l.baja.n:0;
  if(l.tier>1)return r<=Math.max(3,n*.3)?{t:'Ascender',pos:l.arribaN||2}:r<=n*.65?{t:`Terminar entre los ${Math.ceil(n/2)} primeros`,pos:Math.ceil(n/2)}:{t:'No quedar último',pos:n-1};
  if(r<=2)return{t:'Salir campeón',pos:1};if(r<=Math.max(4,n*.35)){const k=Math.max(4,Math.round(n*.35));return{t:`Terminar entre los ${k} primeros`,pos:k};}
  if(r<=n*.7){const k=Math.ceil(n*.6);return{t:`Terminar entre los ${k} primeros`,pos:k};}return{t:'No descender',pos:n-Math.max(1,b)};}
const mcCaja=t=>Math.max(1e5,Math.round(valorJug(t)*.12/5e4)*5e4);
function mcFirmar(t){
  const m=S.mc,dt=m?m.dt:ui.mcn.dt,v=S.mc?S.mc.his:[];const T=S.teams[t];
  S.mc={dt,club:t,plata:mcCaja(t),hasta:S.year+1,cl:Math.max(1e5,Math.round(mcCaja(t)*.45/5e4)*5e4),pide:mcPide(t),conf:60,f:'4-3-3',on:[],en:{},les:{},pg:[],al:{},pj:{},bal:[0,0,0,0],nov:[],his:v};
  const N=ui.mcn;if(N&&N.con){const q=N.con;S.mc.hasta=S.year+(m?1:0)+q.an-1;S.mc.cl=q.cl;S.mc.plata=mcPlataCon(t,q);S.mc.conf=[52,60,66][q.an-1];}
  mcMejores();S.miPais=T.p;usarMiPais();const l=mcLiga();if(l){ui.liga=l.id;ui.pais=l.p;}delete S.mcN;ui.mcn=null;ui.mcModo=false;ui.tab='mcSem';ui.eqPais=T.p;
}
// al cerrar la temporada: cómo le fue al técnico
function mcCierre(h){const m=S.mc,l=Object.values(h.ligas).find(x=>x.tabla.some(r=>r[0]===m.club));if(!l)return;const pos=l.tabla.findIndex(r=>r[0]===m.club)+1,camp=campeonesDe(l).includes(m.club),ok=camp||pos<=m.pide.pos,cop=Object.values(h.copas).filter(c=>c.champ===m.club).map(c=>c.name);
  m.conf=Math.max(0,Math.min(100,m.conf+(camp?35:ok?18:-Math.min(40,(pos-m.pide.pos)*5+8))+cop.length*15));
  m.his.push({y:h.year,t:m.club,l:l.name,pos,camp,cop,b:m.bal.slice(),ok,pd:m.pide.t});m.fuera=m.conf<18;m.ofs=m.fuera?[]:mcOfertasDT(ok,camp);}
function mcNueva(){const m=S.mc;m.en={};m.les={};m.pg=[];m.al={};m.pj={};m.bal=[0,0,0,0];m.nov=[];m.pide=mcPide(m.club);m.plata=Math.round((m.plata*.5+mcCaja(m.club))/5e4)*5e4;if(m.hasta<S.year)m.hasta=S.year+1;m.conf=Math.max(40,Math.min(75,m.conf));mcMejores(true);canAnio();const l=mcLiga();if(l){ui.liga=l.id;ui.pais=l.p;}}
/* --- el técnico: un personaje inventado, dibujado acá --- */
const DTS=[['#D9A27C','#C08863','#3A2A22',1,0],['#F0C3A0','#DDA47F','#7A4A28',0,0],['#8A5A3C','#6F452C','#17120F',1,1],['#E8B892','#CF9870','#8D9099',1,0],['#D9A27C','#C08863','#2A1C16',0,2],['#C48A62','#A87049','#241A15',0,1],['#F0C3A0','#DDA47F','#C98B3A',0,2],['#E8B892','#CF9870','#5B4030',1,3]];
let DTF=null;
function dtSvg(i,buzo='#22345F',viv='#A7B2C8',vb='0 0 270 316'){
  const[piel,som,pelo,barba,cor]=DTS[i%DTS.length];
  DTF=DTF||`<rect width="270" height="316" fill="#16244A"/>${Array.from({length:12*21},(_,n)=>{const x=n%21,y=Math.floor(n/21);return`<circle cx="${6+x*13+(y%2)*6}" cy="${16+y*13}" r="4.6" fill="${['#22345F','#2A3F70','#22345F','#304A83','#22345F','#4A5F94'][(x*7+y*5)%6]}"/>`;}).join('')}<rect y="170" width="270" height="20" fill="#0E1A36"/><rect y="190" width="270" height="126" fill="#1F6B45"/><path d="M0 190h270v18H0z M0 236h270v30H0z" fill="#23754C"/><path d="M0 214h270" stroke="#F2F4F8" stroke-opacity=".7" stroke-width="3"/>`;
  const P={0:`<path d="M93 112C88 66 108 44 138 45C170 45 184 70 177 112C172 104 170 92 167 84C150 88 122 84 110 74C103 84 98 98 93 112Z" fill="${pelo}"/>`,1:`<path d="M96 104C92 66 110 50 135 50C160 50 178 66 174 104C171 92 168 82 162 76C146 70 122 70 108 76C102 82 99 92 96 104Z" fill="${pelo}"/>`,
    2:`<path d="M92 128C84 70 104 44 137 45C172 46 186 74 178 128C174 108 171 92 164 82C148 86 130 80 122 72C112 84 98 96 92 128Z" fill="${pelo}"/>`,3:''}[cor];
  const atras=cor===2?`<path d="M88 104C84 150 86 184 100 198H170C184 184 186 150 182 104Z" fill="${pelo}"/>`:'';
  return`<svg viewBox="${vb}" preserveAspectRatio="xMidYMin slice" aria-hidden="true">${DTF}${atras}<path d="M52 316C52 254 58 214 84 200L117 186H153L186 200C212 214 218 254 218 316Z" fill="${buzo}"/><path d="M112 188L135 214L158 188L153 176H117Z" fill="${viv}"/><path d="M119 160h32v26c0 9-9 16-16 16s-16-7-16-16z" fill="${som}"/><path d="M98 108c0-34 16-48 37-48s37 14 37 48c0 36-18 66-37 66s-37-30-37-66z" fill="${piel}"/><ellipse cx="97" cy="119" rx="7" ry="11" fill="${som}"/><ellipse cx="173" cy="119" rx="7" ry="11" fill="${som}"/>${barba?`<path d="M99 122c1 34 18 55 36 55s35-21 36-55c-3 9-7 14-12 16c-7-7-14-8-24-8s-17 1-24 8c-5-2-9-7-12-16z" fill="${pelo}"/><path d="M124 150q11 6 22 0" stroke="${piel}" stroke-width="4" fill="none" stroke-linecap="round"/>`:`<path d="M122 148q13 8 26 0" stroke="${som}" stroke-width="4.500" fill="none" stroke-linecap="round"/>`}${P}<path d="M110 103q9-6 18-1M142 102q9-5 18 1" stroke="${cor===3?som:pelo}" stroke-width="4.500" fill="none" stroke-linecap="round"/><circle cx="120" cy="114" r="3.4" fill="#1B1512"/><circle cx="150" cy="114" r="3.4" fill="#1B1512"/><path d="M135 114l-4 17q4 4 9 1" stroke="${som}" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M135 214V316" stroke="${viv}" stroke-width="3"/><path d="M54 262C70 244 150 246 206 268C214 272 214 286 204 288C150 292 92 298 66 296C52 294 46 274 54 262Z" fill="${buzo}" stroke="#0E1A36" stroke-opacity=".45" stroke-width="3"/><path d="M216 262C200 244 122 248 78 262C66 267 66 280 78 282C130 286 178 290 206 290C220 288 224 272 216 262Z" fill="${buzo}" stroke="#0E1A36" stroke-opacity=".45" stroke-width="3"/><path d="M84 259c-13-3-22 3-23 11s7 14 21 12z" fill="${piel}"/></svg>`;
}
const MCI=d=>ICO(d,22),CASA_BTN=(a='tab',v='inicio',l='Volver al inicio')=>`<button class="casa" data-act="${a}" data-v="${v}" aria-label="${l}">${MCI(a==='mcAtras'||a==='canVer'?'<path d="M15 5l-7 7 7 7"/>':'<path d="M4 11l8-7 8 7"/><path d="M6 10v10h12V10"/><path d="M10 20v-6h4v6"/>')}</button>`;
/* --- empezar: el técnico y después el club --- */
const MC_OR=[['futbolista','Fui futbolista','Te conocen. Ya te puede llamar un club de Primera'],['ayudante','Fui ayudante','Ves mejor hasta dónde puede llegar cada juvenil'],['juveniles','Vengo de las juveniles','Tu cantera saca mejores jugadores'],['cero','Empiezo de cero','Solo clubes de Segunda. Lo que ganes, lo ganaste vos']];
function vMcNuevo(){
  const ps=[...new Set(ligas().map(l=>l.p))].filter(p=>p!=='INT'),N=ui.mcn=ui.mcn||{paso:'dt',dt:{n:'',p:ps.includes('URU')?'URU':ps[0],e:38,o:'futbolista',es:'parejo',c:0}},D=N.dt;
  if(N.paso==='contrato')return vMcContrato();if(N.paso==='fundar1'||N.paso==='fundar2')return vMcFundar();
  if(N.paso==='dt')return`<div class="mcw"><header class="mc-top">${CASA_BTN('mcSalir','','Salir')}<h1>Tu director técnico</h1><button class="btn prim" data-act="mcAClub">Elegir club</button></header>
<div class="mc-dt"><div class="mc-foto">${dtSvg(D.c)}<button style="left:8px" data-act="mcCara" data-v="-1" aria-label="Aspecto anterior">${MCI('<path d="M15 5l-7 7 7 7"/>')}</button><button style="right:8px" data-act="mcCara" data-v="1" aria-label="Otro aspecto">${MCI('<path d="M9 5l7 7-7 7"/>')}</button></div>
<div class="mc-form"><label><span>Nombre</span><input type="text" maxlength="24" value="${esc(D.n)}" placeholder="Escribí tu nombre" data-ch="mcN" autocomplete="off"></label><label><span>De dónde sos</span><select data-ch="mcP">${ps.map(p=>`<option value="${p}"${p===D.p?' selected':''}>${esc(PAISES[p]||p)}</option>`).join('')}</select></label><label><span>Edad</span><select data-ch="mcE">${Array.from({length:36},(_,i)=>30+i).map(e=>`<option value="${e}"${e===D.e?' selected':''}>${e} años</option>`).join('')}</select></label><label><span>Tu idea de juego</span><select data-ch="mcS">${Object.keys(IDEAS).map(k=>`<option value="${k}"${k===D.es?' selected':''}>${IDEAS[k][0]}</option>`).join('')}</select></label></div>
<div class="mc-or" role="group" aria-label="De dónde venís"><span>De dónde venís</span>${MC_OR.map(([k,t,s])=>`<button data-act="mcOr" data-v="${k}" aria-pressed="${D.o===k}"><b>${t}</b><small>${s}</small></button>`).join('')}</div></div></div>`;
  const C=contsCon(ps),p=N.p=N.p&&ps.includes(N.p)?N.p:D.p,ls=ligas().filter(l=>l.p===p),l=ls.find(x=>x.id===N.l)||ls[D.o==='cero'&&ls[1]?1:0];N.l=l.id;
  const T=l.teams.filter(t=>S.teams[t]&&!S.teams[t].filial).sort((a,b)=>S.teams[b].lv-S.teams[a].lv),no=t=>mcNoLlama(t,l,T),V=[...T.filter(t=>!no(t)),...T.filter(t=>no(t))];if(!T.includes(N.t)||no(N.t))N.t=T.find(t=>!no(t))||null;
  return`<div class="mcw"><header class="mc-top">${CASA_BTN('mcAtras',S.mc?'':'dt','Volver')}<h1>¿A quién vas a dirigir?</h1><button class="btn prim" data-act="mcFirma" ${N.t?'':'disabled'}>${N.t?'Firmar con '+esc(nombre(N.t)):'Nadie te llama acá'}</button></header>
<div class="mc-filtro"><select data-ch="mcPais" aria-label="País">${ps.map(q=>`<option value="${q}"${q===p?' selected':''}>${esc(PAISES[q]||q)}</option>`).join('')}</select><div class="chips linea">${ls.map(x=>chip('mcLiga',x.id,x.name,x===l)).join('')}</div>${S.hist.length||S.se.fecha?'':'<button class="btn chico mc-fun" data-act="mcFundar">Fundar un club</button>'}</div>
<div class="mc-clubes">${V.map(t=>{const q=mcPide(t),n=no(t);return`<button class="mc-c" data-act="mcClub" data-v="${t}" aria-pressed="${N.t===t}" ${n?'disabled':''}>${dot(t)}<b>${esc(nombre(t))}</b><span><i class="num">${lv(t)}</i> nivel</span><span>Fichajes: ${plata(mcCaja(t))}</span><em>${n?`<small>Todavía no te llama</small>${n}`:`<small>Te piden</small>${q.t}`}</em></button>`;}).join('')}</div></div>`;
}
// quién llama a un técnico según de dónde viene y lo que ganó
function mcFama(){const m=S.mc,o=m?m.dt.o:ui.mcn.dt.o;let f={futbolista:.7,ayudante:.45,juveniles:.45,cero:.1}[o];if(m)for(const h of m.his)f+=h.camp?.35:h.ok?.12:-.08;return f+(m?m.his.reduce((s,h)=>s+h.cop.length*.2,0):0);}
function mcNoLlama(t,l,T){const r=T.indexOf(t)/Math.max(1,T.length-1),nec=l.tier>1?Math.max(0,.35-r*.5):Math.min(1,.95-r*.75)+Math.max(0,S.teams[t].lv-72)/40;return nec>mcFama()+.001?(l.tier>1?'Quiere a alguien con más camino':'Quiere a alguien que ya haya ganado'):'';}
/* --- jugar --- */
function mcProx(){ // el próximo partido del club: [fecha, rival, soy local, competición, neutral]
  const t=S.mc.club,se=S.se,o=[];
  for(let f=se.fecha+1;f<=se.total&&!o.length;f++){
    for(const id in se.ligas){const r=se.ligas[id].rounds[f-1];if(r)for(const m of r)if(m[0]===t||m[1]===t)o.push({f,r:m[0]===t?m[1]:m[0],loc:m[0]===t,c:id,n:!!m[5]});}
    for(const id in se.copas){const c=se.copas[id],i=c.fechas.indexOf(f);if(i<0)continue;const s=c.plan.slots[i];let ms=[];
      if(c.L)ms=c.L.rounds[i]||[];else if(s&&s.k==='g')ms=(c.groups||[]).flatMap(g=>g.rounds[s.md]||[]);else if(s&&c.ko[s.r])ms=c.ko[s.r].ties.filter(x=>!x.bye).map(x=>s.legs===2&&s.leg===0?[x.b,x.a]:[x.a,x.b]);
      for(const m of ms)if(m[0]===t||m[1]===t)o.push({f,r:m[0]===t?m[1]:m[0],loc:m[0]===t,c:id,n:!!m[5]});}}
  return o;}
function mcForma(t){const L=S.se.ligas[(ligas().find(l=>l.teams.includes(t))||{}).id];if(!L)return'';const o=[];for(const r of L.rounds)for(const m of r)if(m[2]!=null&&(m[0]===t||m[1]===t)){const d=m[0]===t?m[2]-m[3]:m[3]-m[2];o.push(d>0?'G':d?'P':'E');}return o.slice(-5).map(x=>`<i class="${x}">${x}</i>`).join('');}
const mcPos=t=>{const l=ligas().find(l=>l.teams.includes(t)),L=l&&S.se.ligas[l.id];if(!L||!S.se.fecha)return null;const T=posiciones(l.id),i=T.findIndex(r=>r.id===t);return i<0?null:[i+1,T[i].pts,l];};
function vMcTop(){
  const m=S.mc,se=S.se,p=mcPos(m.club),l=mcLiga();
  const b=se.fin?`${ui.tab!=='temporada'?'<button class="btn" data-act="tab" data-v="temporada">Ver el cierre</button>':''}<button class="btn prim" data-act="${m.fuera?'mcBuscar':'mcOtra'}">${m.fuera?'Buscar otro club':ui.tab==='mcOf'&&m.ofs&&m.ofs.length?(q=>q===m.club?'Quedarme':'Irme a '+esc(nombre(q)))(ui.mcOf||m.ofs[0].t):m.ofs&&m.ofs.length?(m.ofs.length>1?`Te buscan ${m.ofs.length} clubes`:'Te busca un club'):m.hasta<=se.year?'Renovar contrato':'Empezar la '+(se.year+1)}</button>`:ui.libro&&S.pases&&ui.tab==='temporada'?`<button class="btn prim" data-act="mcSigue">Empezar la ${se.year}</button>`:`<button class="btn prim" data-act="jugar">Jugar la fecha ${se.fecha+1}</button>`;
  return`${CASA_BTN()}<button class="mc-yo" data-act="equipo" data-id="${m.club}">${dot(m.club)}<span><b>${esc(nombre(m.club))}</b><small>${se.fin?`Terminó la ${se.year}`:p?`${p[0]}.º en ${esc(l.name)}, fecha ${se.fecha} de ${se.total}`:`${esc(l?l.name:'')}, temporada ${se.year}`}</small></span></button><div class="mc-pl"><b class="num">${plata(m.plata)}</b><small>para fichar</small></div><div class="acciones">${b}</div>`;
}
const MC_TABS=[['mcSem','La semana'],['mcEq','Equipo'],['ligas','Tabla'],['copas','Copas'],['mcCan','Cantera'],['mcClub','Mi club']];
function vMcSem(){
  const m=S.mc,o=mcProx(),x=o[0],t=m.club;
  if(S.se.fin||!x)return`<div class="mc-sem"><section class="mc-p"><h2>${S.se.fin?'Terminó la temporada':'No te quedan partidos este año'}</h2><p class="nota">${S.se.fin?'Mirá el cierre y empezá la que viene.':'Seguí jugando las fechas para ver cómo terminan las copas.'}</p></section></div>`;
  const cl=clasicoNombre(t,x.r),A=x.loc?t:x.r,B=x.loc?x.r:t,lado=q=>{const p=mcPos(q);return`<button data-act="equipo" data-id="${q}">${dot(q)}<b>${esc(nombre(q))}</b><small>${p?`${p[0]}.º, ${p[1]} puntos`:'Nivel '+(q===t?Math.round(mcFuerza()):lv(q))}</small><span class="mc-fo">${mcForma(q)}</span></button>`;};
  const f=[],can=m.on.filter(k=>k&&mcJ(k)&&mcEn(k)<68).sort((a,b)=>mcEn(a)-mcEn(b));
  for(const k of can.slice(0,2)){const i=m.on.indexOf(k);f.push(`<div class="mc-f"><span>${esc(k.split('|')[0])} está cansado</span><button class="btn chico" data-act="mcCambiar" data-v="${i}">Cambiarlo</button></div>`);}
  for(const n of m.nov.filter(n=>n.k==='les').slice(0,2))f.push(`<div class="mc-f"><span>${esc(n.j.split('|')[0])} se lesionó. Vuelve en ${n.d} ${n.d===1?'fecha':'fechas'}</span></div>`);
  for(const n of m.nov.filter(n=>n.k==='can').slice(0,1))f.push(`<div class="mc-f"><span>${esc(n.t)}</span></div>`);
  if(o[1])f.push(`<div class="mc-f"><span>También jugás ${o[1].loc?'contra':'en la cancha de'} ${esc(nombre(o[1].r))}, por ${esc(nomComp(o[1].c))}</span></div>`);
  if(x.f>S.se.fecha+1)f.unshift(`<div class="mc-f"><span>En la fecha ${S.se.fecha+1} no jugás. Volvés en la ${x.f}</span></div>`);
  const p=mcPos(t);f.push(`<div class="mc-f"><span><small>La directiva te pidió</small>${m.pide.t}${p?`. Vas ${p[0]}.º`:''}</span></div>`,`<div class="mc-f"><span><small>Confianza</small>${m.conf>=70?'Están contentos con vos':m.conf>=40?'Te bancan':m.conf>=22?'Hay dudas':'Tu puesto está en juego'}</span><i class="mc-bar" role="img" aria-label="${Math.round(m.conf)} de 100"><u style="width:${m.conf}%"></u></i></div>`);
  return`<div class="mc-sem"><section class="mc-p"><h2>${cl?esc(cl):`Fecha ${x.f}`}, ${esc(nomComp(x.c))}</h2><div class="mc-duelo">${lado(A)}<em>vs.</em>${lado(B)}</div></section><section class="mc-p"><h2>Antes del partido</h2>${f.slice(0,5).join('')}</section></div>`;
}
const CANCHA='<svg class="f" viewBox="0 0 520 260" preserveAspectRatio="none" aria-hidden="true">'+[0,2,4,6].map(i=>`<rect x="${i*65}" width="65" height="260" fill="#23754C"/>`).join('')+'<g fill="none" stroke="#F2F4F8" stroke-opacity=".38" stroke-width="1.6"><path d="M8 8H512V252H8z M8 70H76V190H8 M8 102H32V158H8 M260 8V252"/><path d="M512 70H444V190H512 M512 102H488V158H512"/></g></svg><i class="circ"></i>';
function vMcEq(){
  const m=S.mc,sl=mcSlots(m.f),sel=ui.mcSel==null?-1:ui.mcSel,k0=m.on[sel],j0=k0&&mcJ(k0),p0=sel>=0?sl[sel][0]:null;
  const ju=sl.map(([p,x,y],i)=>{const k=m.on[i],j=k&&mcJ(k);return`<button class="ju${i===sel?' sel':''}" style="left:${x}%;top:${y}%" data-act="mcJu" data-v="${i}" aria-pressed="${i===sel}">${j?camiseta(m.club,j[1]||'',j[2]==='P',38)+`<span class="${mcEn(k)<68?'can':''}">${esc(apellidoJ(j[0],j[3]))} <em>${Math.round(mcRinde(j,p))}</em></span>`:'<span>Vacío</span>'}</button>`;}).join('');
  const sup=mcL().filter(j=>!m.on.includes(jk(j))).sort((a,b)=>(p0?mcRinde(b,p0)-mcRinde(a,p0):b[5]-a[5]));
  return`<div class="mc-eq"><div class="cancha">${CANCHA}${ju}</div><section class="mc-sup"><div class="chips linea">${Object.keys(FORMAS).map(f=>chip('mcFor',f,f,f===m.f)).join('')}</div><div class="mc-p"><h2>${j0?`¿Quién entra por ${esc(apellidoJ(j0[0],j0[3]))}?`:'Suplentes'}</h2><div class="mc-lista">${sup.map(j=>{const k=jk(j),l=mcLes(k);return`<button class="jf" data-act="mcSup" data-v="${esc(k)}" ${l||sel<0?'disabled':''}><span class="d">${j[1]||''}</span><span class="no">${esc(j[0])}${l?`<small>Lesionado, ${m.les[k]-S.se.fecha} ${m.les[k]-S.se.fecha===1?'fecha':'fechas'}</small>`:mcEn(k)<68?'<small>Cansado</small>':''}</span><span class="r e">${{P:'ARQ',D:'DEF',M:'VOL',A:'DEL'}[j[2]]}</span><span class="nv">${p0?Math.round(mcRinde(j,p0)):j[5]}</span></button>`;}).join('')}</div></div></section>
<footer class="mc-pie"><span>Equipo de nivel <b class="num">${Math.round(mcFuerza())}</b></span><span class="suave">${sel<0?'Tocá a un titular para cambiarlo':'Elegí quién entra, o tocá a otro titular para cruzarlos'}</span><button class="btn chico" data-act="mcAuto">Poner a los mejores</button></footer></div>`;
}
function vMcClub(){
  const m=S.mc,D=m.dt,H=m.his.slice().reverse(),[a,b]=colores(S.teams[m.club]);
  return`<div class="mc-cl"><section class="mc-p"><div class="mc-dtc"><div class="mc-cara">${dtSvg(D.c,a,b,'74 36 122 150')}</div><div><h2>${esc(D.n)}</h2><p>${D.e+(S.year-(D.y||S.year))} años, ${esc(PAISES[D.p]||'')}</p></div></div><div class="mc-f"><span>Contrato</span><b>hasta fin de ${m.hasta}</b></div><div class="mc-f"><span>Este año</span><b>${m.bal[0]} partidos, ${m.bal[1]} ganados</b></div><div class="mc-f"><span>Te piden</span><b>${m.pide.t}</b></div></section>
<section class="mc-p"><h2>Tu carrera</h2>${H.length?H.map(h=>`<div class="mc-f"><span class="cl">${dot(h.t)}<span>${h.y} ${esc(nombre(h.t))}<small>${esc([h.camp?'Campeón':h.pd+(h.ok?', cumplido':', no se cumplió'),...h.cop].join(', '))}</small></span></span><b class="num">${h.pos}.º</b></div>`).join(''):'<p class="nota">Acá va a quedar cada temporada que dirijas: el club, el puesto y lo que ganaste.</p>'}</section></div><h2 class="mc-h">El plantel</h2>${vPlantel(m.club)}`;
}

/* --- el contrato: años y cláusula --- */
const redPl=v=>{const k=Math.pow(10,Math.max(4,Math.floor(Math.log10(v))-1));return Math.round(v/k)*k;};
const MC_CL=[.4,.6,.8,1,1.4,2,3],mcClBase=t=>Math.max(5e4,mcCaja(t)*.45);
const mcPlataCon=(t,q)=>redPl(mcCaja(t)*(.75+.25*MC_CL[q.k]));
function mcCon(t){return{t,an:2,k:3,cl:redPl(mcClBase(t))};}
function vMcContrato(){
  const N=ui.mcn,q=N.con,t=q.t,T=S.teams[t],l=ligas().find(l=>l.teams.includes(t)),fin=S.year+(S.mc?1:0)+q.an-1,ren=mcMio(t);
  const paso=(a,v,tit,sub,i,j)=>`<div class="mc-paso"><button data-act="${a}" data-v="-1" aria-label="Menos"${i?' disabled':''}>−</button><div><b class="num">${v}</b><small>${tit}</small></div><button data-act="${a}" data-v="1" aria-label="Más"${j?' disabled':''}>+</button></div>`;
  return`<div class="mcw"><header class="mc-top">${CASA_BTN('mcAtras','club','Volver')}<div class="mc-tit"><h1>${ren?'Renovar con':'Tu contrato con'} ${esc(T.n)}</h1><p>Negociá los años y la cláusula antes de firmar</p></div><button class="btn prim" data-act="mcFirma">Firmar</button></header>
<div class="mc-con"><section class="mc-p quien">${dot(t)}<b>${esc(T.n)}</b><span>${esc(l?l.name:'')}, nivel ${lv(t)}</span></section>
<section class="mc-p neg">${paso('mcAnios',`${q.an} ${q.an===1?'año':'años'}`,`hasta fin de ${fin}`,'',q.an===1,q.an===3)}<hr>${paso('mcClau',plata(q.cl),'cláusula de salida','',q.k===0,q.k===MC_CL.length-1)}<div class="mc-bal"><i></i><u style="left:${Math.round(q.k/(MC_CL.length-1)*100)}%"></u><span>Te vas fácil</span><span>Te dan más plata</span></div></section>
<section class="mc-p"><h2>Con este contrato</h2><div class="mc-f"><span>Para fichar</span><b class="num">${plata(mcPlataCon(t,q))}</b></div><div class="mc-f"><span>Te piden</span><b>${mcPide(t).t.replace('Terminar entre','Entre')}</b></div><div class="mc-f"><span>Paciencia</span><b>${['Poca','Normal','Mucha'][q.an-1]}</b></div><p class="nota">Si otro club te quiere antes de que termine, le tiene que pagar la cláusula a ${esc(T.n)}.</p></section></div></div>`;
}
/* --- otros clubes te quieren llevar --- */
function mcOfertasDT(ok,camp){
  const m=S.mc,yo=S.teams[m.club],f=mcFama(),libre=m.hasta<=S.year,n=Math.random()<(camp?.95:ok?.6:.18)?1+(Math.random()<(camp?.6:.3)?1:0):0,C=[];if(!n)return[];
  for(const l of ligas()){if(contClub(l.p)!==contClub(yo.p)&&f<.95)continue;if(l.p!==yo.p&&f<.6)continue;const T=l.teams.filter(t=>S.teams[t]&&!S.teams[t].filial).sort((a,b)=>S.teams[b].lv-S.teams[a].lv);
    for(const t of T){const d=S.teams[t].lv-yo.lv;if(t===m.club||d<1||d>16||clasicoNombre(t,m.club)&&Math.random()<.8||mcNoLlama(t,l,T))continue;C.push([t,(l.p===yo.p?3:1)*Math.random()]);}}
  return C.sort((a,b)=>b[1]-a[1]).slice(0,n).map(([t])=>{const tope=mcCaja(t)*(.35+Math.random()*.4);return libre?{t,v:0}:tope>=m.cl?{t,v:m.cl,p:1}:{t,v:redPl(Math.max(2e4,tope))};});
}
function vMcOfer(){
  const m=S.mc,D=m.dt,O=m.ofs||[],libre=m.hasta<=S.year,u=m.his[m.his.length-1],[a,b]=colores(S.teams[m.club]),sel=ui.mcOf==null?(O[0]||{}).t:ui.mcOf;
  const card=(t,an,sub,cls)=>{const l=ligas().find(l=>l.teams.includes(t));return`<button class="mc-c" data-act="mcOfSel" data-v="${t}" aria-pressed="${sel===t}">${dot(t)}<b>${esc(nombre(t))}</b><span>${l?(l.p===S.teams[m.club].p?esc(l.name.replace(' División','')):esc(PAISES[l.p]||'')):''}, nivel ${lv(t)}</span><em><small>Te piden</small>${mcPide(t).t.replace('Terminar entre','Entre')}</em><span class="an ${cls||''}"><b>${an}</b>${sub}</span></button>`;};
  return`<div class="mc-of"><section class="mc-p"><div class="mc-dtc"><div class="mc-cara">${dtSvg(D.c,a,b,'74 36 122 150')}</div><div><h2>${esc(D.n)}</h2><p>${D.e+(S.year-(D.y||S.year))} años</p></div></div>${u?`<div class="mc-f"><span>${u.y} ${esc(nombre(u.t))}</span><b class="num">${u.pos}.º</b></div><div class="mc-f"><span>Ganados</span><b class="num">${u.b[1]} de ${u.b[0]}</b></div>`:''}<div class="mc-f"><span>${libre?'Contrato':'Tu cláusula'}</span><b class="num">${libre?'Terminado':plata(m.cl)}</b></div></section>
<div class="mc-clubes">${O.map(o=>o.no?card(o.t,'No te dejan ir',`${esc(nombre(m.club))} pide la cláusula entera`,'mal'):libre?card(o.t,'Quedás libre','No hay que pagar nada','bien'):o.p?card(o.t,'Paga tu cláusula',`${plata(o.v)} para ${esc(nombre(m.club))}`,'bien'):card(o.t,`No llega: ${plata(o.v)}`,`${esc(nombre(m.club))} tiene que aceptar`)).join('')}${card(m.club,'Quedarme',libre?'Firmás un contrato nuevo':`Tenés contrato hasta fin de ${m.hasta}`)}</div></div>`;
}
/* --- fundar un club --- */
const FU_COL=['#D8432F','#F4EFE2','#1E5FBF','#F2C200','#1F8A55','#17191F','#7A3FA0','#7FC4EE'],FU_FOR=['M10 8H90V58C90 86 68 102 50 112 32 102 10 86 10 58Z','M50 8a50 50 0 1 1 0 100a50 50 0 1 1 0-100Z','M10 18C24 20 38 14 50 6 62 14 76 20 90 18V62C90 88 68 102 50 112 32 102 10 88 10 62Z'];
let fuN=0;
function fuEscudo(F,pat=F.pat,forma=F.forma,ini=F.ini,suelto){ // el mismo dibujo sirve en pantalla y como escudo guardado (en ese caso, suelto)
  const D=FU_FOR[forma],c=F.c2,k='fu'+(++fuN),p=[``,[20,44,68].map(x=>`<rect x="${x}" width="12" height="120" fill="${c}"/>`).join(''),`<path d="M-6 22L18 0L112 96L88 122Z" fill="${c}"/>`,`<rect x="50" width="60" height="120" fill="${c}"/>`,[22,50,78].map(y=>`<rect y="${y}" width="120" height="14" fill="${c}"/>`).join('')][pat];
  return`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${forma===1?'-4 2 108 112':'4 2 92 114'}"${suelto?' width="92" height="114"':' aria-hidden="true"'}><defs><clipPath id="${k}"><path d="${D}"/></clipPath></defs><path d="${D}" fill="${F.c1}"/><g clip-path="url(#${k})">${p}${ini?`<rect x="-4" y="30" width="108" height="32" fill="#0E1A36"/><text x="50" y="55" text-anchor="middle" font-family="Saira Condensed,Arial Narrow,sans-serif" font-weight="800" font-size="27" fill="#fff">${esc(ini)}</text>`:''}</g><path d="${D}" fill="none" stroke="#F2F4F8" stroke-width="4" stroke-linejoin="round"/></svg>`;
}
const fuSrc=F=>F.img||'data:image/svg+xml,'+encodeURIComponent(fuEscudo(F,F.pat,F.forma,F.ini,1));
const fuIni=n=>{const w=n.trim().split(/\s+/).filter(x=>!/^(de|del|la|los|las|el|y)$/i.test(x));return(w.length>1?w.map(x=>x[0]).join(''):n.trim().slice(0,3)).toUpperCase().slice(0,3);};
function fuCamisa(F){const t={n:'',c1:F.c1,c2:F.c2},D='M17 6 L6 13 L11 25 L16 22.500 V46 H44 V22.500 L49 25 L54 13 L43 6 C40 10.500 35.500 12.500 30 12.500 S20 10.500 17 6Z',p=[`<path d="M5 12L11 26 16 23V6z M55 12L49 26 44 23V6z" fill="${F.c2}"/>`,[8,17.5,27.5,37.5,47].map(x=>`<rect x="${x}" width="5" height="50" fill="${F.c2}"/>`).join(''),`<path d="M8 8L18 4L52 42L44 48Z" fill="${F.c2}"/>`,`<rect x="30" width="30" height="50" fill="${F.c2}"/>`,[14,25,36].map(y=>`<rect y="${y}" width="60" height="6" fill="${F.c2}"/>`).join('')][F.pat],k='fc'+(++fuN);
  return`<svg class="cam" width="84" height="70" viewBox="3 4 54 45" aria-hidden="true"><defs><clipPath id="${k}"><path d="${D}"/></clipPath></defs><path d="${D}" fill="${F.c1}"/><g clip-path="url(#${k})">${p}</g><path d="${D}" fill="none" stroke="#F2F4F8" stroke-width="1.600" stroke-linejoin="round"/><text x="30" y="38" text-anchor="middle" fill="#fff" stroke="#0B1530" stroke-width="5" stroke-linejoin="round" paint-order="stroke">10</text></svg>`;}
const FU_PL=[['Poca',-4,.35,'Plantel corto y mucho juvenil'],['Normal',0,1,'Un plantel como para no pasar apuros'],['Mucha',6,5,'Buen plantel desde el arranque, y te exigen']];
function vMcFundar(){
  const N=ui.mcn,F=N.fu,p1=N.paso==='fundar1',ls=ligas().filter(l=>l.p===N.p),l=ls.find(x=>x.id===F.l)||ls[ls.length-1],T=l.teams.filter(t=>S.teams[t]&&!S.teams[t].filial).sort((a,b)=>S.teams[b].lv-S.teams[a].lv);F.l=l.id;if(!T.includes(F.por))F.por=T[T.length-1];
  const seg=`<div class="seg mc-pasos"><button data-act="fuPaso" data-v="fundar1" aria-pressed="${p1}">El escudo</button><button data-act="fuPaso" data-v="fundar2" aria-pressed="${!p1}">Dónde juega</button></div>`;
  const cab=`<header class="mc-top">${CASA_BTN('mcAtras','club','Volver')}<h1>Fundar un club</h1>${seg}<button class="btn prim" data-act="${p1?'fuPaso':'fuListo'}" data-v="fundar2">${p1?'Seguir':'Fundar el club'}</button></header>`;
  if(p1)return`<div class="mcw">${cab}<div class="fu"><section class="fu-ver" id="fuVer">${fuVer(F,N)}</section>
<div class="mc-form"><label><span>Nombre</span><input type="text" maxlength="26" value="${esc(F.n)}" placeholder="Cómo se llama" data-ch="fuN" autocomplete="off"></label><label><span>Ciudad</span><input type="text" maxlength="24" value="${esc(F.ciu)}" placeholder="De dónde es" data-ch="fuCiu" autocomplete="off"></label><span>Colores</span>${['c1','c2'].map(q=>`<div class="fu-col">${FU_COL.map(c=>`<button data-act="fuC" data-v="${c}" data-id="${q}" aria-pressed="${F[q]===c}" aria-label="Color ${c}" style="background:${c}"></button>`).join('')}</div>`).join('')}</div>
<div class="mc-form"><span>Diseño</span><div class="fu-op">${[0,1,2,3,4].map(k=>`<button data-act="fuPat" data-v="${k}" aria-pressed="${F.pat===k}" aria-label="Diseño ${k+1}">${fuEscudo(F,k,F.forma,'')}</button>`).join('')}</div><span>Forma e iniciales</span><div class="fu-op">${[0,1,2].map(k=>`<button data-act="fuFor" data-v="${k}" aria-pressed="${F.forma===k}" aria-label="Forma ${k+1}">${fuEscudo(F,0,k,'')}</button>`).join('')}<input type="text" maxlength="3" value="${esc(F.ini)}" data-ch="fuIni" aria-label="Iniciales" autocomplete="off"></div><span>¿Ya tenés un escudo?</span>${F.img?'<button class="btn" data-act="fuSin">Sacar la imagen</button>':'<label class="btn fu-img">Poner una imagen<input type="file" accept="image/*" data-ch="fuImg"></label>'}</div></div></div>`;
  const riv=ls.flatMap(x=>x.teams).filter(t=>t!==F.por&&S.teams[t]&&!S.teams[t].filial).sort((a,b)=>nombre(a).localeCompare(nombre(b))),q=FU_PL[F.pl];
  return`<div class="mcw">${cab}<div class="fu2"><section class="mc-p"><div class="fu-cab"><h2>¿En lugar de quién entrás?</h2>${ls.length>1?`<div class="chips linea">${ls.map(x=>chip('fuL',x.id,x.name.replace(' División',''),x===l)).join('')}</div>`:''}</div><div class="fu-cl">${T.map(t=>`<button data-act="fuPor" data-v="${t}" aria-pressed="${F.por===t}">${dot(t)}<span>${esc(nombre(t))}</span></button>`).join('')}</div></section>
<div class="mc-form"><label><span>Tu clásico</span><select data-ch="fuRiv"><option value="">Sin clásico</option>${riv.map(t=>`<option value="${t}"${t===F.riv?' selected':''}>${esc(nombre(t))}</option>`).join('')}</select></label><p class="nota">${F.riv?'Los partidos contra '+esc(nombre(F.riv))+' van a valer el doble para la gente.':'Podés empezar sin rival.'}</p><span>Con cuánta plata</span><div class="seg mc-pasos">${FU_PL.map((x,i)=>`<button data-act="fuPl" data-v="${i}" aria-pressed="${F.pl===i}">${x[0]}</button>`).join('')}</div><p class="nota">${q[3]}</p>${F.err?`<p class="mc-err" role="alert">${F.err}</p>`:''}<div class="fu-q"><img src="${esc(fuSrc(F))}" alt=""><span>${esc(F.n||'Tu club')} juega en ${esc(l.name)} en lugar de <b>${esc(nombre(F.por))}</b></span></div></div></div></div>`;
}
const fuVer=(F,N)=>`<img src="${esc(fuSrc(F))}" alt="">${fuCamisa(F)}<b>${esc(F.n||'Tu club')}</b><span>${esc([F.ciu,PAISES[N.p]].filter(Boolean).join(', '))}</span>`;
function fuListo(){
  const N=ui.mcn,F=N.fu,v=S.teams[F.por],q=FU_PL[F.pl],id='mio'+(Object.keys(S.teams).filter(k=>/^mio\d/.test(k)).length+1),L=Math.max(20,Math.min(80,Math.round(v.lv+q[1])));
  const T=S.teams[id]={id,n:F.n,p:v.p,lv:L,base:L,c1:F.c1,c2:F.c2,escudo:fuSrc(F),info:{ciudad:F.ciu,fundado:S.year}};
  const J=S.jug[id]=plantelInventado(T,S.year);let d=1;for(const p of['P','D','M','A'])for(const j of J)if(j[2]===p)j[1]=d++;T.lv=nivelJ(id);
  for(const c of S.comps)if(Array.isArray(c.teams)&&c.teams.includes(F.por))c.teams=c.teams.map(t=>t===F.por?id:t);
  delete S.jug[F.por];S.clasicos=(S.clasicos||[]).filter(k=>k[0]!==F.por&&k[1]!==F.por);if(F.riv)S.clasicos.push([id,F.riv,'El clásico']);
  delete S.teams[F.por];PLANT.clear();S.jugN=(S.jugN||0)+1;armarTemporada();N.con=mcCon(id);N.con.cl=redPl(mcClBase(id));mcFirmar(id);S.mc.plata=redPl(Math.max(1e5,mcCaja(id)*q[2]));S.mc.duenio=1;
}
// la imagen elegida se achica antes de guardarla
function fuImagen(f){return new Promise((ok,mal)=>{const u=URL.createObjectURL(f),i=new Image();i.onload=()=>{const c=document.createElement('canvas'),k=Math.min(1,112/Math.max(i.width,i.height));c.width=Math.max(1,Math.round(i.width*k));c.height=Math.max(1,Math.round(i.height*k));c.getContext('2d').drawImage(i,0,0,c.width,c.height);URL.revokeObjectURL(u);let d=c.toDataURL('image/webp',.86);if(!/^data:image\/webp/.test(d))d=c.toDataURL('image/png');ok(d);};i.onerror=()=>{URL.revokeObjectURL(u);mal();};i.src=u;});}
