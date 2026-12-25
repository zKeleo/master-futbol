/* ---------- los buenos que no juegan ----------
   Un jugador que por nivel tendría que ser titular y casi no juega, primero quiere jugar más y después pide irse. Solo en Mi club (S.mc sin S.mj).
   S.mc.bq = {clave: {h: sus últimos 10 partidos disponibles, el más nuevo al final (0 no jugó, 1 entró un rato, 2 jugó), s: 1 quiere jugar más o 2 pidió irse,
   d: los que pasaron desde que se quejó, f: la fecha del último cambio, y: hasta qué año espera, v: lo pusimos en venta nosotros}}.
   S.mc.bqs = los que se fueron al empezar el año: [nombre, club, plata]. Las partidas viejas arrancan sin nada y se arma solo. */
const BQ_N=10,BQ_D=8,BQ_NO=1/3,BQ_RATO=45; // cuántos mira, cuántos más espera, menos de qué parte, desde cuántos minutos es jugar
const bqL=()=>S.mc.bq=S.mc.bq||{},bqEs=k=>S&&S.mc&&!S.mj&&S.mc.bq&&S.mc.bq[k]&&S.mc.bq[k].s||0;
const bqSu=h=>[...h].reduce((s,c)=>s+c/2,0),bqSin=k=>rtAnda('diez')&&S.mc.rt.sin===k; // el que no puede jugar por el reto no cuenta
// una figura (85 o más) no acepta el banco; los demás se comparan también con el último titular de su línea
const bqDebe=(j,k)=>{const e=edadJ(j);if(e<21||e>34||j[5]<S.teams[S.mc.club].lv-(j[2]==='P'?1:2)||bqSin(k)||(S.mc.ani||{})[k])return false;
  return j[5]>=85||mcL().filter(x=>x[2]===j[2]&&x[5]>j[5]+1).length<ONCE[j[2]];};
function bqPasa(k){const M=S.mc,b=M.bq[k];if(b.v)M.vt=(M.vt||[]).filter(x=>x!==k);delete b.s;delete b.d;delete b.f;delete b.y;delete b.v;} // volvió a jugar
// en cada partido del club, antes de descontar las suspensiones. No usa Math.random ni cambia nada del partido
function bqPartido(cid,p){
  const M=S.mc;if(S.mj)return;const B=bqL(),L=mcL(),T=new Set(L.map(jk));for(const k in B)if(!T.has(k))delete B[k];
  for(const j of L){const k=jk(j),mi=p.en[k]==null?0:pvJugo(p,k);let b=B[k];
    if(!b){if(!bqDebe(j,k))continue;b=B[k]={h:''};}else if(b.s?edadJ(j)>34:!bqDebe(j,k)){if(b.s)bqPasa(k);delete B[k];continue;}
    if(mi<1&&(mcLes(k)||mcSu(k,cid)||(M.sus||{})[k]))continue; // lesionado o suspendido: ese partido no cuenta
    b.h=(b.h+(mi>=BQ_RATO?2:mi>=1?1:0)).slice(-BQ_N);const poco=b.h.length>=BQ_N&&bqSu(b.h)<BQ_N*BQ_NO-1e-9;
    if(b.s){if(b.h.length>=5&&bqSu(b.h.slice(-5))>=3)bqPasa(k);else if(b.s===1&&++b.d>=BQ_D&&poco){b.s=2;b.y=S.year+(j[5]<85||S.se.fecha>S.se.total*.7?1:0);b.f=S.se.fecha;delete b.d;for(const o of M.of||[])if(o.k===k)o.a=1;}}
    else if(poco){b.s=1;b.d=0;b.f=S.se.fecha;}}
  bqVenta();
}
const bqIdos=()=>Object.keys(bqL()).filter(k=>S.mc.bq[k].s===2&&mcJ(k)&&!bqSin(k));
function bqVenta(){const M=S.mc;M.vt=M.vt||[];for(const k of bqIdos())if(!M.vt.includes(k)){M.vt.push(k);M.bq[k].v=1;}}
// todos saben que se quiere ir: ofrecen entre el 75 y el 95 % de lo que vale. Las ofertas de antes (o.a) quedan como estaban
function bqPrecio(){const M=S.mc;for(const o of M.of||[]){if(o.bq||o.a||o.c||bqEs(o.k)!==2)continue;const j=mcJ(o.k);if(!j)continue;o.bq=1;o.m=Math.min(mrcRed(valorJ(j,M.club)*(.75+Math.random()*.2)),Math.max(o.m,mrcCaja(o.t)));}}
const bqPide=(o,v)=>Math.max(o.m+mrcPasoDe(o.m),mrcRed(Math.min(v,o.m*1.12)));
// después de cada fecha: con el mercado abierto preguntan más seguido por ellos
function bqFecha(){
  const M=S.mc;if(!M||S.mj||!M.bq)return;const L=bqIdos();if(!L.length)return;bqVenta();
  bqOfertas(L,.35);
}
function bqOfertas(L,p){if(mrcVentana().ab)for(const k of L)if(S.mc.of.length<5&&Math.random()<p)mrcOferta(k,true);bqPrecio();}
// el mejor club que lo quiera y lo pueda pagar
function bqClub(j,m){
  const c=S.mc.club,Y=S.teams[c],C=Object.keys(S.jug).filter(t=>{const T=S.teams[t];return T&&t!==c&&T.filial!==c&&Y.filial!==t&&mrcPuedeIr(c,t,j)&&mrcCaja(t)>=m&&!clasicoNombre(c,t);}).sort((a,b)=>S.teams[b].lv-S.teams[a].lv);
  return C.find(t=>j[5]>=S.teams[t].lv-5&&j[5]<=S.teams[t].lv+9)||C.find(t=>j[5]>=S.teams[t].lv-5)||null;
}
// al empezar el año: la cuenta arranca de cero y el que pidió irse y siguió sin jugar se va (si no es una figura o lo pidió sobre el final, espera un año más)
function bqNueva(){
  const M=S.mc;if(S.mj||!M)return;delete M.bqs;if(!M.bq)return;const B=M.bq,se=[];
  for(const k in B){const b=B[k],j=mcJ(k);if(!j||b.s!==2){delete B[k];continue;}if(edadJ(j)>34){bqPasa(k);delete B[k];continue;}b.h='';b.f=-9;}
  if(!Object.keys(B).length)return;mrcEstado();
  for(const k of bqIdos().filter(k=>S.year>B[k].y)){const j=mcJ(k);if(j[11]===S.year||mrcQuedan(M.club,j))continue;const m=mrcRed(valorJ(j,M.club)*.65),t=bqClub(j,m);if(!t)continue;mrcMover(j,M.club,t,m);delete B[k];se.push([j[0],t,m]);}
  if(se.length)M.bqs=se.sort((a,b)=>b[2]-a[2]);bqVenta();bqOfertas(bqIdos(),.7);
}
/* lo que se ve */
const bqTx=k=>['','Quiere jugar más','Pidió irse'][bqEs(k)];
function bqNum(k){const h=S.mc.bq[k].h,n=h.length,a=[...h].filter(c=>c==='2').length,r=[...h].filter(c=>c==='1').length;
  return n<3?'Lo pidió la temporada pasada':a&&r?`Jugó ${a} y entró en ${r} de los últimos ${n}`:a?`Jugó ${a} de los últimos ${n}`:r?`Entró un rato en ${r} de los últimos ${n}`:`No jugó en los últimos ${n}`;}
const bqFicha=(t,j)=>mcMio(t)&&bqEs(jk(j))?`<p class="nota" style="margin:-2px 0 12px">${bqTx(jk(j))}. ${bqNum(jk(j))}</p>`:'';
// una sola fila en La semana: [la fila, si es de hoy]
function bqFila(){
  const M=S.mc,ap=n=>esc(apellidoJ(n,'')),fila=(a,b,c='')=>`<div class="mc-f"><span>${a}<small>${b}</small></span>${c}</div>`,Q=M.bqs;
  if(Q&&Q.length&&S.se.fecha===0){const[n,t,m]=Q[0];return[Q.length>1?fila(`${ap(n)} y ${Q.length>2?Q.length-1+' más':ap(Q[1][0])} se fueron del club`,`Habían pedido irse. Entraron ${plata(Q.reduce((s,x)=>s+x[2],0))}`):fila(`${esc(n)} se fue a ${esc(nombre(t))}`,`Había pedido irse. Pagaron ${plata(m)}`),true];}
  const L=Object.keys(M.bq||{}).filter(k=>bqEs(k)&&mcJ(k)).map(k=>[k,mcJ(k),M.bq[k]]);if(!L.length)return null;
  const s=Math.max(...L.map(x=>x[2].s)),G=L.filter(x=>x[2].s===s).sort((a,b)=>b[1][5]-a[1][5]),[k,j]=G[0],a=ap(j[0]),nu=G.some(x=>S.se.fecha-x[2].f<2);
  if(G.length===1)return[fila(`${esc(j[0])} ${s===2?'pidió irse':'quiere jugar más'}`,bqNum(k),`<button class="btn chico" data-act="jugador" data-id="${M.club}" data-i="${mcL().indexOf(j)}">Ver</button>`),nu];
  return[fila(`${a} y ${G.length>2?G.length-1+' más':ap(G[1][1][0])} ${s===2?'pidieron irse':'quieren jugar más'}`.replace('más quieren jugar más','más quieren jugar'),'Casi no juegan','<button class="btn chico" data-act="mrcVender">Verlos</button>'),nu];
}
