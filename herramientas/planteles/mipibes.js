/* ---------- los pibes de la casa: la prueba, el debut y la decisión ----------
   S.mc.prb = la prueba pendiente {L: los ocho, q: con cuántos te podés quedar, s: elegidos, v: a quién mirás}. S.mc.dec = {k, pj, f}: un pibe de la casa pide
   jugar más. S.mc.ani = {k: {t: 'prom' (le prometiste) | 'mala' | 'eno', h: hasta qué fecha, n}}. En S.mc.sal, x.db = cuándo debutó, x.dy = el año que pidió. */
const PR_V={P:['Achica bárbaro','Va muy bien abajo','Juega bien con los pies','Manda en el área'],D:['Va bien de arriba','Sale jugando tranquilo','Marca muy encima','Es fuerte en el mano a mano'],M:['Ve el pase antes que nadie','No la pierde nunca','Corre por dos','Patea bien de afuera'],A:['Encara siempre','Define con las dos','Es rapidísimo','Aparece siempre en el área']},PR_F=['Le falta físico','Todavía es verde','Se cae cuando va perdiendo','Tiene que elegir mejor','Se apura','Es flaquito todavía'];
function canPrueba(){const m=S.mc,q=Math.min({barrio:3,interior:4,continente:3}[(m.oj||{}).z]||3,12-m.can.length);if(q<1){m.prb=null;return;}const L=[];while(L.length<8){const c=canNace(-4.8);c.nu=1;if(!L.some(x=>jk(x.j)===jk(c.j)))L.push(c);}m.prb={L,q,s:[],v:0};}
const prMejor=()=>{const p=S.mc.prb,v=c=>{const[a,b]=canRango(c);return a+b;};p.s=p.L.map((c,i)=>[v(c),i]).sort((a,b)=>b[0]-a[0]).slice(0,p.q).map(x=>x[1]);};
function prCierra(){const m=S.mc,p=m.prb;for(const i of p.s)if(m.can.length<14){const c=p.L[i];delete c.nu;c.j[1]=numLibre([...S.jug[m.club],...m.can.map(x=>x.j)],c.j[1]);m.can.push(c);}m.prb=null;}
const pibX=k=>(S.mc.sal||[]).find(x=>x.k===k&&x.v==null);
function pibJugo(j){const m=S.mc;if(S.mj)return;const k=jk(j),x=pibX(k);if(x&&!x.db){x.db=[S.year,S.se.fecha];if(x.y>=S.year-3)m.nov.push({k:'can',t:`${j[0]} debutó en Primera`});}}
const pibAnimo=k=>{const a=(S.mc.ani||{})[k];return a?a.t==='mala'?.6:a.t==='eno'?.45:1:1;};
function pibFecha(){
  const m=S.mc,f=S.se.fecha;if(m.prb&&f>=6){prMejor();prCierra();m.nov.push({k:'can',t:'El ayudante eligió por vos en la prueba de juveniles'});}
  const A=m.ani=m.ani||{};for(const k in A){const a=A[k],j=mcJ(k);if(!j||a.t==='mala'&&f>a.h){delete A[k];continue;}
    if(a.t==='prom'){if((m.pj[k]||0)>=a.n){delete A[k];m.nov.push({k:'can',t:`${j[0]} está contento: cumpliste con los minutos`});}else if(f>a.h){A[k]={t:'eno'};m.nov.push({k:'can',t:`${j[0]} se enojó: le prometiste minutos y no jugó`});}}}
  if(m.dec&&!mcJ(m.dec.k))m.dec=null;if(m.dec||f>S.se.total-7||f-(m.decf||-9)<8&&m.decy===S.year)return;
  for(const x of m.sal||[]){const j=x.v==null&&x.dy!==S.year&&!A[x.k]&&mcJ(x.k);if(!j||edadJ(j)>21||j[6]-j[5]<3||mcNo(x.k))continue;const n=f-(x.y===S.year?x.f||0:0),pj=m.pj[x.k]||0;
    if(n>=9&&pj/n<.25&&Math.random()<.22){x.dy=S.year;m.dec={k:x.k,pj,f:n};m.decf=f;m.decy=S.year;break;}}
}
function pibAnio(){ // vuelven los que se fueron a préstamo desde Primera
  const m=S.mc;m.ani={};m.dec=null;if(m.prb){prMejor();prCierra();}const L=S.jug[m.club];
  m.can=m.can.filter(c=>{if(!c.pl)return true;c.j[1]=numLibre(L,c.j[1]);L.push(c.j);m.nov.push({k:'can',t:`${c.j[0]} volvió del préstamo`});return false;});PLANT.clear();S.jugN=(S.jugN||0)+1;
}
const pibClub=j=>canPrestaA({j});
function decElige(o){
  const m=S.mc,d=m.dec,j=mcJ(d.k),f=S.se.fecha;m.dec=null;if(!j)return;
  if(o==='prom')m.ani[d.k]={t:'prom',h:f+6,n:(m.pj[d.k]||0)+3};else if(o==='mala')m.ani[d.k]={t:'mala',h:f+12};
  else{const t=pibClub(j),x=pibX(d.k);if(!t)return;const L=S.jug[m.club];L.splice(L.indexOf(j),1);m.can.push({j,h:[j[5]],plan:'prestado',pr:t,fir:true,pj:0,g:0,x:0,y:x.ll||S.year,de:x.de||'',nt:[],pl:1});PLANT.clear();S.jugN=(S.jugN||0)+1;if(m.on.includes(d.k))mcMejores(true);S.teams[m.club].lv=nivelJ(m.club);}
}
const pibCara=j=>SEL_CONF[j[3]]==='F'||hash(jk(j))%100<18?1:hash(jk(j))%100<30?2:0;
// un pibe de la casa pisa la cancha por primera vez: a0 son los que estaban antes del cambio (null si arranca de titular)
function pibDebuta(p,a0){
  if(S.mj)return false;let i=-1;const x=p.on.map((k,q)=>{const z=k&&(!a0||!a0.includes(k))&&pibX(k);if(z&&!z.db&&i<0){i=q;return z;}}).find(Boolean);if(!x)return false;
  x.db=[S.year,S.se.fecha];const j=mcJ(x.k),s=a0&&a0[i]&&mcJ(a0[i]),d=document.createElement('div');d.id='deb';
  d.innerHTML=`<div class="ptd dbt">${figDebut(pibCara(j),S.mc.club,j[1],apellidoJ(j[0],j[3]),s?s[1]:null)}<div class="de-t"><h1>${esc(j[0])}<br>debuta en Primera</h1><p>${edadJ(j)} años${x.de?', de '+esc(x.de):''}.${x.ll?` Llegó al club en ${x.ll}`:''}</p><button class="btn prim">A la cancha</button></div></div>`;
  document.body.append(d);const b=d.querySelector('button');b.focus();b.onclick=()=>{d.classList.add('sale');setTimeout(()=>d.remove(),180);if(!a0){const q=document.querySelector('[data-act=pvIr]');if(q)q.click();}};return true;
}
const pibMira=()=>{const m=S.mc;if(m&&!S.mj&&m.dec&&ui.tab==='mcSem'&&!S.se.fin&&!pvA()&&!ui.pvf)ui.tab='mcDec';if(!m||S.mj||ui.tab==='mcPrb'&&!m.prb)ui.tab==='mcPrb'&&(ui.tab='mcCan');if(ui.tab==='mcDec'&&(!m||S.mj||!m.dec||!mcJ(m.dec.k)))ui.tab='mcSem';};
/* --- lo que se ve --- */
function vMcPrb(){
  const m=S.mc,P=m.prb,[a]=colores(S.teams[m.club]),v=P.v,c=P.L[v],j=c.j,[p,q]=canRango(c),on=P.s.includes(v),lle=P.s.length>=P.q,h=hash(jk(j)),pu=+puDe(j)[0];
  return`<div class="ptd prb"><header class="pr-t"><button class="casa" data-act="tab" data-v="mcCan" aria-label="Volver a la cantera">${MCI('<path d="M15 5l-7 7 7 7"/>')}</button><div><h1>La prueba</h1><p>Vinieron ocho. Te podés quedar con ${['','uno','dos','tres','cuatro'][P.q]}</p></div><span>Elegiste <b class="num">${P.s.length}</b> de ${P.q}</span><button class="btn prim" data-act="prOk"${P.s.length?'':' disabled'}>Quedarme con ${P.s.length===1?'este':'estos'}</button></header>
<div class="pr-g"><section class="pr-c"><img src="per/fondo.webp" alt=""><i class="pr-p"></i><div>${P.L.map((c,i)=>{const s=P.s.includes(i);return`<button class="${s?'si':''}${i===v?' mira':''}" data-act="prV" data-v="${i}" aria-pressed="${i===v}">${figPibe(i,s?a:'#93A3C0')}<span>${s?MCI('<path d="M5 12.500l4.500 4.500L19 7.500"/>'):''}${esc(apellidoJ(c.j[0],c.j[3]))}</span></button>`;}).join('')}</div></section>
<section class="mc-p pr-i"><h2>El ojeador</h2><b class="pr-n">${esc(j[0])}</b><p>${PUS[pu][1]||PUESTO[j[2]]}, ${canEdad(c)} años${c.de?', de '+esc(c.de):''}</p><div class="pr-d"><div><b class="num">${j[5]}</b><span>hoy</span></div><div><b class="num">${p} a ${q}</b><span>puede llegar</span></div></div><p class="pr-o">${PR_V[j[2]][h%4]}. ${PR_F[(h>>3)%6]}.</p><button class="btn ${on||lle?'':'lleno'}" data-act="prE"${!on&&lle?' disabled':''}>${on?'Sacarlo':lle?'Ya elegiste '+['','uno','dos','tres','cuatro'][P.q]:'Elegirlo'}</button></section></div></div>`;
}
function vMcDec(){
  const m=S.mc,d=m.dec,j=mcJ(d.k),ap=esc(apellidoJ(j[0],j[3])),t=pibClub(j),op=(o,b,s,no)=>`<button class="dc-b" data-act="decOp" data-v="${o}"${no?' disabled':''}><b>${b}</b><span>${s}</span></button>`;
  return`<div class="ptd dcs"><section class="dc-e">${figOficina(m.club,pibCara(j)).replace('0 0 1344 756','96 0 1150 756')}<footer><b>${esc(j[0])}</b><span>${edadJ(j)} años. Jugó ${d.pj?`${d.pj} ${d.pj===1?'partido':'partidos'}`:'cero partidos'} en ${d.f} fechas</span></footer></section>
<section class="dc-d"><h1>${ap} quiere jugar más o salir a préstamo</h1><p>Vino con su representante y esperan una respuesta</p>${op('prom','Le prometo minutos','Si no juega tres de las próximas seis fechas, se enoja')}${op('prest','Que salga a préstamo',t?`${esc(nombre(t))} lo quiere. Vuelve el año que viene`:'Nadie lo pide por ahora',!t)}${op('mala','Que espere su momento','Se queda, pero va a entrenar de mala gana')}</section></div>`;
}
