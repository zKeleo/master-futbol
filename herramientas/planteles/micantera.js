/* ---------- la cantera de Mi club ----------
   S.mc.can = juveniles que todavía no están en el plantel: {j: jugador (igual que en S.jug), h: niveles anteriores, plan, de, pj, g, fir (firmó), pr (club al que
   está prestado), x: lo que lleva crecido, m: a quién sigue}. S.mc.oj = {z: dónde buscan, p: qué puesto}. S.mc.sal = los que salieron de acá: {k, n, p, y, v}. */
const CAN_Z={barrio:['En el barrio','2 o 3 por año',0,[2,3],0],interior:['En todo el país','Más para elegir',.06,[3,5],1.5],continente:['En todo el continente','Pocos y muy buenos',.25,[2,3],5]};
const CAN_L={URU:['Las Piedras','Rivera','Salto','Paysandú','Melo','Maldonado','Tacuarembó','La Teja','Cerro','Pando'],ARG:['Rosario','Lanús','Córdoba','Quilmes','Tucumán','Mendoza','Bahía Blanca','Santa Fe'],BRA:['Santos','Recife','Campinas','Salvador','Belém','Curitiba']};
const canNiv=()=>typeof ec==='function'?ec().ins.can:3;
const canRango=c=>{const f=Math.max(1,Math.round((c.nu?12:8)-c.pj*.12-(S.mc.dt.o==='ayudante'?2:0))),r=hash(jk(c.j))%100/100,a=Math.round(c.j[6]-f*(1-r)*1.1),b=Math.round(c.j[6]+f*r*1.1);return[Math.max(c.j[5]+1,Math.min(a,b-1)),Math.min(97,Math.max(b,c.j[5]+2))];};
function canNace(q=0){ // q: cuánto se corre el techo (en la prueba elegís vos, así que vienen de todo)
  const m=S.mc,T=S.teams[m.club],z=CAN_Z[(m.oj||{}).z]||CAN_Z.barrio,p=(m.oj||{}).p,L=[...S.jug[m.club]],base=fuerzaJ(S.jug[m.club]);const e=15+Math.floor(Math.random()*3);
  let pa=T.p;if(z===CAN_Z.continente&&Math.random()<.75){const o=Object.keys(TALENTO).filter(q=>contClub(q)===contClub(T.p)&&q!==T.p&&PAISES[q]);if(o.length)pa=o[Math.floor(Math.random()*o.length)];}
  const pu=p&&p!=='T'&&Math.random()<.65?p:'PDDMMMAA'[Math.floor(Math.random()*8)],bonus=z[4]+(canNiv()-3)*1.6+(m.dt.o==='juveniles'?2:0);
  const lv=Math.max(18,Math.round(Math.min(70,base)-15+(e-15)*2.5+Math.random()*6+bonus*.4)),joya=Math.random()<(q?.019:.035)*(TALENTO[pa]||.6)*(1+bonus*.18);
  // la mayoría se queda cerca del nivel del club o abajo; los que lo pasan son pocos
  let te=Math.max(lv+3+Math.random()*3,base-8+Math.pow(Math.random(),1.5)*19+bonus*.6+q);if(joya)te=Math.max(te+4,82+Math.random()*12);if(te>90)te=90+(te-90)*.75;
  const j=[nombreNuevo(pa),numLibre([...L,...(m.can||[]).map(c=>c.j)],40+Math.floor(Math.random()*20)),pu,pa,S.year-e,lv,Math.min(97,Math.round(te)),0,0,null],de=pa===T.p&&CAN_L[pa]?CAN_L[pa][Math.floor(Math.random()*CAN_L[pa].length)]:PAISES[pa]||'';
  return{j,h:[lv-2,lv-1,lv],plan:'reserva',de,pj:0,g:0,fir:false,x:0,y:S.year};
}
function canIni(){const m=S.mc;if(m.can)return;m.oj=m.oj||{z:'barrio',p:'T'};m.sal=m.sal||[];m.can=[];canPrueba();for(let i=0;i<3;i++){const c=canNace();c.pj=Math.floor(Math.random()*14);m.can.push(c);}}
const canEdad=c=>edadJ(c.j);
// cuando está cerca del nivel del club, la reserva ya le queda chica: para seguir creciendo tiene que jugar en Primera (o irse a préstamo)
const canChica=c=>c.j[5]>=S.teams[S.mc.club].lv-5;
/* Los pibes del plantel (hasta 23 años) crecen durante el año según los minutos que les das, no todo junto al final. Un rato por partido ya sirve.
   m.cx = lo que lleva crecido cada uno. Los de la casa crecen un poco más. */
// en Mi club, hasta dónde puede llegar un pibe de otro club también es una estimación, como con los tuyos
const teRango=(j,t)=>{if(!S.mc||S.mj||edadJ(j)>22||mcMio(t)||j[6]-j[5]<3)return null;const h=hash(jk(j)+'t')%100/100,a=Math.max(j[5]+1,Math.round(j[6]-7*(1-h))),b=Math.min(97,Math.round(j[6]+7*h));return b>a?[a,b]:null;};
const teTx=(j,t,p='')=>{const r=teRango(j,t);return r?`${r[0]} a ${r[1]}`:p+j[6];};
const canPibe=j=>edadJ(j)<=23&&j[5]<j[6],canDeAca=k=>(S.mc.sal||[]).some(x=>x.k===k&&x.v==null);
function canSuma(j,anual){
  const m=S.mc,k=jk(j),ta=j[6]-j[5],o=m.cx=m.cx||{};o[k]=(o[k]||0)+anual/Math.max(20,S.se.total)*(.6+Math.random()*.8)*(ta>14?1.35:ta<4?.6:1)*(j[5]>=88?.7:1)*(1+(canNiv()-3)*.05)*(canDeAca(k)?1.15:1)*pibAnimo(k);
  if(o[k]>=1){o[k]-=1;j[5]++;PLANT.clear();S.jugN=(S.jugN||0)+1;}
}
const canJugo=(j,mi,no)=>{pibJugo(j);if(!S.mj&&canPibe(j))canSuma(j,(edadJ(j)<=20?4.6:2.6)*Math.pow(Math.min(1,mi/90),.7)*Math.max(.7,Math.min(1.35,1+((no||6.2)-6.2)*.15)));};
function canPlantel(){for(const j of mcL())if(canPibe(j))canSuma(j,edadJ(j)<=20?1.4:.8);}
// una vez por año, alguno pega el estirón y a otro se le corta. Jugar ayuda
function canSorpresa(j,pj){
  const q=Math.min(1,pj/20),x=Math.random(),su=.08+.09*q,ba=.13-.08*q,t0=j[6];if(edadJ(j)>21||j[6]>=95&&x<su)return 0;
  if(x<su)j[6]=Math.min(96,j[6]+3+Math.floor(Math.random()*7));else if(x>1-ba)j[6]=Math.max(j[5]+1,j[6]-3-Math.floor(Math.random()*6));return j[6]-t0;
}
// el ayudante, cuando no mirás el partido: refresca a los cansados y, si el partido lo permite, le da un rato a un pibe
function canAyuda(p){
  const m=S.mc,sl=mcSlots(p.fo),B=pvBanco(p),d=p.gm-p.gr,lv=S.teams[m.club].lv,va=(i)=>p.r0[i]-pvDes(p.km[p.on[i]]);let b=null;
  const L=p.on.map((k,i)=>[k,i]).filter(([k,i])=>k&&sl[i][0]!=='P'&&!p.les.includes(k)&&p.ini.includes(k));
  const c=B.filter(j=>j[2]!=='P'&&edadJ(j)<=20&&j[6]-j[5]>=3&&mcEn(jk(j))>=60&&j[5]>=lv-11).sort((a,b)=>b[6]-a[6])[0];
  if(c&&!p.on.includes(jk(c))&&(d>=2||d===1&&p.min>=79&&c[5]>=lv-7&&Math.random()<.5)){const s=L.filter(([k,i])=>sl[i][0]===c[2]&&edadJ(mcJ(k))>20).sort((a,b)=>va(a[1])-va(b[1]))[0];if(s)return pvCambia(p,s[1],jk(c));}
  for(const[k,i]of L)for(const j of B.slice(0,14)){if(j[2]!==sl[i][0]||mcEn(jk(j))<60)continue;const g=mcRinde(j,sl[i][0])-va(i);if(g>1.5&&(!b||g>b[0]))b=[g,i,jk(j)];}
  if(b)pvCambia(p,b[1],b[2]);
}
// lo que crecen fecha a fecha, según el plan
/* La reserva juega sola, un partido por fecha. S.mc.rsv = {n: partidos del año, u: el último {t: rival, a, b, g: [[apellido, goles]]}, r: últimos resultados}.
   c.nt = sus últimas notas. No toca la simulación de los campeonatos. */
const canRival=n=>{const T=mcLiga().teams.filter(t=>t!==S.mc.club&&!(S.teams[t]||{}).filial);return T.length?T[(n*7+hash(S.mc.club+S.year)%T.length+(T.length%7?0:Math.floor(n/T.length)))%T.length]:null;};
const canNota=c=>c.nt&&c.nt.length?c.nt[c.nt.length-1]:null;
const canFlecha=c=>{const L=c.nt||[];if(L.length<3)return 0;const p=L.slice(0,-1).reduce((a,b)=>a+b,0)/(L.length-1),d=L[L.length-1]-p;return d>=.5?1:d<=-.5?-1:0;};
const canLista=c=>!c.pr&&c.j[5]>=S.teams[S.mc.club].lv-7;
function canReserva(){
  const m=S.mc,R=m.rsv=m.rsv||{n:0,u:null,r:[]},t=canRival(R.n);if(!t)return new Set();R.n++;
  const J=m.can.filter(c=>!c.pr&&Math.random()<.85),b0=S.teams[m.club].lv-13,L=J.map(c=>c.j[5]),f=(L.reduce((a,b)=>a+b,0)+b0*Math.max(0,11-L.length))/Math.max(11,L.length),d=f-(S.teams[t].lv-13),po=l=>{let k=0,p=Math.exp(-l),q=p,u=Math.random();while(u>q&&k<8){k++;p*=l/k;q+=p;}return k;};
  const a=po(Math.max(.4,Math.min(3.6,1.45+d*.06))),b=po(Math.max(.4,Math.min(3.6,1.35-d*.06))),G={};
  const W=J.map(c=>({A:5,M:2.2,D:.7,P:0}[c.j[2]]*Math.pow(1.05,c.j[5]-f))),tot=W.reduce((x,y)=>x+y,0)+Math.max(0,11-J.length)*1.1;
  for(let i=0;i<a;i++){let x=Math.random()*tot;for(let q=0;q<J.length;q++){x-=W[q];if(x<0){const k=jk(J[q].j);G[k]=(G[k]||0)+1;break;}}}
  for(const c of J){const g=G[jk(c.j)]||0,z=Math.random()+Math.random()+Math.random()-1.5;c.pj++;c.g+=g;c.nt=[...(c.nt||[]),Math.round(Math.max(4,Math.min(10,6.15+(c.j[5]-f)*.05+(a-b)*.12+g*.75+(c.j[2]==='P'||c.j[2]==='D'?(b?-.1*b:.4):0)+z*.75))*10)/10].slice(-5);}
  R.u={t,a,b,g:J.map(c=>[apellidoJ(c.j[0],c.j[3]),G[jk(c.j)]||0]).filter(x=>x[1]).sort((x,y)=>y[1]-x[1])};R.r=[...R.r,a>b?'G':a<b?'P':'E'].slice(-5);
  const h=J.find(c=>(G[jk(c.j)]||0)>=3);if(h)m.nov.push({k:'can',t:`${h.j[0]} metió ${G[jk(h.j)]} en la reserva`});
  const l=J.find(c=>!c.av&&canChica(c));if(l){l.av=1;m.nov.push({k:'can',t:`${l.j[0]} está para Primera: la reserva le quedó chica`});}
  return new Set(J);
}
function canFecha(){
  const m=S.mc;canIni();canPlantel();const n=Math.max(20,S.se.total),JG=canReserva();pibFecha();
  for(const c of m.can){const R={reserva:3.4,mentor:5.2,prestado:4.6}[c.plan]||3.4,ta=c.j[6]-c.j[5];const ju=JG.has(c);if(c.pr&&Math.random()<.8){c.pj++;if(Math.random()<({A:.4,M:.14,D:.04,P:0}[c.j[2]]))c.g++;}
    if(ta<=0)continue;c.x+=R*(c.pr?1:ju?1.12*Math.max(.8,Math.min(1.3,1+(canNota(c)-6.2)*.12)):.4)*(c.plan!=='prestado'&&canChica(c)?.4:1)/n*(.5+Math.random())*(ta>14?1.35:ta<4?.6:1)*(1+(canNiv()-3)*.09);if(c.x>=1){c.x-=1;c.j[5]++;}
    if(c.plan==='mentor'){const q=c.m&&mcJ(c.m);if(!q){c.plan='reserva';c.m=null;}else m.en[c.m]=Math.max(20,mcEn(c.m)-1.5);}
    if(!c.fir&&canEdad(c)>=18&&!c.mira&&c.j[6]>=S.teams[m.club].lv&&Math.random()<.05)c.mira=canInteresado(c);}
}
function canInteresado(c){const yo=S.teams[S.mc.club],C=ligas().filter(l=>l.tier===1&&contClub(l.p)===contClub(yo.p)).flatMap(l=>l.teams).filter(t=>t!==S.mc.club&&S.teams[t]&&S.teams[t].lv>yo.lv+1);return C.length?C[Math.floor(Math.random()*C.length)]:null;}
const canValor=c=>redPl(Math.max(1e4,valorDe(c.j[5]+(c.j[6]-c.j[5])*.35,c.j[6],Math.max(17,canEdad(c)),S.teams[S.mc.club])*.8));
// al empezar otro año: se van los que nadie firmó, llega la camada nueva
function canAnio(){
  const m=S.mc;canIni();const se=[],SO=[];m.cx={};m.rsv=null;pibAnio();
  for(const j of mcL()){const u=(j[10]||[])[(j[10]||[]).length-1],d=canSorpresa(j,u&&u[0]===S.year-1?u[2]:0);if(d)SO.push([j,d]);}for(const c of m.can){const d=canSorpresa(c.j,12);if(d)SO.push([c.j,d]);}
  m.can=m.can.filter(c=>{c.h.push(c.j[5]);c.nt=[];c.av=0;if(c.h.length>6)c.h.shift();if(c.pr){c.pr=null;c.plan='reserva';}
    if(!c.fir&&canEdad(c)>=19){const t=c.mira||canInteresado(c);if(t&&S.jug[t]){c.j[11]=S.year;c.j[1]=numLibre(S.jug[t],c.j[1]);S.jug[t].push(c.j);}se.push(c.j[0]);return false;}
    if(canEdad(c)>=22){se.push(c.j[0]);return false;}return true;});
  const z=CAN_Z[m.oj.z]||CAN_Z.barrio,costo=canCosto(m.oj.z);if(costo&&m.plata<costo)m.oj.z='barrio';else if(costo)canPlata('cantera',-costo,'Ojeadores');
  canPrueba();
  const so=SO.sort((a,b)=>Math.abs(b[1])-Math.abs(a[1]))[0];if(so&&Math.abs(so[1])>=4)m.nov.push({k:'can',t:so[1]>0?`${so[0][0]} pegó el estirón: puede llegar más alto de lo que se pensaba`:`${so[0][0]} se estancó: ya no promete tanto`});
  if(se.length)m.nov.push({k:'can',t:se.length===1?`${se[0]} se fue libre: no tenía contrato`:`${se.length} juveniles se fueron libres: no tenían contrato`});
}
const canCosto=z=>CAN_Z[z][2]?redPl(Math.max(2e4,mcCaja(S.mc.club)*CAN_Z[z][2])):0;
function canPlata(rubro,v,t){if(typeof mcMover==='function')mcMover(rubro,v,t);else S.mc.plata=Math.max(0,S.mc.plata+v);}
function canSubir(c){const m=S.mc,L=S.jug[m.club];m.can=m.can.filter(x=>x!==c);const j=c.j;j[1]=numLibre(L,j[1]);j[7]=0;j[8]=0;L.push(j);m.sal.unshift({k:jk(j),n:j[0],p:j[2],y:S.year,v:null,f:S.se.fecha,de:c.de,ll:c.y});PLANT.clear();S.jugN=(S.jugN||0)+1;S.teams[m.club].lv=nivelJ(m.club);}
function canVender(c){const m=S.mc,t=c.mira,v=canValor(c);if(!t)return;m.can=m.can.filter(x=>x!==c);c.j[1]=numLibre(S.jug[t],c.j[1]);c.j[11]=S.year;S.jug[t].push(c.j);canPlata('ventas',v,'Venta de '+c.j[0]);m.sal.unshift({k:jk(c.j),n:c.j[0],p:c.j[2],y:S.year,v});PLANT.clear();S.jugN=(S.jugN||0)+1;}
/* --- lo que se ve --- */
function canCurva(c,w,h){ // cómo creció y hasta dónde puede llegar
  const p=[...c.h,c.j[5]].slice(-5),[a,b]=canRango(c),mn=Math.min(...p)-4,mx=b+3,y=v=>h-4-(v-mn)/(mx-mn)*(h-8),x=i=>4+i*(w*.52)/(p.length-1),e=x(p.length-1),q=y(p[p.length-1]);
  return`<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" role="img" aria-label="Cómo creció y hasta dónde puede llegar"><path d="M${e} ${q}L${w-4} ${y(b)}V${y(a)}Z" fill="#8FA3CF" fill-opacity=".45"/><path d="M${p.map((v,i)=>x(i).toFixed(1)+' '+y(v).toFixed(1)).join('L')}" fill="none" stroke="#F2F4F8" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${e}" cy="${q}" r="4" fill="#F2F4F8"/></svg>`;}
const canTxt=c=>c.pr?`Prestado a ${esc(nombre(c.pr))}`:c.plan==='mentor'&&c.m?`Entrena con ${esc(apellidoJ(...(q=>[q[0],q[3]])(mcJ(c.m)||c.j)))}`:c.mira?`${esc(nombre(c.mira))} lo mira`:c.j[5]>=S.teams[S.mc.club].lv-7?'Listo para debutar':c.y===S.year&&c.pj<4?'Recién llegado':!c.fir&&canEdad(c)>=17?'Sin contrato':'En la reserva';
function vMcCan(){
  const m=S.mc;canIni();const t=ui.canT||'juv',seg=`<div class="mc-sub"><div class="seg mc-pasos">${[['juv','La reserva'],['oj','Ojeadores'],['sal','Salieron de acá']].map(([k,n])=>`<button data-act="canT" data-v="${k}" aria-pressed="${t===k}">${n}</button>`).join('')}</div>${t==='juv'&&m.prb?'<button class="btn chico lleno" data-act="tab" data-v="mcPrb">Ver la prueba</button>':''}<span>${t==='juv'?(m.can.length?`${m.can.length} juveniles`:''):t==='oj'?'Los que encuentren llegan al empezar el año':''}</span></div>`;
  if(t==='oj'){const o=m.oj;return seg+`<div class="can dos"><section class="mc-p"><h2>Dónde buscan</h2><div class="zos">${Object.entries(CAN_Z).map(([k,z])=>{const c=canCosto(k);return`<button data-act="canZ" data-v="${k}" aria-pressed="${o.z===k}"><span><b>${z[0]}</b><small>${z[1]}</small></span><em class="num">${c?plata(c):'Gratis'}</em></button>`;}).join('')}</div></section><section class="mc-p"><h2>Qué puesto te hace falta</h2><div class="seg mc-pasos lleno">${[['T','Todos'],['P','Arco'],['D','Defensa'],['M','Medio'],['A','Ataque']].map(([k,n])=>`<button data-act="canP" data-v="${k}" aria-pressed="${o.p===k}">${n}</button>`).join('')}</div><h2 style="margin-top:14px">La cantera, nivel ${canNiv()} de 5</h2><div class="niv5">${[1,2,3,4,5].map(i=>`<i class="${i<=canNiv()?'si':''}"></i>`).join('')}</div><p class="nota">Con más nivel, los juveniles llegan más hechos y crecen más rápido.</p></section></div>`;}
  if(t==='sal'){const X=m.sal||[],W={};if(X.length){const q=new Set(X.map(x=>x.k));for(const c in S.jug)for(const j of S.jug[c])if(q.has(jk(j)))W[jk(j)]=[c,j];for(const c of m.can)if(c.pl&&q.has(jk(c.j)))W[jk(c.j)]=[c.pr||m.club,c.j];}
    const v=X.reduce((s,x)=>s+(x.v||0),0),aca=X.filter(x=>W[x.k]&&W[x.k][0]===m.club).length;
    return seg+(X.length?`<div class="can sal"><section class="can-jo"><div><b class="num">${v?plata(v):'US$ 0'}</b><p>vendiste en juveniles</p></div><div><b class="num">${X.length}</b><p>${X.length===1?'salió':'salieron'} de tu cantera</p></div><div><b class="num">${aca}</b><p>${aca===1?'sigue':'siguen'} en el club</p></div></section><section class="mc-p">${X.slice(0,30).map(x=>{const w=W[x.k];return`<div class="can-ex"><span class="no"><b>${esc(x.n)}</b><small>${PUESTO[x.p]}${w?`, ${edadJ(w[1])} años, nivel ${w[1][5]}`:', se retiró'}</small></span>${w?dot(w[0]):'<span></span>'}<b class="num">${x.v?plata(x.v):w&&w[0]===m.club?'En el club':w&&m.can.some(c=>c.pl&&jk(c.j)===x.k)?'Prestado':'Libre'}</b></div>`;}).join('')}</section></div>`:'<p class="vacio">Acá vas a ver a los que hagas debutar o vendas: dónde juegan y cuánto dejaron.</p>');}
  if(!m.can.length)return seg+'<p class="vacio">No quedan juveniles. La próxima camada llega al empezar el año.</p>';
  const ab=ui.canV!=null&&m.can.find(c=>jk(c.j)===ui.canV);if(ab)return vCanUno(ab);
  const L=m.can.slice().sort((a,b)=>b.j[5]-a.j[5]||b.j[6]-a.j[6]),R=m.rsv||{n:0,u:null,r:[]},u=R.u&&S.teams[R.u.t]?R.u:null,ri=u?u.t:canRival(R.n),li=L.find(canLista),me=li||L.filter(c=>!c.pr).sort((a,b)=>(canNota(b)||0)-(canNota(a)||0)||b.j[5]-a.j[5])[0];
  const go=u?u.g.slice(0,3).map(([n,g])=>esc(n)+(g>1?' '+g:'')).join(', '):'';
  return seg+`<div class="rs"><section class="mc-p rs-p"><h2>${u?'El último partido':'El primer partido'}</h2><div class="rs-m">${dot(m.club)}<b class="num${u?'':' vs'}">${u?`${u.a} - ${u.b}`:'vs.'}</b>${ri?dot(ri):''}</div><p class="rs-g">${u?go||(u.a?'Con goles de los que recién suben':'No hubo goles nuestros'):'Juega sola en cada fecha'}</p>${R.r.length?`<div class="rs-f"><span>Vienen</span><span class="mc-fo">${R.r.map(q=>`<i class="${q}">${q}</i>`).join('')}</span></div>`:''}${me?`<div class="rs-l"><div><b>${esc(me.j[0])}</b><small>${li?'Está para Primera':u?'El que mejor viene':'El que más promete'}</small></div>${li?`<button class="btn lleno" data-act="canSube" data-v="${esc(jk(me.j))}">Subirlo</button>`:`<button class="btn" data-act="canVer" data-v="${esc(jk(me.j))}">Verlo</button>`}</div>`:''}</section>
<section class="mc-p rs-t"><div class="rs-r enc"><span></span><span>Juvenil</span><span>Nota</span><span>Hoy</span><span>Techo</span></div>${L.map(c=>{const[p,q]=canRango(c),n=canNota(c),f=canFlecha(c),x=c===li?'Listo para debutar':canTxt(c).replace('Prestado a','En'),pu=+puDe(c.j)[0];return`<button class="rs-r" data-act="canVer" data-v="${esc(jk(c.j))}"><span class="pu p${PU_L(pu)}">${PUS[pu][0]}</span><span class="no"><b>${esc(c.j[0])}</b><small class="${x==='Listo para debutar'?'sb':x==='Sin contrato'?'bj':''}">${canEdad(c)}<span class="ra"> años</span>${x==='En la reserva'?'':'. '+x}</small></span><span class="nt num">${n==null||c.pr?'<span class="nn">–</span>':n.toFixed(1).replace('.',',')}<i class="${f>0?'s':f<0?'b':''}">${f>0&&!c.pr?'▲':f<0&&!c.pr?'▼':''}</i></span><em class="nv ${nvC(c.j[5])}">${c.j[5]}</em><span class="te">${p} a ${q}</span></button>`;}).join('')}</section></div>`;
}
function canMentor(c){return mcL().filter(j=>j[2]===c.j[2]&&edadJ(j)>=27).sort((a,b)=>b[5]-a[5])[0]||mcL().filter(j=>j[2]===c.j[2]).sort((a,b)=>b[5]-a[5])[0];}
function canPrestaA(c){const l=mcLiga(),yo=S.teams[S.mc.club],C=ligas().filter(x=>x.p===yo.p).flatMap(x=>x.teams).filter(t=>t!==S.mc.club&&S.teams[t]&&!S.teams[t].filial&&S.teams[t].lv<yo.lv+1&&S.teams[t].lv<c.j[5]+9).sort((a,b)=>S.teams[b].lv-S.teams[a].lv);return C[hash(jk(c.j)+S.year)%Math.max(1,Math.min(4,C.length))]||null;}
const canFirma=c=>redPl(Math.max(1e4,canValor(c)*.06));
function vCanUno(c){
  const j=c.j,[a,b]=canRango(c),me=canMentor(c),pr=canPrestaA(c),ed=canEdad(c),op=(k,t,s,on,no)=>`<button data-act="canOp" data-v="${k}" aria-pressed="${!!on}"${no?' disabled':''}><b>${t}</b><small>${s}</small></button>`,cf=canFirma(c);
  return`<div class="can uno"><section><header class="mc-top">${CASA_BTN('canVer','','Volver a la reserva')}${camiseta(S.mc.club,j[1],j[2]==='P',44)}<div class="mc-tit"><h1>${esc(j[0])}</h1><p>${PUESTO[j[2]]}, ${ed} años${c.de?', de '+esc(c.de):''}. Nivel ${j[5]}</p></div></header>
<div class="can-op">${op('reserva','Que juegue en la reserva',canChica(c)?'Ya le queda chica: casi no crece más ahí':'Crece parejo, sin apuro',c.plan==='reserva')}${op('mentor',me?'Entrenar con '+esc(apellidoJ(me[0],me[3])):'Entrenar con un grande',me?'Aprende más rápido. A él lo cansa un poco':'No hay nadie en su puesto',c.plan==='mentor',!me)}${op('subir','Subirlo a Primera','Crece con los minutos que le des, aunque sea un rato por partido',0,!!c.pr)}${op('prestado','Prestarlo',pr?`${esc(nombre(pr))} le asegura minutos este año`:'Nadie lo pide por ahora',c.plan==='prestado',!pr||!!c.pr)}${op('firmar',c.fir?'Ya firmó contrato':'Firmarle contrato',c.fir?'No se puede ir gratis':`${plata(cf)}. Sin contrato se va gratis a los 19`,c.fir,c.fir||S.mc.plata<cf)}${op('vender','Venderlo',c.mira?`${esc(nombre(c.mira))} paga ${plata(canValor(c))}`:'Todavía no preguntó nadie',0,!c.mira)}</div></section>
<section class="mc-p"><h2>Cómo viene</h2>${canCurva(c,266,92)}<p class="nota">Techo entre ${a} y ${b}. Se va aclarando cuanto más juega.</p><div class="mc-f"><span>${c.pr?'En el préstamo':'En la reserva'}</span><b>${c.pj} partidos${j[2]==='P'?'':`, ${c.g} ${c.g===1?'gol':'goles'}`}</b></div><div class="mc-f"><span>Creció este año</span><b>${Math.max(0,j[5]-c.h[c.h.length-1])}</b></div></section></div>`;
}
