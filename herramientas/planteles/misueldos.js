/* ---------- los sueldos ----------
   Lo que paga un club se reparte según el nivel de cada uno (suRef). Con el que fichás se arregla aparte, después de arreglar con el club:
   S.mc.sl[clave] = [cuántas veces lo normal cobra, hasta qué año]; S.mc.pr[clave] = [cuota de la prima por año, hasta qué año, desde cuál]. El que ya estaba cobra lo normal. */
const SU_P=.65,SU_E=1.15,SU_CU=5; // qué parte de los sueldos es de los jugadores (el resto es el personal), cuánto pesa ser figura, en cuántas cuotas se paga una prima
const suV=(j,t)=>valorDe(j[5],j[5],27,S.teams[t]),suPe=(j,t)=>Math.pow(suV(j,t),SU_E),suSuma=t=>S.jug[t].reduce((s,j)=>s+suPe(j,t),0);
// lo que pagan en otro club, y lo que cobra ahí uno de ellos. A los pibes todavía no les llegó el contrato grande
const suClub=t=>(.5*valorJug(t)+2e5)*ecSue(t)*SU_P;
const suCobra=(t,j)=>{const e=edadJ(j);return suClub(t)*suPe(j,t)/suSuma(t)*(e<=19?.45:e===20?.6:e===21?.75:e===22?.9:1);};
// en tu club: cuánto es lo normal para él, contando que el plantel pasa a valer más
function suRef(j){const c=S.mc.club,q=ecNivelV(c),v=suV(j,c),w=suPe(j,c),A=ecAnual();return A.base*Math.pow((q+v)/q,.75)*w/(suSuma(c)+w);}
// cuánto más (o menos) que lo normal pagás en total, por lo que arreglaste con cada uno
function suVeces(){const sl=S.mc.sl;if(!sl)return 1;let a=0,b=0;const c=S.mc.club;for(const j of S.jug[c]){const w=suPe(j,c),x=sl[jk(j)];b+=w;a+=w*(x&&x[1]>=S.year?x[0]:1);}return b?a/b:1;}
const suPrimas=()=>Object.values(S.mc.pr||{}).reduce((s,x)=>s+(x[1]>=S.year&&x[2]<=S.year?x[0]:0),0);
// los que ya no están no cobran más
function suLimpia(){const M=S.mc;for(const o of[M.sl,M.pr])if(o)for(const k in o)if(o[k][1]<S.year||!mcJ(k)&&!(M.pre||[]).some(x=>x.k===k))delete o[k];}
/* cuánto pide: el que viene en alza, más de lo que gana; el que baja o ya está grande acepta menos. piso: por menos que eso ni lo piensa */
function suPide(t,j,li){
  const e=edadJ(j),c=suCobra(t,j),m=suRef(j),L=(j[10]||[]).filter(r=>r[0]<S.year).slice(-2),cae=L.length&&Math.max(...L.map(r=>r[4]))-j[5]>=2,sube=e<=25&&(j[6]-j[5]>=4||L.length&&j[5]-L[0][4]>=3),lu=mrcLugar(S.jug[t],j)>0;
  const fx=Math.max(0,Math.min(1,(e>=35?.9:e>=33?.7:e>=31?.4:e===30?.2:0)+(cae?.3:0)+(lu&&!sube?.2:0)-(sube?.2:0)));
  let p=c>m?m*Math.pow(c/m,.6-.45*fx):Math.max(c*(1.15-.25*fx),m*(1-.25*fx));p*=(sube?1.1:1)*(li?1.25:1)*(.95+hash(jk(j)+S.year)%11/100);
  p=mrcRed(p);return{p,c,m,fx,piso:p*(.92-.27*fx),
    tx:fx>=.6?(e>=33?'A su edad ya no pide como antes. Con él se puede hablar':'No viene en su mejor momento. Con él se puede hablar'):li?'Llega libre, así que la plata la quiere para él':sube?'Viene creciendo y lo sabe':c>m*1.15?'Resigna plata para venir, pero hasta ahí':p>=c*1.1?'Quiere ganar más que ahora':'Pide parecido a lo que gana'};
}
const suEs=()=>!!(ui.mrcO&&ui.mrcO.r&&ui.mrcO.r.t==='habla');
// lo que dice él según lo que le ofrecés
function suDice(O,j){const g=O.s/O.pi,p=mrcQuiere(O.t,j,mrcCtx()).p;if(!p||O.s<O.piso)return 0;return g>=1?Math.min(.97,p+(O.r.lib?.08:0)+Math.min(.25,.32*Math.log2(g))):p*(.3+.7*(O.s-O.piso)/Math.max(1,O.pi-O.piso));}
function suAbre(O,j,m,li){
  const x=suPide(O.t,j,li);O.m=m;O.pi=x.p;O.s=x.p;O.piso=x.piso;O.dc=x;O.va=2;O.nu=1;O.r={t:'habla',lib:li};
}
function suCierra(){
  const O=ui.mrcO,j=mrcJ(O),M=S.mc;if(!suEs()||!j||!(O.r.lib?ctMitad():mrcVentana().ab)||O.m>M.plata)return;
  const p=suDice(O,j),q=mrcQuiere(O.t,j,mrcCtx()),r=mrcEstado(),k=O.k,kk=mrcVentana().id+'|'+O.t+'|'+k,it=r.int[kk]=r.int[kk]||{n:0},ve=O.s/suRef(j);O.nu=1;
  if(Math.random()<p){
    (M.sl=M.sl||{})[k]=[Math.round(ve*100)/100,S.year+3+(O.r.lib?1:0)];
    if(O.r.lib){(M.pre=M.pre||[]).push({k,t:O.t});(M.pr=M.pr||{})[k]=[O.m,S.year+SU_CU-1,S.year+1];canPlata('compras',-O.m,'Prima de '+j[0]);O.r={t:'lib'};}
    else{O.r={t:'si',de:O.t,j:j.slice(),n:mcL().filter(x=>x[2]===j[2]).length+1};mrcMover(j,O.t,M.club,O.m);O.r.j[1]=j[1];}
    guardar();return;
  }
  // por plata se vuelve a hablar; si lo que no le gusta es el club, no
  if(O.s<O.pi&&O.va>0){O.va--;O.r.no=O.s<O.piso?'Por esa plata ni lo piensa':'Le parece poco';const p0=O.pi;if(O.s>=O.piso)O.pi=Math.min(p0,Math.max(O.s+mrcPasoDe(O.s),mrcRed(O.pi-(O.pi-O.s)*.4)));O.r.ig=O.pi===p0;guardar();return;}
  it.n=3;it.x=1;O.r={t:'nj',lib:O.r.lib,tx:O.s<O.pi?'quería cobrar más':mrcMin(q.con[0]||'Prefiere quedarse')};guardar();
}
const suTope=O=>O.pi*1.7,suR=O=>({P:suTope(O),pos:m=>m/suTope(O),m:x=>x*suTope(O)});
const suPlantel=(O,j)=>{const A=ecAnual(),c=S.mc.club,q=ecNivelV(c);return-A.sueldos+A.base*suVeces()*(Math.pow((q+suV(j,c))/q,.75)-1)+(O.s-suRef(j))+(O.r.lib?O.m:0);};
function suPie(O,j){const f=O.m-S.mc.plata,c=fpHay()?fpCuenta(O.r.lib?0:O.m,suV(j,S.mc.club),O.s-suRef(j)+(O.r.lib?O.m:0)):null;
  return f>0?`<span class="bj">No te alcanza: te faltan <b>${ctPl(f)}</b></span>`:`Pagarías <b>${ctPl(suPlantel(O,j))}</b> por año en jugadores`+(c&&c.p>FP_TOPE?`<span class="fp-of">Tu plantel pasaría a costar el ${fpPc(Math.max(FP_TOPE+1,c.p))}. El límite es ${FP_TOPE} %</span>`:'');}
const suBarra=(O,j)=>{const p=suDice(O,j);return`<div class="m2-r"><p><span>Él <b>${p?(p>=.8?'acepta contento':p>=.5?'aceptaría':p>=.25?'lo duda':'no se convence'):'dice que no'}</b></span><em class="num">${mrcPc(p)}</em></p><i><u style="width:${p*100}%"></u></i></div>`;};
function suVista(O,j,L,nu){
  const G=suR(O),x=G.pos(O.s)*100,a=G.pos(O.piso)*100,b=G.pos(O.pi)*100,ap=esc(apellidoJ(j[0],j[3])),X=O.dc;
  const dice=O.r.no?`${O.r.no}. ${O.va?'':'Es la última. '}${O.r.ig?'No baja de':'Ahora pide'} <b>${ctPl(O.pi)}</b>.`:`Pide <b>${ctPl(O.pi)}</b> por año. ${X.tx}.`;
  return`<div class="mrc-of">${L}<section class="mc-p mrc-o m2-o su-o${nu}"><h2>${O.r.lib?`Hablás con ${ap}`:`El club aceptó, falta ${ap}`}</h2><span class="m2-v">Hoy cobra ${ctPl(mrcRed(X.c))}</span><p class="su-p">${dice}</p>
<div class="mrc-m"><button data-act="mrcPaso" data-v="-1" aria-label="Ofrecer menos">−</button><div class="mrc-cifra num" aria-live="polite">${plata(O.s)}</div><button data-act="mrcPaso" data-v="1" aria-label="Ofrecer más"${O.s>=G.P?' disabled':''}>+</button></div>
<div class="m2-g"><div><i style="left:0;width:${a}%"></i><i style="left:${a}%;width:${b-a}%"></i><i style="left:${b}%;right:0"></i></div><u style="--x:${x/100}"></u><input type="range" min="0" max="1000" value="${Math.round(x*10)}" data-ch="mrcR" aria-label="Sueldo por año" aria-valuetext="${plata(O.s)}"></div>
<div class="m2-rs su-r">${suBarra(O,j)}</div>
<div class="mrc-pie"><p><span id="mrcQ">${suPie(O,j)}</span></p><button class="btn prim" data-act="suCierra"${O.m>S.mc.plata?' disabled':''}>Cerrar con él</button></div></section></div>`;
}
function suMonto(m){
  const O=ui.mrcO,j=mrcJ(O);if(!j||!$('.su-o'))return;const G=suR(O),p=mrcPasoDe(m);O.s=Math.max(1e3,Math.min(G.P,Math.round(m/p)*p));const x=G.pos(O.s);
  $('.mrc-cifra').textContent=plata(O.s);$('.m2-g u').style.setProperty('--x',x);const g=$('.m2-g input');g.value=Math.round(x*1000);g.setAttribute('aria-valuetext',plata(O.s));
  const n=$('.su-r'),V=document.createElement('div');V.innerHTML=suBarra(O,j);n.querySelector('p').innerHTML=V.querySelector('p').innerHTML;n.querySelector('u').style.width=V.querySelector('u').style.width;
  $('#mrcQ').innerHTML=suPie(O,j);$('.mrc-m button:first-child').disabled=O.s<=1e3;$('.mrc-m button:last-child').disabled=O.s>=G.P;
}
