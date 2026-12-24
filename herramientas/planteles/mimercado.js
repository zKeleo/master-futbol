/* ---------- el mercado de Mi club ----------
   Se compra y se vende en dos ventanas: antes de la primera fecha y a mitad de temporada (mrcVentana). Lo del año va en S.mc.mr:
   {y, c (club), int:{ventana|club|jugador:{n (ofertas hechas), pide}}, fue (los que se fueron de tu club este año, no vuelven),
   of1 (a quiénes ya se los ofreciste en esta ventana), vino (partidos que llevaba el club cuando llegó), cg}. Las ofertas que te hacen van
   en S.mc.of: [{k (jugador), t (club), m (plata), v (fecha en que vencen), c (ya pediste más)}] y los que ofrecés, en S.mc.vt.
   cg: los goles de una fecha vieja se vuelven a sortear cada vez con el plantel del club. Si a un club le cambia el plantel en la mitad
   del año, los goleadores de lo ya jugado cambiarían. Por eso, justo antes del pase, se anota en cg[club] quiénes podían hacer goles y
   cuánto pesaba cada uno (U y W), y qué partidos se jugaron así (m). Lo que se juega después usa el plantel nuevo. */
function mrcVentana(){
  const se=S.se,L=se.L,h=Math.round(L/2),n=L>=14?6:Math.max(2,Math.round(L*.4)),ini=Math.max(1,h-Math.ceil(n/2)),fin=ini+n-1,f=se.fecha,ab=!se.fin&&(f===0||(f>=ini&&f<=fin));
  return{ab,id:f<ini?'a':'b',cierra:f===0?1:fin+1,tx:ab?`Mercado abierto hasta que juegues la fecha ${f===0?1:fin+1}`:!se.fin&&f<ini?`El mercado abre después de la fecha ${ini}. Mientras tanto podés mirar.`:'El mercado ya cerró. Vuelve a abrir antes de la próxima temporada.'};
}
function mrcEstado(){
  const m=S.mc;if(m.mr&&m.mr.y===S.year&&m.mr.c===m.club)return m.mr;
  m.mr={y:S.year,c:m.club,int:{},fue:{},of1:{},vino:{},cg:{}};m.of=[];m.vt=(m.vt||[]).filter(k=>mcJ(k));
  if(S.se.fecha===0&&!S.se.fin){mrcOfrecidos();for(let i=0;i<2;i++)if(Math.random()<.4)mrcLlega();}
  guardar();return m.mr;
}
/* --- plata --- */
const mrcPasoDe=x=>x<1e4?1e3:x<2e5?1e4:x<1e6?5e4:x<1e7?1e5:x<3e7?5e5:x<1e8?1e6:5e6;
const mrcRed=x=>{const p=mrcPasoDe(x);return Math.max(p,Math.round(x/p)*p);};
const mrcCaja=t=>{const T=S.teams[t];if(T.cj==null)T.cj=Math.round(valorJug(t)*.25);return T.cj;};
/* --- los goles de las fechas viejas --- */
const mrcCg=t=>{const r=S.mc&&S.mc.mr;return r&&r.y===S.se.year&&r.cg[t]||null;};
function mrcPlantel(t){
  const c=mrcCg(t),P=plantelGol(t);if(!c)return P;const kk='c'+t;let R=PLANT.get(kk);if(R)return R;
  const L=S.jug[t],ix={};L.forEach((j,i)=>ix[jk(j)]=i);R=c.U.map(([n,ap,k])=>({n,ap,k,j:ix[k]==null?-1:ix[k],w:0}));
  for(const p of P){const k=jk(L[p.j]),x=R.find(q=>q.k===k);if(x)x.w=p.w;else R.push({n:p.n,ap:p.ap,k,j:p.j,w:p.w});}
  PLANT.set(kk,R);return R;
}
const mrcCl=(cid,cl,a,b,ga,gb)=>[cid,cl,a,b,ga,gb].join('|');
function mrcGol(P,t,cid,cl,a,b,ga,gb){const c=mrcCg(t),i=c&&c.m[mrcCl(cid,cl,a,b,ga,gb)];return i==null||!c?P:P.map((p,k)=>({...p,w:c.W[i][k]||0}));}
const mrcJugo=t=>[...Object.keys(S.se.ligas).filter(k=>S.se.ligas[k].teams.includes(t)),...Object.keys(S.se.copas)].flatMap(cid=>jugadosDe(cid).filter(x=>x[1]===t||x[2]===t).map(x=>[cid,...x]));
function mrcCongelar(t){
  const C=mrcEstado().cg,P=mrcPlantel(t),L=S.jug[t],c=C[t]=C[t]||{U:[],W:[],m:{}};
  c.U=P.map(p=>[p.n,p.ap,p.k||jk(L[p.j])]);c.W.push(P.map(p=>p.w));for(const x of mrcJugo(t)){const k=mrcCl(...x);if(c.m[k]==null)c.m[k]=c.W.length-1;}
}
// cuántos partidos se le anotan a fin de año al que llegó en la mitad
function mrcPj(j,t,pj,n,g){const r=S.mc.mr,v=r&&r.y===S.se.year?r.vino[t+'|'+jk(j)]:null;return v==null?pj:Math.max(Math.ceil(g*.7),Math.round(pj*(n-v)/n));}
/* --- el pase --- */
const mrcQuedan=(t,j)=>{const L=S.jug[t];return L.length<=18?'jug':j[2]==='P'&&L.filter(x=>x[2]==='P').length<=2?'arq':'';};
function mrcMover(j,de,a,m){
  const M=S.mc,r=mrcEstado(),k=jk(j),A=S.jug[de],B=S.jug[a],vende=de===M.club;
  if(S.se.fecha>0){
    const n=mrcJugo(de).length,o=A.filter(x=>x[2]===j[2]&&x[5]>j[5]).length,O=ONCE[j[2]],g=golesDe(de,A.indexOf(j)).g,pj=vende?M.pj[k]||0:Math.min(n,Math.max(Math.ceil(g*.7),Math.round(n*(o<O?.85:o<O*2?.45:.1))));
    if(pj){j[7]+=pj;j[8]+=g;(j[10]=j[10]||[]).push([S.se.year,de,pj,g,j[5]]);if(j[10].length>14)j[10].shift();}
    const otro=vende?a:de;mrcCongelar(otro);if(vende)r.vino[a+'|'+k]=mrcJugo(a).length;
  }
  A.splice(A.indexOf(j),1);j[1]=numLibre(B,j[1]);if(j[10]==null)j[10]=null;j[11]=S.year;B.push(j);
  const ca=mrcCaja(a===M.club?de:a);if(vende){canPlata('ventas',m,'Venta de '+k.split('|')[0]);S.teams[a].cj=ca-m;r.fue[k]=1;delete M.en[k];delete M.les[k];delete M.pj[k];M.nov=M.nov.filter(x=>x.j!==k);M.of=M.of.filter(x=>x.k!==k);M.vt=M.vt.filter(x=>x!==k);ui.mcSel=null;}
  else{canPlata('compras',-m,'Llegó '+k.split('|')[0]);S.teams[de].cj=ca+m;}
  PLANT.clear();S.jugN=(S.jugN||0)+1;S.teams[de].lv=nivelJ(de);S.teams[a].lv=nivelJ(a);
  if(vende)mcMejores(true);
  if(S.pases&&S.pases.y===S.year){S.pases.l.push([j[0],j[2],edadJ(j),de,a,m]);S.pases.l.sort((x,y)=>y[5]-x[5]);S.pases.n++;}
  guardar();
}
/* --- comprar: qué dice el club y qué dice el jugador --- */
const mrcInt=(t,k)=>{const r=mrcEstado(),q=mrcVentana().id+'|'+t+'|'+k;return r.int[q]||{n:0};};
function mrcInfo(t,j){
  const T=S.teams[t],Y=S.teams[S.mc.club],L=S.jug[t],k=jk(j),e=edadJ(j),v=valorJ(j,t),r=mrcEstado(),it=mrcInt(t,k),pos=L.filter(x=>x[2]===j[2]&&x[5]>j[5]).length,O=ONCE[j[2]],fig=L.filter(x=>x[5]>j[5]).length<2,cla=!!clasicoNombre(t,S.mc.club);
  let f=1+(fig?.22:0)+(pos<O?.14:pos>=O*2?-.2:0)+Math.max(-.2,Math.min(.28,(j[5]-T.lv)*.03))+(e<=23&&j[6]-j[5]>=6?.12:0)-(e>=32?.25:e>=30?.1:0)+(L.length<=20?.15:0)+(cla?.35:0)+(T.lv>Y.lv+8?.08:0);
  f*=.95+(hash(t+k+S.year)%11)/100;let no=v*f*.76,si=v*f*1.14;if(it.pide)si=Math.min(si,it.pide);if(no>=si)no=si*.9;
  // el jugador: [cuánto pesa, por qué sí, por qué no]
  const M=mcL(),mio=M.filter(x=>x[2]===j[2]&&x[5]>=j[5]).length,d=Y.lv-T.lv,l=mcLiga(),vu=j[3]===Y.p&&T.p!==Y.p,otroC=contClub(T.p)!==contClub(Y.p),F=[];
  if(d>=1.5)F.push([Math.min(.3,d*.035),'da un salto de nivel']);else if(d<=-1.5)F.push([Math.max(-.6,d*.04)+(e>=32?.12:0),'bajaría de nivel']);
  F.push(mio<O?[.16,'sería titular']:mio<O*2?[-.05,'pelearía el puesto']:[-.18,'vería pocos minutos']);
  if(vu)F.push([e>=30?.38:.2,'vuelve a su país']);else if(otroC)F.push([contClub(T.p)==='E'&&e<30?-.28:-.14,'tendría que cambiar de continente']);
  if(l&&l.tier>1)F.push([-.15,'no quiere jugar en el ascenso']);if(j[5]>Y.lv+8)F.push([-.22,'apunta más alto']);if(cla)F.push([-.35,'no se pasa a la contra']);
  if(S.se.fecha>0&&j[11]===S.year)F.push([-.35,'recién llegó a su club']);if(e<=22&&d<0)F.push([-.08,'quiere crecer en un club más grande']);
  const p=Math.max(.03,Math.min(.96,F.reduce((s,x)=>s+x[0],.6))),S1=F.slice().sort((a,b)=>b[0]-a[0]),b=S1[0],w=S1[S1.length-1],q=mrcQuedan(t,j);
  const no2=fpNo()?fpNoTx():r.fue[k]?'Se fue de tu club este año. Podés volver a buscarlo el año que viene.':mcJ(k)?`Ya tenés un ${esc(j[0])} de la misma edad.`:q==='jug'?`${esc(nombre(t))} no lo vende: se quedaría con muy pocos jugadores.`:q==='arq'?`${esc(nombre(t))} no lo vende: se quedaría sin arqueros.`:M.length>=30?'Tu plantel está completo: tenés 30 jugadores. Vendé a uno para hacerle lugar.':it.n>=3?(it.x?'No quiere venir. Probá en el próximo mercado.':'Ya hiciste 3 ofertas por él. Probá en el próximo mercado.'):'';
  return{v,no,si,max:si*1.35,p,it,no2,mio,porque:fig?'es una de sus figuras':e<=23&&j[6]-j[5]>=6?'le ven mucho futuro':pos<O?'es titular':'',
    dice:p>=.65?`Lo más probable es que sí${b[0]>0?': '+b[1]:''}`:p>=.35?`Puede ser${b[0]>0?': '+b[1]+(w[0]<-.06?', pero '+w[1]:''):w[0]<0?', aunque '+w[1]:''}`:`Es difícil: ${w[1]}`,peor:w[0]<0?w[1]:'prefiere quedarse'};
}
const mrcJ=O=>O&&S.jug[O.t]&&S.jug[O.t].find(j=>jk(j)===O.k);
function mrcAbrir(t,k){const j=S.jug[t]&&S.jug[t].find(x=>jk(x)===k);if(!j)return;const I=mrcInfo(t,j);ui.mrcY=scrollY;ui.mrcO={t,k,m:mrcRed(Math.min(I.it.pide||I.v,Math.max(1e3,S.mc.plata))),r:null};scrollTo(0,0);}
function mrcMandar(pagar){
  const O=ui.mrcO,j=mrcJ(O),M=S.mc;if(!j||!mrcVentana().ab)return;const I=mrcInfo(O.t,j),m=pagar?I.it.pide:O.m;if(I.no2||m>M.plata)return;O.m=m;
  const r=mrcEstado(),q=mrcVentana().id+'|'+O.t+'|'+O.k,it=r.int[q]=r.int[q]||{n:0};it.n++;O.nu=1;
  const x=(m-I.no)/(I.si-I.no),z=Math.random();
  if(m>=I.si||(x>0&&z<x*x*.7)){
    if(Math.random()<I.p){O.r={t:'si',de:O.t,j:j.slice(),n:mcL().filter(x=>x[2]===j[2]).length+1};mrcMover(j,O.t,M.club,m);O.r.j[1]=j[1];return;}
    it.n=3;it.x=1;O.r={t:'nj',tx:I.peor};}
  else if(x>0&&z<.88){it.pide=Math.max(mrcRed(m)+mrcPasoDe(m),mrcRed(I.si*(.9+Math.random()*.1)));O.r={t:'pide',m:it.pide};}
  else O.r={t:'no',tx:x>0?'Lo pensaron y no los convenció':'Les pareció poco'+(I.porque?': '+I.porque:'')};
  guardar();
}
/* --- mover la oferta sin volver a dibujar la pantalla --- */
function mrcMonto(m){const O=ui.mrcO,j=mrcJ(O);if(!j)return;const I=mrcInfo(O.t,j);O.m=Math.max(mrcPasoDe(1),Math.min(mrcRed(I.max),mrcRed(m)));
  const q=S.mc.plata-O.m;$('.mrc-cifra').textContent=plata(O.m);$('.mrc-regla u').style.left=Math.min(100,O.m/I.max*100)+'%';const g=$('.mrc-regla input');g.value=Math.round(O.m/I.max*1000);g.setAttribute('aria-valuetext',plata(O.m));
  $('#mrcQ').innerHTML=mrcTeQuedan(q);$('[data-act=mrcMandar]').disabled=q<0;}
const mrcTeQuedan=q=>q<0?`<span class="bj">No te alcanza: te faltan <b>${plata(-q)}</b></span>`:`Si sale, te quedan <b>${q<1e3?'sin plata':plata(q)}</b>`.replace('te quedan <b>sin plata</b>','te quedás sin plata')+fpOferta();
function mrcPaso(d){const O=ui.mrcO;mrcMonto(O.m+d*mrcPasoDe(d<0?O.m-1:O.m));}
/* --- te quieren comprar a uno --- */
function mrcPuedeIr(a,b,j){const c=contClub(S.teams[b].p);return contClub(S.teams[a].p)===c||(c==='E'&&S.teams[b].lv>=60)||/^(KSA|USA|MEX|QAT|UAE|JPN|CHN)$/.test(S.teams[b].p)||j[3]===S.teams[b].p;}
function mrcOferta(k,puesto){ // busca un club para ese jugador y deja la oferta. puesto: lo ofreciste vos
  const M=S.mc,j=mcJ(k),Y=S.teams[M.club];if(!j||j[11]===S.year||M.of.some(o=>o.k===k)||mrcQuedan(M.club,j))return null;const v=valorJ(j,M.club);
  const c=shuffle(Object.keys(S.jug).filter(t=>{const T=S.teams[t];return T&&t!==M.club&&T.lv>=Y.lv-(puesto?14:2)&&j[5]>=T.lv-5&&j[5]<=T.lv+9&&T.filial!==M.club&&Y.filial!==t&&mrcPuedeIr(M.club,t,j)&&!M.of.some(o=>o.t===t);})).slice(0,40);
  for(const t of c){if(clasicoNombre(M.club,t))continue;const m=mrcRed(v*(puesto?.8+Math.random()*.35:.8+Math.random()*.6));if(m>mrcCaja(t))continue;const o={k,t,m,v:Math.min(mrcVentana().cierra,S.se.fecha+3)};M.of.push(o);return o;}
  return null;
}
function mrcLlega(){ // una oferta por alguno de los tuyos: les gustan los buenos y los jóvenes
  const M=S.mc,L=mcL().filter(j=>j[11]!==S.year&&!M.of.some(o=>o.k===jk(j)));if(!L.length||M.of.length>=4)return;const top=Math.max(...L.map(j=>j[5])),w=L.map(j=>Math.pow(1.13,j[5]-top)*(edadJ(j)<=24?1.5:edadJ(j)>=32?.35:1));
  let x=Math.random()*w.reduce((a,b)=>a+b,0),i=0;while(i<L.length-1&&(x-=w[i])>0)i++;mrcOferta(jk(L[i]));
}
// a los que ofreciste, la primera vez en cada ventana los mira algún club
function mrcOfrecidos(k0){const M=S.mc,r=mrcEstado(),V=mrcVentana();if(!V.ab)return;for(const k of k0?[k0]:M.vt){const q=V.id+k;if(r.of1[q])continue;r.of1[q]=1;if(Math.random()<.65)mrcOferta(k,true);}}
function mrcFecha(){
  const M=S.mc,f=S.se.fecha,V=mrcVentana();mrcEstado();if(!V.ab){M.of=[];return;}M.of=M.of.filter(o=>o.v>f&&mcJ(o.k));
  mrcOfrecidos();for(const k of M.vt)if(M.of.length<5&&Math.random()<.3)mrcOferta(k,true);if(Math.random()<.32)mrcLlega();
}
const mrcOf=()=>{mrcEstado();return mrcVentana().ab?S.mc.of.filter(o=>o.v>S.se.fecha&&mcJ(o.k)&&S.teams[o.t]):[];};
function mcFilasOfertas(){const l=mrcOf(),f=l.slice(0,l.length>2?1:2).map(o=>`<div class="mc-f"><span>${esc(nombre(o.t))} ofrece <b>${plata(o.m)}</b> por ${esc(o.k.split('|')[0])}</span><button class="btn chico" data-act="mrcResp" data-v="${esc(o.k)}">Responder</button></div>`);if(l.length>2)f.push(`<div class="mc-f"><span>Tenés ${l.length-1} ofertas más por tus jugadores</span><button class="btn chico" data-act="mrcVender">Verlas</button></div>`);return f;}
const mrcPedido=(o,v)=>mrcRed(Math.max(o.m*1.18,v*1.1));
function mrcResponder(q){
  const R=ui.mrcR,o=mrcOf().find(x=>x.k===R.k),M=S.mc,j=o&&mcJ(o.k);if(!j)return;const fin=m=>{const cam=camiseta(M.club,j[1]||'',j[2]==='P',66);R.r={t:'v',de:o.t,m,cam,n:j[0],pu:j[2]};mrcMover(j,M.club,o.t,m);};
  if(mrcQuedan(M.club,j)&&q!=='no')return;
  if(q==='si')fin(o.m);
  else if(q==='no'){M.of=M.of.filter(x=>x!==o);ui.mrcR=null;}
  else{const v=valorJ(j,M.club),X=mrcPedido(o,v),p=Math.max(.08,Math.min(.75,.75-(X/v-1.1)*1.3)),z=Math.random();o.c=1;
    if(X<=mrcCaja(o.t)&&z<p)fin(X);else if(z<p+(1-p)*.6){const m=mrcRed(o.m+(X-o.m)*(.25+Math.random()*.4));o.sube=m>o.m&&m<=mrcCaja(o.t);if(o.sube)o.m=m;}else{M.of=M.of.filter(x=>x!==o);R.r={t:'b',de:o.t,m:X,n:j[0]};}}
  guardar();
}
/* --- el buscador --- */
let MRC=null;
const mrcNorm=s=>(/[^\x00-\x7f]/.test(s)?s.normalize('NFD').replace(/[\u0300-\u036f]/g,''):s).toLowerCase();
function mrcIdx(){ // todos los jugadores de la partida, del mejor al peor. Se arma de nuevo solo cuando cambia algún plantel
  const k=S.year+'|'+(S.jugN||0)+'|'+S.se.fin;if(MRC&&MRC.J===S.jug&&MRC.k===k)return MRC;
  const a=[];for(const t in S.jug)if(S.teams[t])for(const j of S.jug[t])a.push([j,t]);a.sort((x,y)=>y[0][5]-x[0][5]||y[0][4]-x[0][4]);
  return MRC={J:S.jug,k,a,v:new Float64Array(a.length),tx:null,o:{}};
}
const mrcQ=()=>ui.mq=ui.mq||{q:'',pu:'',al:true,p:'',na:'',ed:'',or:'nv',mas:false};
function mrcBusca(){
  const I=mrcIdx(),q=mrcQ(),a=I.a,mio=S.mc.club,pais=S.teams[mio].p,w=mrcNorm(q.q).split(/\s+/).filter(Boolean),[e1,e2]={j:[0,21],m:[22,28],g:[29,99]}[q.ed]||[0,99],out=[],plataY=S.mc.plata;
  if(w.length&&!I.tx){const c={};I.tx=a.map(([j,t])=>mrcNorm(j[0])+' '+(c[t]=c[t]||mrcNorm(S.teams[t].n)));}
  let o=null;if(q.or!=='nv')o=I.o[q.or]=I.o[q.or]||a.map((_,i)=>i).sort(q.or==='te'?(x,y)=>a[y][0][6]-a[x][0][6]||y-x:(x,y)=>a[y][0][4]-a[x][0][4]||x-y);
  // sin país elegido, primero los de tu país y después el resto
  for(const vuelta of q.p?[0]:[1,2])for(let n=0;n<a.length&&out.length<41;n++){const i=o?o[n]:n,[j,t]=a[i];
    if(q.pu&&j[2]!==q.pu)continue;const p=S.teams[t].p;if(vuelta===0?p!==q.p:(p===pais)!==(vuelta===1))continue;if(t===mio||(q.na&&j[3]!==q.na))continue;const e=S.year-j[4];if(e<e1||e>e2)continue;
    if(w.length&&!w.every(x=>I.tx[i].includes(x)))continue;const v=I.v[i]||(I.v[i]=valorJ(j,t));if(q.al&&v>plataY)continue;out.push([j,t,v]);}
  return out;
}
const MRC_PU={P:'ARQ',D:'DEF',M:'VOL',A:'DEL'};
function mrcLista(){
  const l=mrcBusca(),q=mrcQ(),V=mrcVentana();
  if(!l.length)return`<div class="mrc-nada"><p>${q.q?`No aparece nadie con “${esc(q.q)}”`:'No hay jugadores así'}${q.al?' que valga lo que tenés para fichar':''}.</p><button class="btn" data-act="mrcTodos">${q.q?'Buscarlo sin filtros':'Sacar los filtros'}</button></div>`;
  return`<div class="mf enc"><span></span><span>${V.ab?V.tx:'Jugador'}</span><span></span><span class="r">Edad</span><span class="r">Nivel</span><span class="r">Puede llegar</span><span class="r">Valor</span></div>${l.slice(0,40).map(([j,t,v])=>`<button class="mf" data-act="mrcVer" data-id="${t}" data-v="${esc(jk(j))}">${dot(t)}<span class="no">${esc(j[0])}<small>${esc(nombre(t))}</small></span><span class="suave">${MRC_PU[j[2]]}</span><span class="r suave">${edadJ(j)}</span><span class="r nv">${j[5]}</span><span class="r suave">${teTx(j,t,'hasta ')}</span><span class="r num">${plata(v)}</span></button>`).join('')}${l.length>40?'<p class="nota mrc-fin">Estos son los primeros 40. Escribí un nombre o usá los filtros para ver otros.</p>':''}`;
}
const mrcSel=(f,l,ops,cual)=>`<select data-ch="mrcF" data-f="${f}" aria-label="${l}" class="${cual&&!(f==='or'&&cual==='nv')?'si':''}">${ops.map(([k,t])=>`<option value="${k}"${k===cual?' selected':''}>${esc(t)}</option>`).join('')}</select>`;
function vMercado(){
  mrcEstado();if(ui.mrcO)return mrcJ(ui.mrcO)||(ui.mrcO.r&&ui.mrcO.r.t==='si')?vMrcOferta():(ui.mrcO=null,vMercado());if(ui.mrcV)return vMrcVender();
  const q=mrcQ(),V=mrcVentana(),I=mrcIdx(),pais=S.teams[S.mc.club].p,ps=[...new Set(ligas().map(l=>l.p))].filter(p=>p!=='INT'&&p!==pais).sort((a,b)=>ORDEN.indexOf(a)-ORDEN.indexOf(b)),mas=q.p||q.na||q.ed||q.or!=='nv';
  const na=I.na=I.na||[...I.a.reduce((m,[j])=>m.set(j[3],(m.get(j[3])||0)+1),new Map())].filter(([p,n])=>n>4&&(NACION[p]||PAISES[p])).map(([p])=>[p,NACION[p]||PAISES[p]]).sort((a,b)=>a[1].localeCompare(b[1]));
  const pn=p=>PAISES[p]||p;
  return`<div class="mrc-f"><label class="mrc-b">${ICO('<circle cx="11" cy="11" r="6"/><path d="M16 16l4 4"/>',18)}<input type="search" value="${esc(q.q)}" placeholder="Nombre o club" data-ch="mrcQ" aria-label="Buscar por nombre o club" autocomplete="off" enterkeyhint="search"></label>${mrcSel('pu','Puesto',[['','Todos los puestos'],...PUESTOS],q.pu)}<button class="chip" data-act="mrcAl" aria-pressed="${q.al}">Me alcanza la plata</button><button class="chip" data-act="mrcMas" aria-expanded="${q.mas}" aria-pressed="${!!mas}">Más filtros</button></div>
${q.mas?`<div class="mrc-f mrc-f2"><label>Juega en${mrcSel('p','País donde juega',[['',`Primero ${pn(pais)}`],[pais,`Solo ${pn(pais)}`],...ps.map(p=>[p,pn(p)])],q.p)}</label><label>Nació en${mrcSel('na','País de nacimiento',[['','Cualquier país'],...na.filter(x=>x[0]===pais),...na.filter(x=>x[0]!==pais)],q.na)}</label><label>Edad${mrcSel('ed','Edad',[['','Cualquiera'],['j','Hasta 21'],['m','De 22 a 28'],['g','29 o más']],q.ed)}</label><label>Primero${mrcSel('or','Orden',[['nv','Los mejores hoy'],['te','Los de más futuro'],['jo','Los más jóvenes']],q.or)}</label></div>`:''}
${V.ab?'':`<p class="mrc-av">${V.tx}</p>`}<div class="mrc-l" id="mrcL">${mrcLista()}</div>`;
}
/* --- hacer una oferta --- */
function vMrcOferta(){
  const O=ui.mrcO,R=O.r,ya=R&&R.t==='si',j=ya?R.j:mrcJ(O),T=S.teams[O.t],V=mrcVentana(),M=S.mc,nu=O.nu?' mrc-ap':'';O.nu=0;
  const izq=(t,tx)=>`<section class="mc-p mrc-j"><div class="mrc-q">${camiseta(t,j[1]||'',j[2]==='P',72)}<div><b>${esc(j[0])}</b><button class="mrc-c" data-act="equipo" data-id="${t}">${dot(t)}<span>${esc(nombre(t))}</span></button></div></div><div class="mrc-d"><div><b>${edadJ(j)}</b><span>años</span></div><div><b>${j[5]}</b><span>nivel</span></div><div><b>${teTx(j,t)}</b><span>puede llegar</span></div></div>${tx}</section>`;
  if(ya)return`<div class="mrc-of">${izq(M.club,`<p>${PUESTO[j[2]]}${NACION[j[3]]?', de '+esc(NACION[j[3]]):''}. Ahora tenés ${R.n} ${R.n===1?PUESTO[j[2]].toLowerCase():PUESTOS.find(p=>p[0]===j[2])[1].toLowerCase()}.</p>`)}<section class="mc-p mrc-r${nu}"><h2>Pase cerrado</h2><b class="mrc-g">${esc(apellidoJ(j[0],j[3]))} es de ${esc(nombre(M.club))}</b><p>Lo compraste en ${plata(O.m)}. Te quedan ${plata(M.plata)} para fichar.</p><div class="mrc-bs"><button class="btn" data-act="tab" data-v="mcEq">Ver el equipo</button><button class="btn prim" data-act="mrcVolver">Seguir buscando</button></div></section></div>`;
  const I=mrcInfo(O.t,j),pl=PUESTOS.find(p=>p[0]===j[2])[1].toLowerCase(),n=mcL().filter(x=>x[2]===j[2]).length,qd=3-I.it.n;
  const L=izq(O.t,`<p>${PUESTO[j[2]]}${NACION[j[3]]?', de '+esc(NACION[j[3]]):''}. ${n===1?`Tenés un solo ${PUESTO[j[2]].toLowerCase()}`:`Tenés ${n} ${pl}`} y él sería ${I.mio?`el ${I.mio+1}.º`:'el mejor'}.</p><p><span>¿Querrá venir?</span>${I.it.x?'Ya dijo que no':I.dice}.</p>`);
  const intentos=qd>0?`Te ${qd===1?'queda 1 oferta':`quedan ${qd} ofertas`} por él.`:'No podés hacer más ofertas por él en este mercado.';
  const caja=(h,g,p,b)=>`<div class="mrc-of">${L}<section class="mc-p mrc-r${nu}"><h2>${h}</h2><b class="mrc-g">${g}</b><p>${p}</p><div class="mrc-bs">${b}</div></section></div>`,otra=(t,c='btn prim')=>`<button class="${c}" data-act="mrcOtra">${t}</button>`,volver='<button class="btn" data-act="mrcVolver">Buscar a otro</button>',cl=esc(nombre(O.t));
  if(R&&R.t==='no')return caja(`Ofreciste ${plata(O.m)}`,`${cl} dijo que no`,`${R.tx}. ${intentos}`,volver+(qd>0?otra('Mejorar la oferta'):''));
  if(R&&R.t==='nj')return caja(`${cl} aceptó ${plata(O.m)}`,'Pero él no quiere venir',`Dice que no porque ${R.tx}. Podés volver a probar en el próximo mercado.`,volver);
  if(R&&R.t==='pide'){const al=R.m<=M.plata;return caja(`Ofreciste ${plata(O.m)}`,`${cl} pide ${plata(R.m)}`,(al?`Si lo pagás, te quedan ${plata(M.plata-R.m)}. `:`No te alcanza: te faltan ${plata(R.m-M.plata)}. `)+intentos,volver+(qd>0?otra('Ofrecer otra cosa','btn')+(al?`<button class="btn prim" data-act="mrcPagar">Pagar ${plata(R.m)}</button>`:''):''));}
  const cerr=!V.ab?V.tx.replace(' Mientras tanto podés mirar.',''):I.no2;
  if(cerr)return`<div class="mrc-of">${L}<section class="mc-p mrc-r"><h2>Vale ${plata(I.v)}</h2><b class="mrc-g">${!V.ab?'Mercado cerrado':'No se puede comprar'}</b><p>${cerr}</p></section></div>`;
  O.m=Math.min(O.m,mrcRed(I.max));const a=I.no/I.max*100,b=I.si/I.max*100,qu=M.plata-O.m;
  return`<div class="mrc-of">${L}<section class="mc-p mrc-o"><h2>Tu oferta a ${cl}</h2><div class="mrc-m"><button data-act="mrcPaso" data-v="-1" aria-label="Ofrecer menos">−</button><div class="mrc-cifra num" aria-live="polite">${plata(O.m)}</div><button data-act="mrcPaso" data-v="1" aria-label="Ofrecer más">+</button></div>
<div class="mrc-regla"><i style="width:${a}%"></i><i style="width:${b-a}%"></i><i style="width:${100-b}%"></i><u style="left:${Math.min(100,O.m/I.max*100)}%"></u><input type="range" min="0" max="1000" value="${Math.round(O.m/I.max*1000)}" data-ch="mrcR" aria-label="Monto de la oferta" aria-valuetext="${plata(O.m)}"><span style="left:${a/2}%">Dicen que no</span><span style="left:${(a+b)/2}%">Lo piensan</span><span style="left:${(100+b)/2}%">Aceptan</span></div>
<div class="mrc-pie"><p><span id="mrcQ">${mrcTeQuedan(qu)}</span><small>Vale ${plata(I.v)}. ${I.it.n?intentos:'Tenés hasta 3 ofertas.'}</small></p><button class="btn prim" data-act="mrcMandar" ${qu<0?'disabled':''}>Mandar la oferta</button></div></section></div>`;
}
/* --- responder --- */
const mrcSem=()=>{if(!ui.mrcR)return vMcSem();const h=vMrcResp();return h||(ui.mrcR=null,vMcSem());};
function vMrcResp(){
  const R=ui.mrcR,M=S.mc,r=R.r;
  if(r)return`<div class="mrc-of mrc-in"><section class="mc-p mrc-r mrc-ap"><h2>${r.t==='v'?'Pase cerrado':'No hubo acuerdo'}</h2><div class="mrc-q">${dot(r.de)}<b class="mrc-g">${r.t==='v'?`${esc(r.n)} se va a ${esc(nombre(r.de))}`:`${esc(nombre(r.de))} se bajó`}</b></div><p>${r.t==='v'?`Entraron ${plata(r.m)}. Tenés ${plata(M.plata)} para fichar.`:`No quisieron pagar ${plata(r.m)} por ${esc(r.n)}. Se queda con vos.`}</p><div class="mrc-bs">${r.t==='v'?`<button class="btn" data-act="mrcFinR">Volver a la semana</button><button class="btn prim" data-act="mrcReemp" data-v="${r.pu}">Buscar un reemplazo</button>`:'<button class="btn" data-act="mrcFinR">Volver a la semana</button>'}</div></section></div>`;
  const o=mrcOf().find(x=>x.k===R.k),j=o&&mcJ(o.k);if(!j)return'';
  const T=S.teams[o.t],Y=S.teams[M.club],v=valorJ(j,M.club),L=mcL(),li=X=>{const x=X.filter(q=>q[2]===j[2]).map(q=>q[5]).sort((a,b)=>b-a).slice(0,ONCE[j[2]]);return x.length?Math.round(x.reduce((a,b)=>a+b,0)/x.length):0;},a=li(L),b=li(L.filter(x=>x!==j)),q=mrcQuedan(M.club,j),X=mrcPedido(o,v),al=X<=mrcCaja(o.t)*1.6;
  const el=j[3]===T.p&&Y.p!==T.p?'Él quiere irse: vuelve a su país':contClub(T.p)==='E'&&contClub(Y.p)!=='E'?'Él quiere irse: siempre quiso jugar en Europa':T.lv>Y.lv+3?'Él quiere irse: es un club más grande':T.lv<Y.lv-3?'Él prefiere quedarse, pero acepta lo que decidas':'Él acepta lo que decidas';
  const li2={P:'arco',D:'defensa',M:'mediocampo',A:'ataque'}[j[2]],venta=`Venderlo en ${plata(o.m)}`;
  return`<div class="mrc-of mrc-in"><section class="mc-p"><div class="mrc-q mrc-qo">${dot(o.t)}<div><span>${esc(nombre(o.t))} ${o.c&&o.sube?'subió: por':'quiere a'} ${esc(j[0])} ${o.c&&o.sube?'ahora':'y'} ofrece</span><b class="num">${plata(o.m)}</b></div></div><div class="mc-f"><span>Vale ${plata(v)}</span><span class="suave">Esperan hasta que juegues la fecha ${o.v}</span></div><div class="mc-f"><span>${el}</span></div><div class="mc-f"><span>${b<a?`Tu ${li2} bajaría de ${a} a ${b}`:`Tu ${li2} casi no cambiaría`}</span></div></section>
<section class="mc-p mrc-re"><div class="mrc-q">${camiseta(M.club,j[1]||'',j[2]==='P',66)}<div><b>${esc(j[0])}</b><span>${PUESTO[j[2]]}, ${edadJ(j)} años, nivel ${j[5]}</span></div></div>${q?`<p class="nota">No lo podés vender: ${q==='arq'?'te quedaría un solo arquero':'te quedarían menos de 18 jugadores'}.</p><div><button class="btn" data-act="mrcR" data-v="no">No se vende</button></div>`:`<div>${o.c?`${o.sube?'':'<p class="nota">No quieren subir más. Lo tomás o lo dejás.</p>'}<button class="btn prim" data-act="mrcR" data-v="si">${venta}</button>`:`<button class="btn prim" data-act="mrcR" data-v="mas">Pedir ${plata(X)}</button><button class="btn" data-act="mrcR" data-v="si">${venta}</button>`}<button class="btn liso" data-act="mrcR" data-v="no">No se vende</button></div>`}</section></div>`;
}
/* --- ofrecer a los tuyos --- */
function vMrcVender(){
  const M=S.mc,V=mrcVentana(),of=mrcOf(),L=mcL().slice().sort((a,b)=>'PDMA'.indexOf(a[2])-'PDMA'.indexOf(b[2])||b[5]-a[5]);
  return`${V.ab?'':`<p class="mrc-av">${V.tx.replace('podés mirar','podés dejar listo a quién ofrecer')}</p>`}<div class="mrc-l"><div class="mf mv enc"><span></span><span>Tocá a uno para ofrecerlo</span><span></span><span class="r">Edad</span><span class="r">Nivel</span><span class="r">Valor</span><span class="r"></span></div>${L.map(j=>{const k=jk(j),o=of.find(x=>x.k===k),en=M.vt.includes(k),nu=j[11]===S.year,q=!nu&&mrcQuedan(M.club,j),s=o?`${esc(nombre(o.t))} ofrece ${plata(o.m)}`:nu?'Llegó este año':q?(q==='arq'?'Te quedaría un solo arquero':'Tu plantel quedaría corto'):en?(V.ab?'Todavía no preguntó nadie':'Se ofrece cuando abra el mercado'):M.on.includes(k)?'Titular':'Suplente';
    return`<button class="mf mv${en||o?' si':''}" data-act="${o?'mrcResp':'mrcVt'}" data-v="${esc(k)}" ${o?'':`aria-pressed="${en}"`} ${!o&&(nu||(q&&!en))?'disabled':''}><span class="d">${j[1]||''}</span><span class="no">${esc(j[0])}<small>${s}</small></span><span class="suave">${MRC_PU[j[2]]}</span><span class="r suave">${edadJ(j)}</span><span class="r nv">${j[5]}</span><span class="r num">${plata(valorJ(j,M.club))}</span><span class="r ac">${o?'Responder':nu||(q&&!en)?'':en?'En venta':'Ofrecer'}</span></button>`;}).join('')}</div>`;
}
function mrcVt(k){const M=S.mc,i=M.vt.indexOf(k);if(i>=0)M.vt.splice(i,1);else{M.vt.push(k);mrcOfrecidos(k);}guardar();}
/* --- los botones --- */
// en el mercado y al responder, arriba no va "Jugar": va Vender o Volver
function mrcTop(h){const r=ui.tab==='mcSem'&&ui.mrcR,m=ui.tab==='mcMerc';if(S.se.fin||!(r||m))return h;const ya=m?ui.mrcO&&ui.mrcO.r:r.r;return h.replace(/<div class="acciones">[\s\S]*?<\/div>/,ya?'':`<div class="acciones"><button class="btn" data-act="${m&&!ui.mrcO&&!ui.mrcV?'mrcVender':'mrcVolver'}">${m&&!ui.mrcO&&!ui.mrcV?'Vender':'Volver'}</button></div>`);}
function mrcVolver(){const y=ui.mrcO?ui.mrcY:0;if(ui.tab==='mcSem')ui.mrcR=null;else if(ui.mrcO)ui.mrcO=null;else ui.mrcV=false;render();scrollTo(0,y||0);}
function mrcAct(a,v,id){ // devuelve true si hay que volver a dibujar
  const q=mrcQ();
  switch(a){
    case'mrcVer':mrcAbrir(id,v);return true;
    case'mrcAl':q.al=!q.al;return true;
    case'mrcMas':q.mas=!q.mas;return true;
    case'mrcTodos':Object.assign(q,{pu:'',al:false,p:'',na:'',ed:''});return true;
    case'mrcVolver':mrcVolver();return false;
    case'mrcVender':ui.tab='mcMerc';ui.mrcO=null;ui.mrcV=true;scrollTo(0,0);return true;
    case'mrcVt':mrcVt(v);return true;
    case'mrcPaso':mrcPaso(+v);return false;
    case'mrcMandar':scrollTo(0,0);mrcMandar();return true;
    case'mrcPagar':scrollTo(0,0);mrcMandar(true);return true;
    case'mrcOtra':scrollTo(0,0);ui.mrcO.r=null;return true;
    case'mrcResp':ui.tab='mcSem';ui.mrcR={k:v};scrollTo(0,0);return true;
    case'mrcR':scrollTo(0,0);mrcResponder(v);return true;
    case'mrcFinR':ui.mrcR=null;return true;
    case'mrcReemp':Object.assign(q,{q:'',pu:v,al:true});ui.mrcR=ui.mrcO=null;ui.mrcV=false;ui.tab='mcMerc';scrollTo(0,0);return true;
  }
  return false;
}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-act=tab]');if(b){ui.mrcO=ui.mrcR=null;ui.mrcV=false;}},true);
let mrcT=0;
document.addEventListener('input',e=>{const k=e.target.dataset&&e.target.dataset.ch;
  if(k==='mrcQ'){mrcQ().q=e.target.value.slice(0,40);clearTimeout(mrcT);mrcT=setTimeout(()=>{const l=$('#mrcL');if(l)l.innerHTML=mrcLista();},90);}
  else if(k==='mrcR'&&ui.mrcO){const j=mrcJ(ui.mrcO);if(j)mrcMonto(e.target.value/1000*mrcInfo(ui.mrcO.t,j).max);}});
document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.dataset&&e.target.dataset.ch==='mrcQ')e.target.blur();});
