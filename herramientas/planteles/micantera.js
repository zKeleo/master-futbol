/* ---------- la cantera de Mi club ----------
   S.mc.can = juveniles que todavía no están en el plantel: {j: jugador (igual que en S.jug), h: niveles anteriores, plan, de, pj, g, fir (firmó), pr (club al que
   está prestado), x: lo que lleva crecido, m: a quién sigue}. S.mc.oj = {z: dónde buscan, p: qué puesto}. S.mc.sal = los que salieron de acá: {k, n, p, y, v}. */
const CAN_Z={barrio:['En el barrio','2 o 3 por año',0,[2,3],0],interior:['En todo el país','Más para elegir',.06,[3,5],1.5],continente:['En todo el continente','Pocos y muy buenos',.25,[2,3],5]};
const CAN_L={URU:['Las Piedras','Rivera','Salto','Paysandú','Melo','Maldonado','Tacuarembó','La Teja','Cerro','Pando'],ARG:['Rosario','Lanús','Córdoba','Quilmes','Tucumán','Mendoza','Bahía Blanca','Santa Fe'],BRA:['Santos','Recife','Campinas','Salvador','Belém','Curitiba']};
const canNiv=()=>S.mc.inst&&S.mc.inst.cantera||(typeof mcInst==='function'?mcInst('cantera'):3);
const canRango=c=>{const f=Math.max(1,Math.round(8-c.pj*.22-(S.mc.dt.o==='ayudante'?2:0))),r=hash(jk(c.j))%100/100,a=Math.round(c.j[6]-f*(1-r)*1.1),b=Math.round(c.j[6]+f*r*1.1);return[Math.max(c.j[5]+1,Math.min(a,b-1)),Math.min(97,Math.max(b,c.j[5]+2))];};
function canNace(){
  const m=S.mc,T=S.teams[m.club],z=CAN_Z[(m.oj||{}).z]||CAN_Z.barrio,p=(m.oj||{}).p,L=[...S.jug[m.club]],base=fuerzaJ(S.jug[m.club]);const e=15+Math.floor(Math.random()*3);
  let pa=T.p;if(z===CAN_Z.continente&&Math.random()<.75){const o=Object.keys(TALENTO).filter(q=>contClub(q)===contClub(T.p)&&q!==T.p&&PAISES[q]);if(o.length)pa=o[Math.floor(Math.random()*o.length)];}
  const pu=p&&p!=='T'&&Math.random()<.65?p:'PDDMMMAA'[Math.floor(Math.random()*8)],bonus=z[4]+(canNiv()-3)*1.6+(m.dt.o==='juveniles'?2:0);
  const lv=Math.max(18,Math.round(Math.min(70,base)-13+(e-15)*2.5+Math.random()*6+bonus*.5)),joya=Math.random()<.035*(TALENTO[pa]||.6)*(1+bonus*.18);
  let te=Math.max(lv+8,base-4+Math.random()*13+bonus);if(joya)te=Math.max(te+4,82+Math.random()*12);if(te>90)te=90+(te-90)*.75;
  const j=[nombreNuevo(pa),numLibre([...L,...(m.can||[]).map(c=>c.j)],40+Math.floor(Math.random()*20)),pu,pa,S.year-e,lv,Math.min(97,Math.round(te)),0,0,null],de=pa===T.p&&CAN_L[pa]?CAN_L[pa][Math.floor(Math.random()*CAN_L[pa].length)]:PAISES[pa]||'';
  return{j,h:[lv-2,lv-1,lv],plan:'reserva',de,pj:0,g:0,fir:false,x:0,y:S.year};
}
function canIni(){const m=S.mc;if(m.can)return;m.oj=m.oj||{z:'barrio',p:'T'};m.sal=m.sal||[];m.can=[];for(let i=0;i<5;i++){const c=canNace();c.pj=Math.floor(Math.random()*14);m.can.push(c);}}
const canEdad=c=>edadJ(c.j);
// lo que crecen fecha a fecha, según el plan
function canFecha(){
  const m=S.mc;canIni();const n=Math.max(20,S.se.total);
  for(const c of m.can){const R={reserva:3.4,mentor:5.2,prestado:4.6}[c.plan]||3.4,ta=c.j[6]-c.j[5];if(Math.random()<.45){c.pj++;if(Math.random()<({A:.4,M:.14,D:.04,P:0}[c.j[2]]))c.g++;}
    if(ta<=0)continue;c.x+=R/n*(.5+Math.random())*(ta>14?1.35:ta<4?.6:1)*(1+(canNiv()-3)*.09);if(c.x>=1){c.x-=1;c.j[5]++;}
    if(c.plan==='mentor'){const q=c.m&&mcJ(c.m);if(!q){c.plan='reserva';c.m=null;}else m.en[c.m]=Math.max(20,mcEn(c.m)-1.5);}
    if(!c.fir&&canEdad(c)>=18&&!c.mira&&c.j[6]>=S.teams[m.club].lv&&Math.random()<.05)c.mira=canInteresado(c);}
}
function canInteresado(c){const yo=S.teams[S.mc.club],C=ligas().filter(l=>l.tier===1&&contClub(l.p)===contClub(yo.p)).flatMap(l=>l.teams).filter(t=>t!==S.mc.club&&S.teams[t]&&S.teams[t].lv>yo.lv+1);return C.length?C[Math.floor(Math.random()*C.length)]:null;}
const canValor=c=>redPl(Math.max(1e4,valorDe(c.j[5]+(c.j[6]-c.j[5])*.35,c.j[6],Math.max(17,canEdad(c)),S.teams[S.mc.club])*.8));
// al empezar otro año: se van los que nadie firmó, llega la camada nueva
function canAnio(){
  const m=S.mc;canIni();const se=[];
  m.can=m.can.filter(c=>{c.h.push(c.j[5]);if(c.h.length>6)c.h.shift();if(c.pr){c.pr=null;c.plan='reserva';}
    if(!c.fir&&canEdad(c)>=19){const t=c.mira||canInteresado(c);if(t&&S.jug[t]){c.j[11]=S.year;c.j[1]=numLibre(S.jug[t],c.j[1]);S.jug[t].push(c.j);}se.push(c.j[0]);return false;}
    if(canEdad(c)>=22){se.push(c.j[0]);return false;}return true;});
  const z=CAN_Z[m.oj.z]||CAN_Z.barrio,costo=canCosto(m.oj.z);if(costo&&m.plata<costo)m.oj.z='barrio';else if(costo)canPlata('Ojeadores',-costo);
  const q=z[3][0]+Math.floor(Math.random()*(z[3][1]-z[3][0]+1));for(let i=0;i<q&&m.can.length<12;i++)m.can.push(canNace());
  if(se.length)m.nov.push({k:'can',t:se.length===1?`${se[0]} se fue libre: no tenía contrato`:`${se.length} juveniles se fueron libres: no tenían contrato`});
}
const canCosto=z=>CAN_Z[z][2]?redPl(Math.max(2e4,mcCaja(S.mc.club)*CAN_Z[z][2])):0;
function canPlata(rubro,v,t){if(typeof mcMover==='function')mcMover(rubro,v,t);else S.mc.plata=Math.max(0,S.mc.plata+v);}
function canSubir(c){const m=S.mc,L=S.jug[m.club];m.can=m.can.filter(x=>x!==c);const j=c.j;j[1]=numLibre(L,j[1]);j[7]=0;j[8]=0;L.push(j);m.sal.unshift({k:jk(j),n:j[0],p:j[2],y:S.year,v:null});PLANT.clear();S.jugN=(S.jugN||0)+1;S.teams[m.club].lv=nivelJ(m.club);}
function canVender(c){const m=S.mc,t=c.mira,v=canValor(c);if(!t)return;m.can=m.can.filter(x=>x!==c);c.j[1]=numLibre(S.jug[t],c.j[1]);c.j[11]=S.year;S.jug[t].push(c.j);canPlata('Ventas',v,c.j[0]);m.sal.unshift({k:jk(c.j),n:c.j[0],p:c.j[2],y:S.year,v});PLANT.clear();S.jugN=(S.jugN||0)+1;}
/* --- lo que se ve --- */
function canCurva(c,w,h){ // cómo creció y hasta dónde puede llegar
  const p=[...c.h,c.j[5]].slice(-5),[a,b]=canRango(c),mn=Math.min(...p)-4,mx=b+3,y=v=>h-4-(v-mn)/(mx-mn)*(h-8),x=i=>4+i*(w*.52)/(p.length-1),e=x(p.length-1),q=y(p[p.length-1]);
  return`<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" role="img" aria-label="Cómo creció y hasta dónde puede llegar"><path d="M${e} ${q}L${w-4} ${y(b)}V${y(a)}Z" fill="#8FA3CF" fill-opacity=".45"/><path d="M${p.map((v,i)=>x(i).toFixed(1)+' '+y(v).toFixed(1)).join('L')}" fill="none" stroke="#F2F4F8" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${e}" cy="${q}" r="4" fill="#F2F4F8"/></svg>`;}
const canTxt=c=>c.pr?`Prestado a ${esc(nombre(c.pr))}`:c.plan==='mentor'&&c.m?`Entrena con ${esc(apellidoJ(...(q=>[q[0],q[3]])(mcJ(c.m)||c.j)))}`:c.mira?`${esc(nombre(c.mira))} lo mira`:c.j[5]>=S.teams[S.mc.club].lv-7?'Listo para debutar':c.y===S.year&&c.pj<4?'Recién llegado':!c.fir&&canEdad(c)>=17?'Sin contrato':'En la reserva';
function vMcCan(){
  const m=S.mc;canIni();const t=ui.canT||'juv',seg=`<div class="mc-sub"><div class="seg mc-pasos">${[['juv','Juveniles'],['oj','Ojeadores'],['sal','Salieron de acá']].map(([k,n])=>`<button data-act="canT" data-v="${k}" aria-pressed="${t===k}">${n}</button>`).join('')}</div><span>${t==='juv'?(m.can.length?`${m.can.length} juveniles`:''):t==='oj'?'Los que encuentren llegan al empezar el año':''}</span></div>`;
  if(t==='oj'){const o=m.oj;return seg+`<div class="can dos"><section class="mc-p"><h2>Dónde buscan</h2><div class="zos">${Object.entries(CAN_Z).map(([k,z])=>{const c=canCosto(k);return`<button data-act="canZ" data-v="${k}" aria-pressed="${o.z===k}"><span><b>${z[0]}</b><small>${z[1]}</small></span><em class="num">${c?plata(c):'Gratis'}</em></button>`;}).join('')}</div></section><section class="mc-p"><h2>Qué puesto te hace falta</h2><div class="seg mc-pasos lleno">${[['T','Todos'],['P','Arco'],['D','Defensa'],['M','Medio'],['A','Ataque']].map(([k,n])=>`<button data-act="canP" data-v="${k}" aria-pressed="${o.p===k}">${n}</button>`).join('')}</div><h2 style="margin-top:14px">La cantera, nivel ${canNiv()} de 5</h2><div class="niv5">${[1,2,3,4,5].map(i=>`<i class="${i<=canNiv()?'si':''}"></i>`).join('')}</div><p class="nota">Con más nivel, los juveniles llegan más hechos y crecen más rápido.</p></section></div>`;}
  if(t==='sal'){const X=m.sal||[],W={};if(X.length){const q=new Set(X.map(x=>x.k));for(const c in S.jug)for(const j of S.jug[c])if(q.has(jk(j)))W[jk(j)]=[c,j];}
    const v=X.reduce((s,x)=>s+(x.v||0),0),aca=X.filter(x=>W[x.k]&&W[x.k][0]===m.club).length;
    return seg+(X.length?`<div class="can sal"><section class="can-jo"><div><b class="num">${v?plata(v):'US$ 0'}</b><p>vendiste en juveniles</p></div><div><b class="num">${X.length}</b><p>${X.length===1?'salió':'salieron'} de tu cantera</p></div><div><b class="num">${aca}</b><p>${aca===1?'sigue':'siguen'} en el club</p></div></section><section class="mc-p">${X.slice(0,30).map(x=>{const w=W[x.k];return`<div class="can-ex"><span class="no"><b>${esc(x.n)}</b><small>${PUESTO[x.p]}${w?`, ${edadJ(w[1])} años, nivel ${w[1][5]}`:', se retiró'}</small></span>${w?dot(w[0]):'<span></span>'}<b class="num">${x.v?plata(x.v):w&&w[0]===m.club?'En el club':'Libre'}</b></div>`;}).join('')}</section></div>`:'<p class="vacio">Acá vas a ver a los que hagas debutar o vendas: dónde juegan y cuánto dejaron.</p>');}
  const L=m.can.slice().sort((a,b)=>canRango(b)[1]-canRango(a)[1]||b.j[5]-a.j[5]),J=L[0];if(!J)return seg+'<p class="vacio">No quedan juveniles. La próxima camada llega al empezar el año.</p>';
  const ab=ui.canV!=null&&m.can.find(c=>jk(c.j)===ui.canV);if(ab)return vCanUno(ab);const[a,b]=canRango(J),cre=J.j[5]-J.h[J.h.length-1];
  return seg+`<div class="can"><section class="can-jo"><div class="t">${camiseta(m.club,J.j[1],J.j[2]==='P',58)}<div><h2>${esc(J.j[0])}</h2><p>${PUESTO[J.j[2]]}, ${canEdad(J)} años</p></div></div><div class="gr"><div><b class="num">${J.j[5]}</b><small>${cre>0?`Creció ${cre} este año`:canTxt(J)}</small></div><div>${canCurva(J,140,58)}<small>Techo: ${a} a ${b}</small></div></div><div class="bt"><button class="btn lleno" data-act="canSube" data-v="${esc(jk(J.j))}"${J.pr?' disabled':''}>Subirlo</button><button class="btn" data-act="canVer" data-v="${esc(jk(J.j))}">Ver opciones</button></div></section>
<section class="mc-p"><div class="can-f enc"><span>Los demás</span><span>Hoy</span><span>Techo</span><span></span></div>${L.slice(1).map(c=>{const[p,q]=canRango(c),x=canTxt(c);return`<button class="can-f" data-act="canVer" data-v="${esc(jk(c.j))}"><span class="no"><b>${esc(c.j[0])}</b><small class="${x==='Listo para debutar'?'sb':x==='Sin contrato'?'bj':''}">${PUESTO[c.j[2]]}, ${canEdad(c)}. ${x}</small></span><b class="num">${c.j[5]}</b><span>${p} a ${q}</span>${MCI('<path d="M9 6l6 6-6 6"/>')}</button>`;}).join('')}</section></div>`;
}
function canMentor(c){return mcL().filter(j=>j[2]===c.j[2]&&edadJ(j)>=27).sort((a,b)=>b[5]-a[5])[0]||mcL().filter(j=>j[2]===c.j[2]).sort((a,b)=>b[5]-a[5])[0];}
function canPrestaA(c){const l=mcLiga(),yo=S.teams[S.mc.club],C=ligas().filter(x=>x.p===yo.p).flatMap(x=>x.teams).filter(t=>t!==S.mc.club&&S.teams[t]&&!S.teams[t].filial&&S.teams[t].lv<yo.lv+1&&S.teams[t].lv<c.j[5]+9).sort((a,b)=>S.teams[b].lv-S.teams[a].lv);return C[hash(jk(c.j)+S.year)%Math.max(1,Math.min(4,C.length))]||null;}
const canFirma=c=>redPl(Math.max(1e4,canValor(c)*.06));
function vCanUno(c){
  const j=c.j,[a,b]=canRango(c),me=canMentor(c),pr=canPrestaA(c),ed=canEdad(c),op=(k,t,s,on,no)=>`<button data-act="canOp" data-v="${k}" aria-pressed="${!!on}"${no?' disabled':''}><b>${t}</b><small>${s}</small></button>`,cf=canFirma(c);
  return`<div class="can uno"><section><header class="mc-top">${CASA_BTN('canVer','','Volver a los juveniles')}${camiseta(S.mc.club,j[1],j[2]==='P',44)}<div class="mc-tit"><h1>${esc(j[0])}</h1><p>${PUESTO[j[2]]}, ${ed} años${c.de?', de '+esc(c.de):''}. Nivel ${j[5]}</p></div></header>
<div class="can-op">${op('reserva','Que juegue en la reserva','Crece parejo, sin apuro',c.plan==='reserva')}${op('mentor',me?'Entrenar con '+esc(apellidoJ(me[0],me[3])):'Entrenar con un grande',me?'Aprende más rápido. A él lo cansa un poco':'No hay nadie en su puesto',c.plan==='mentor',!me)}${op('subir','Subirlo a Primera','Crece rápido si juega. Si no juega, se frena',0,!!c.pr)}${op('prestado','Prestarlo',pr?`${esc(nombre(pr))} le asegura minutos este año`:'Nadie lo pide por ahora',c.plan==='prestado',!pr||!!c.pr)}${op('firmar',c.fir?'Ya firmó contrato':'Firmarle contrato',c.fir?'No se puede ir gratis':`${plata(cf)}. Sin contrato se va gratis a los 19`,c.fir,c.fir||S.mc.plata<cf)}${op('vender','Venderlo',c.mira?`${esc(nombre(c.mira))} paga ${plata(canValor(c))}`:'Todavía no preguntó nadie',0,!c.mira)}</div></section>
<section class="mc-p"><h2>Cómo viene</h2>${canCurva(c,266,92)}<p class="nota">Techo entre ${a} y ${b}. Se va aclarando cuanto más juega.</p><div class="mc-f"><span>${c.pr?'En el préstamo':'En la reserva'}</span><b>${c.pj} partidos${j[2]==='P'?'':`, ${c.g} ${c.g===1?'gol':'goles'}`}</b></div><div class="mc-f"><span>Creció este año</span><b>${Math.max(0,j[5]-c.h[c.h.length-1])}</b></div></section></div>`;
}
