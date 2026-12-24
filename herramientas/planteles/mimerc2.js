/* ---------- el mercado de Mi club, segunda vuelta ----------
   Reemplaza en mimercado.js al buscador, a lo que dice cada jugador y a la pantalla de la oferta (los cambios los hace parche_merc2.py).
   Filtros (ui.mq): l es la división ('mia' sigue a tu club aunque ascienda, o el id de una liga) y vi, solo los que quieren venir.
   mrcQuiere(t,j,c,g): si el jugador vendría. g es cuántas veces lo que vale le ofrecés. Solo lo usa tu club: los demás compran en mercadoJugadores. */
const MRC_LU=[1,1,2,1,0,0,0,1,1,1]; // cuántos juegan de cada puesto; los del medio se cuentan juntos
// el lugar que tiene (o tendría) en un plantel: 0 titular, 1 suplente, 2 casi no juega
function mrcLugar(L,j,igual){
  const c=puDe(j)[0],p=j[2],O=ONCE[p];let n=0,m=0;for(const x of L)if(x!==j&&x[2]===p&&(x[5]>j[5]||igual&&x[5]===j[5])){n++;if(puDe(x)[0]===c)m++;}
  return(p==='P'||p==='M'?n<O:m<MRC_LU[c]||n<O-2)?0:n<O*2?1:2;
}
function mrcCtx(){ // lo que no cambia de un jugador a otro
  const I=mrcIdx(),M=S.mc,Y=S.teams[M.club],k=[M.club,S.se.fecha,mcL().length,Y.lv].join('|');if(I.c&&I.c.k===k)return I.c;
  const ti={};for(const l of ligas())for(const t of l.teams)ti[t]=l.tier||1;return I.c={k,Y,L:mcL(),ti,mi:ti[M.club]||1,w:new Map()};
}
// cuánto le pesa bajar: mucho a un titular en buena edad, casi nada a un suplente de 34
const MRC_PT=[[30,1],[32,.86],[34,.66],[36,.5],[39,.38]],MRC_PS=[[24,.85],[29,.72],[31,.52],[33,.28],[34,.12],[38,.06]];
const mrcCurva=(P,x)=>{if(x<=P[0][0])return P[0][1];for(let i=1;i<P.length;i++)if(x<=P[i][0]){const[a,b]=P[i-1],[c,d]=P[i];return b+(d-b)*(x-a)/(c-a);}return P[P.length-1][1];};
function mrcQuiere(t,j,c,g=1){
  const T=S.teams[t],Y=c.Y,L=S.jug[t],e=edadJ(j),d=Y.lv-T.lv,ex=j[5]-Y.lv,F=[];if(ex>26)return{p:0,fav:[],con:['Apunta más alto'],lu:0};
  const lu=mrcLugar(L,j),mi=mrcLugar(c.L,j,1),b=Math.min(1.6,c.mi-(c.ti[t]||1)),pe=lu?mrcCurva(MRC_PS,e)*(lu>1?.75:1):mrcCurva(MRC_PT,e),baja=b>0||d<=-1.5;
  // los minutos
  F.push(mi===0?[lu?.26:.16,'Acá sería titular']:mi===1?[lu?0:-.05,'Pelearía el puesto']:[lu?-.16:-.18,'Acá jugaría poco']);
  if(lu>1)F.push([.06,'Casi no juega en su club']);
  if(lu&&(e>30||e<23))F.push([e>33?.17:e>32?.1:e>30?.05:mi?0:.04,'Busca minutos']);
  // adónde va
  if(b>0)F.push([-.42*b*pe,'Baja de división']);else if(b<0)F.push([.08,'Sube de división']);
  if(d>=1.5)F.push([Math.min(.3,d*.035),'Sube de nivel']);else if(d<=-1.5)F.push([Math.max(-.75,d*.045)*pe,'Baja de nivel']);
  if(ex>8)F.push([-Math.min(.5,.1+(ex-8)*.022)*Math.max(pe,.5),'Apunta más alto']);
  if(baja&&!lu&&L.filter(x=>x[5]>j[5]).length<2)F.push([-.15,'Es figura en su club']);
  if(j[3]===Y.p&&T.p!==Y.p)F.push([(e>=30?.38:.2)*(b>0&&!lu?.5:1),'Vuelve a su país']);else if(contClub(T.p)!==contClub(Y.p))F.push([(contClub(T.p)==='E'&&e<30?-.28:-.14)*(lu?.7:1),'Cambia de continente']);
  if(clasicoNombre(t,S.mc.club))F.push([-.35,'Juega en el rival de siempre']);if(S.se.fecha>0&&j[11]===S.year)F.push([-.35,'Recién llegó a su club']);
  if(e<=22&&d<0&&!lu)F.push([-.08,'Quiere un club más grande']);
  // una prima ayuda, pero tiene techo
  if(g>1.04)F.push([Math.min(.18,.1*Math.log2(g)),'Cobraría más']);
  const s=F.reduce((a,x)=>a+x[0],.6),o=F.slice().sort((x,y)=>y[0]-x[0]);
  return{p:s<=0?0:Math.max(.03,Math.min(.96,s)),fav:o.filter(x=>x[0]>.03).map(x=>x[1]),con:o.reverse().filter(x=>x[0]<-.04).map(x=>x[1]),lu};
}
const MRC_VI=.5; // desde acá cuenta como que quiere venir
const mrcVa=p=>p>=.8?'Quiere venir':p>=MRC_VI?'Vendría':p>=.25?'Lo duda':p>0?'No se convence':'No vendría';
const mrcMot=q=>{const l=q.p>=MRC_VI?q.fav:q.con;return l[0]||q.con[0]||'';};
const mrcMin=s=>s?s[0].toLowerCase()+s.slice(1):'';
/* --- qué dice el club y qué dice el jugador --- */
function mrcInfo(t,j){
  const T=S.teams[t],Y=S.teams[S.mc.club],L=S.jug[t],k=jk(j),e=edadJ(j),v=valorJ(j,t),r=mrcEstado(),it=mrcInt(t,k),pos=L.filter(x=>x[2]===j[2]&&x[5]>j[5]).length,O=ONCE[j[2]],fig=L.filter(x=>x[5]>j[5]).length<2,cla=!!clasicoNombre(t,S.mc.club);
  let f=1+(fig?.22:0)+(pos<O?.14:pos>=O*2?-.2:0)+Math.max(-.2,Math.min(.28,(j[5]-T.lv)*.03))+(e<=23&&j[6]-j[5]>=6?.12:0)-(e>=32?.25:e>=30?.1:0)+(L.length<=20?.15:0)+(cla?.35:0)+(T.lv>Y.lv+8?.08:0);
  f*=.95+(hash(t+k+S.year)%11)/100;let no=v*f*.76,si=v*f*1.14;if(it.pide)si=Math.min(si,it.pide);if(no>=si)no=si*.9;
  const c=mrcCtx(),q=m=>mrcQuiere(t,j,c,m/v),q1=q(v),M=c.L,mio=M.filter(x=>x[2]===j[2]&&x[5]>=j[5]).length,w=mrcQuedan(t,j);
  const no2=fpNo()?fpNoTx():r.fue[k]?'Se fue de tu club este año. Podés volver a buscarlo el año que viene.':mcJ(k)?`Ya tenés un ${esc(j[0])} de la misma edad.`:w==='jug'?`${esc(nombre(t))} no lo vende: se quedaría con muy pocos jugadores.`:w==='arq'?`${esc(nombre(t))} no lo vende: se quedaría sin arqueros.`:M.length>=30?'Tu plantel está completo: tenés 30 jugadores. Vendé a uno para hacerle lugar.':it.n>=3?(it.x?'No quiere venir. Probá en el próximo mercado.':'Ya hiciste 3 ofertas por él. Probá en el próximo mercado.'):'';
  return{v,no,si,it,no2,mio,q,p:q1.p,dice:mrcVa(q1.p)+': '+mrcMin(mrcMot(q1)),porque:fig?'es una de sus figuras':e<=23&&j[6]-j[5]>=6?'le ven mucho futuro':pos<O?'es titular':'',
    club:m=>m>=si?1:m>no?Math.max(.02,Math.pow((m-no)/(si-no),2)*.7):0};
}
/* --- el monto: cualquiera, hasta donde alcance la plata --- */
const mrcTope=()=>{const x=S.mc.plata,p=mrcPasoDe(x);return Math.floor(x/p)*p;};
const mrcCabe=m=>Math.max(1e3,Math.min(mrcTope(),mrcRed(m)));
// la regla: los primeros dos tercios van parejos hasta un poco más de lo que piden; el resto se estira hasta toda tu plata
function mrcRegla(I){
  const A=Math.max(I.si*1.35,I.v*1.5),P=mrcTope(),k=P>A*1.15?.68:1;
  return{P,pos:m=>m<=A?m/A*k:k<1?k+(1-k)*Math.log(m/A)/Math.log(P/A):1,m:x=>x<=k?x/k*A:A*Math.pow(P/A,(x-k)/(1-k))};
}
function mrcAbrir(t,k){const j=S.jug[t]&&S.jug[t].find(x=>jk(x)===k);if(!j)return;const I=mrcInfo(t,j);ui.mrcY=((document.getElementById('rueda')||{}).scrollTop||scrollY);ui.mrcO={t,k,m:mrcCabe(I.it.pide||I.v),r:null};scrollTo(0,0);}
function mrcMandar(pagar){
  const O=ui.mrcO,j=mrcJ(O),M=S.mc;if(!j||!mrcVentana().ab)return;const I=mrcInfo(O.t,j),m=pagar?I.it.pide:O.m;if(I.no2||m>M.plata)return;O.m=m;
  const r=mrcEstado(),q=mrcVentana().id+'|'+O.t+'|'+O.k,it=r.int[q]=r.int[q]||{n:0};it.n++;O.nu=1;
  const x=(m-I.no)/(I.si-I.no),z=Math.random(),Q=I.q(m);
  if(m>=I.si||(x>0&&z<x*x*.7)){
    if(Math.random()<Q.p){O.r={t:'si',de:O.t,j:j.slice(),n:mcL().filter(x=>x[2]===j[2]).length+1};mrcMover(j,O.t,M.club,m);O.r.j[1]=j[1];return;}
    it.n=3;it.x=1;O.r={t:'nj',tx:mrcMin(Q.con[0]||'Prefiere quedarse')};}
  else if(x>0&&z<.88){it.pide=Math.max(mrcRed(m)+mrcPasoDe(m),mrcRed(I.si*(.9+Math.random()*.1)));O.r={t:'pide',m:it.pide};}
  else O.r={t:'no',tx:x>0?'Lo pensaron y no los convenció':'Les pareció poco'+(I.porque?': '+I.porque:'')};
  guardar();
}
const mrcPc=p=>Math.round(p*100)+' %';
const mrcDicen=(I,m)=>{const c=I.club(m),q=I.q(m).p,f=(a,b,p)=>`<div class="m2-r"><p><span>${a} <b>${b}</b></span><em class="num">${mrcPc(p)}</em></p><i><u style="width:${p*100}%"></u></i></div>`;return f('El club',c===1?'lo vende':c>0?'lo piensa':'dice que no',c)+f('Él',mrcMin(mrcVa(q)),q);};
const mrcMotivos=q=>[...q.fav.slice(0,q.p>=MRC_VI||!q.con.length?2:1).map(x=>['mas',x]),...q.con.slice(0,q.p>=MRC_VI&&q.fav.length?1:2).map(x=>['men',x])].slice(0,3).map(([k,x])=>`<li class="${k}">${x}</li>`).join('');
// mueve la oferta sin volver a dibujar la pantalla
function mrcMonto(m){
  const O=ui.mrcO,j=mrcJ(O);if(!j||!$('.m2-g'))return;const I=mrcInfo(O.t,j),R=mrcRegla(I),q=S.mc.plata-(O.m=mrcCabe(m)),x=R.pos(O.m)*100;
  $('.mrc-cifra').textContent=plata(O.m);$('.m2-g u').style.setProperty('--x',x/100);const g=$('.m2-g input');g.value=Math.round(x*10);g.setAttribute('aria-valuetext',plata(O.m));
  const N=[...$('.m2-rs').children],V=document.createElement('div');V.innerHTML=mrcDicen(I,O.m);[...V.children].forEach((n,i)=>{N[i].querySelector('p').innerHTML=n.querySelector('p').innerHTML;N[i].querySelector('u').style.width=n.querySelector('u').style.width;});
  $('.m2-mo').innerHTML=mrcMotivos(I.q(O.m));$('#mrcQ').innerHTML=mrcTeQuedan(q);$('[data-act=mrcMandar]').disabled=q<0;$('.mrc-m button:first-child').disabled=O.m<=1e3;$('.mrc-m button:last-child').disabled=O.m>=R.P;
}
function mrcPaso(d){const O=ui.mrcO;mrcMonto(O.m+d*mrcPasoDe(d<0?O.m-1:O.m));}
function vMrcOferta(){
  const O=ui.mrcO,R=O.r,ya=R&&R.t==='si',j=ya?R.j:mrcJ(O),V=mrcVentana(),M=S.mc,nu=O.nu?' mrc-ap':'';O.nu=0;
  const izq=(t,tx)=>`<section class="mc-p mrc-j"><div class="mrc-q">${camiseta(t,j[1]||'',j[2]==='P',72)}<div><b>${esc(j[0])}</b><button class="mrc-c" data-act="equipo" data-id="${t}">${dot(t)}<span>${esc(nombre(t))}</span></button></div></div><div class="mrc-d"><div><b>${edadJ(j)}</b><span>años</span></div><div><b>${j[5]}</b><span>nivel</span></div><div><b>${teTx(j,t)}</b><span>puede llegar</span></div></div>${tx}</section>`,de=`${puTx(j)}${NACION[j[3]]?', de '+esc(NACION[j[3]]):''}.`;
  if(ya)return`<div class="mrc-of">${izq(M.club,`<p>${de} Ahora tenés ${R.n} ${R.n===1?PUESTO[j[2]].toLowerCase():PUESTOS.find(p=>p[0]===j[2])[1].toLowerCase()}.</p>`)}<section class="mc-p mrc-r${nu}"><h2>Pase cerrado</h2><b class="mrc-g">${esc(apellidoJ(j[0],j[3]))} es de ${esc(nombre(M.club))}</b><p>Lo compraste en ${plata(O.m)}. Te quedan ${plata(M.plata)} para fichar.</p><div class="mrc-bs"><button class="btn" data-act="tab" data-v="mcEq">Ver el equipo</button><button class="btn prim" data-act="mrcVolver">Seguir buscando</button></div></section></div>`;
  const I=mrcInfo(O.t,j),pl=PUESTOS.find(p=>p[0]===j[2])[1].toLowerCase(),n=mcL().filter(x=>x[2]===j[2]).length,qd=3-I.it.n;if(!R)O.m=mrcCabe(O.m);
  const L=izq(O.t,`<p>${de} ${n===1?`Tenés un solo ${PUESTO[j[2]].toLowerCase()}`:`Tenés ${n} ${pl}`} y él sería ${I.mio?`el ${I.mio+1}.º`:'el mejor'}.</p>${I.it.x?'<ul class="m2-mo"><li class="men">Ya dijo que no</li></ul>':`<ul class="m2-mo">${mrcMotivos(I.q(O.m))}</ul>`}`);
  const intentos=qd>0?`Te ${qd===1?'queda 1 oferta':`quedan ${qd} ofertas`} por él.`:'No podés hacer más ofertas por él en este mercado.';
  const caja=(h,g,p,b)=>`<div class="mrc-of">${L}<section class="mc-p mrc-r${nu}"><h2>${h}</h2><b class="mrc-g">${g}</b><p>${p}</p><div class="mrc-bs">${b}</div></section></div>`,otra=(t,c='btn prim')=>`<button class="${c}" data-act="mrcOtra">${t}</button>`,volver='<button class="btn" data-act="mrcVolver">Buscar a otro</button>',cl=esc(nombre(O.t));
  if(R&&R.t==='no')return caja(`Ofreciste ${plata(O.m)}`,`${cl} dijo que no`,`${R.tx}. ${intentos}`,tiOferta()+volver+(qd>0?otra('Mejorar la oferta'):''));
  if(R&&R.t==='nj')return caja(`${cl} aceptó ${plata(O.m)}`,'Pero él no quiere venir',`Lo que no lo convence: ${R.tx}. Podés volver a probar en el próximo mercado.`,tiOferta()+volver);
  if(R&&R.t==='pide'){const al=R.m<=M.plata;return caja(`Ofreciste ${plata(O.m)}`,`${cl} pide ${plata(R.m)}`,(al?`Si lo pagás, te quedan ${plata(M.plata-R.m)}. `:`No te alcanza: te faltan ${plata(R.m-M.plata)}. `)+intentos,volver+(qd>0?otra('Ofrecer otra cosa','btn')+(al?`<button class="btn prim" data-act="mrcPagar">Pagar ${plata(R.m)}</button>`:''):''));}
  const cerr=!V.ab?V.tx.replace(' Mientras tanto podés mirar.',''):I.no2;
  if(cerr)return`<div class="mrc-of">${L}<section class="mc-p mrc-r"><h2>Vale ${plata(I.v)}</h2><b class="mrc-g">${!V.ab?'Mercado cerrado':'No se puede comprar'}</b><p>${cerr}</p>${tiOferta()}</section></div>`;
  const G=mrcRegla(I),a=G.pos(I.no)*100,b=G.pos(I.si)*100,x=G.pos(O.m)*100,qu=M.plata-O.m,nada=G.pos(G.P)*100;
  return`<div class="mrc-of">${L}<section class="mc-p mrc-o m2-o"><h2>Tu oferta a ${cl}</h2><span class="m2-v">Vale ${plata(I.v)}</span><div class="mrc-m"><button data-act="mrcPaso" data-v="-1" aria-label="Ofrecer menos"${O.m<=1e3?' disabled':''}>−</button><div class="mrc-cifra num" aria-live="polite">${plata(O.m)}</div><button data-act="mrcPaso" data-v="1" aria-label="Ofrecer más"${O.m>=G.P?' disabled':''}>+</button></div>
<div class="m2-g"><div><i style="left:0;width:${a}%"></i><i style="left:${a}%;width:${b-a}%"></i><i style="left:${b}%;right:0"></i>${nada<99?`<s style="left:${Math.max(0,nada)}%"></s>`:''}</div><u style="--x:${x/100}"></u><input type="range" min="0" max="1000" value="${Math.round(x*10)}" data-ch="mrcR" aria-label="Monto de la oferta" aria-valuetext="${plata(O.m)}"></div>
<div class="m2-rs">${mrcDicen(I,O.m)}</div>
<div class="mrc-pie"><p><span id="mrcQ">${mrcTeQuedan(qu)}</span><small>${I.it.n?intentos:'Tenés hasta 3 ofertas.'}</small></p><button class="btn prim" data-act="mrcMandar" ${qu<0?'disabled':''}>Mandar la oferta</button></div></section></div>`;
}
/* --- el buscador --- */
const mrcQ=()=>ui.mq=ui.mq||{q:'',pu:'',al:true,p:'',l:'',vi:false,na:'',ed:'',or:'nv',mas:false};
// la división elegida. Si ya no existe (abriste otra partida), se olvida
function mrcLg(){const q=mrcQ();if(!q.l)return null;const l=q.l==='mia'?mcLiga():ligas().find(l=>l.id===q.l);if(!l)q.l='';return l||null;}
function mrcFiltra(f,v){
  const q=mrcQ();if(f==='al')q.al=!!v;else if(f==='l'){const l=v&&ligas().find(l=>l.id===v),m=mcLiga();if(!l&&q.l)q.p=(mrcLg()||{}).p||'';q.l=l?(m&&m.id===v?'mia':v):'';}else{q[f]=v;if(f==='p')q.l='';}
  mrcPinta();
}
function mrcPinta(){const a=$('#mrcF'),b=$('#mrcL');if(!a||!b)return render();a.outerHTML=mrcFila();b.innerHTML=mrcLista();}
function mrcBusca(){
  const I=mrcIdx(),q=mrcQ(),a=I.a,mio=S.mc.club,pais=S.teams[mio].p,w=mrcNorm(q.q).split(/\s+/).filter(Boolean),[e1,e2]={j:[0,21],m:[22,28],g:[29,99]}[q.ed]||[0,99],out=[],plataY=S.mc.plata,l=mrcLg(),D=l&&new Set(l.teams),c=q.vi&&mrcCtx();
  if(w.length&&!I.tx){const c={};I.tx=a.map(([j,t])=>mrcNorm(j[0])+' '+(c[t]=c[t]||mrcNorm(S.teams[t].n)));}
  let o=null;if(q.or!=='nv')o=I.o[q.or]=I.o[q.or]||a.map((_,i)=>i).sort(q.or==='te'?(x,y)=>a[y][0][6]-a[x][0][6]||y-x:(x,y)=>a[y][0][4]-a[x][0][4]||x-y);
  // sin país ni división, primero los de tu país y después el resto
  for(const vuelta of D||q.p?[0]:[1,2])for(let n=0;n<a.length&&out.length<41;n++){const i=o?o[n]:n,[j,t]=a[i];
    if(q.pu&&(q.pu.length>1?!puDe(j).includes(q.pu[1]):j[2]!==q.pu))continue;const p=S.teams[t].p;if(D?!D.has(t):vuelta===0?p!==q.p:(p===pais)!==(vuelta===1))continue;if(t===mio||(q.na&&j[3]!==q.na))continue;const e=S.year-j[4];if(e<e1||e>e2)continue;
    if(w.length&&!w.every(x=>I.tx[i].includes(x)))continue;const v=I.v[i]||(I.v[i]=valorJ(j,t));if(q.al&&v>plataY)continue;
    if(c){let x=c.w.get(i);if(x==null)c.w.set(i,x=mrcQuiere(t,j,c).p);if(x<MRC_VI||mrcInt(t,jk(j)).x)continue;}out.push([j,t,v]);}
  return out;
}
function mrcFila(){
  const q=mrcQ(),l=mcLiga(),mas=!q.al||q.na||q.ed||q.or!=='nv'||q.p&&q.l!=='mia'||q.l&&q.l!=='mia',ch=(a,t,on,x='')=>`<button class="chip" data-act="${a}" aria-pressed="${!!on}"${x}>${t}</button>`;
  return`<div class="mrc-f m2-f" id="mrcF"><label class="mrc-b">${ICO('<circle cx="11" cy="11" r="6"/><path d="M16 16l4 4"/>',18)}<input type="search" value="${esc(q.q)}" placeholder="Nombre o club" data-ch="mrcQ" aria-label="Buscar por nombre o club" autocomplete="off" enterkeyhint="search"></label>${mrcSel('pu','Puesto',[['','Puesto'],...PUESTOS].flatMap(o=>[o,...PUS.map((x,c)=>['='+c,q.pu==='='+c?x[0]:'\u2003'+x[0]+'\u2002'+x[1]]).filter((x,c)=>o[0]&&PU_L(c)===o[0]&&c)]),q.pu)}${l?ch('mrcMia','Mi división',q.l==='mia'):''}${ch('mrcVi','Quieren venir',q.vi)}${ch('mrcMas',q.mas?'Listo':'Más filtros',mas,` aria-expanded="${q.mas}"`)}</div>`;
}
// los demás filtros: a la derecha, en el lugar de la ficha, así la lista no se corre
function mrcPanel(){
  const q=mrcQ(),I=mrcIdx(),pais=S.teams[S.mc.club].p,g=mrcLg(),p=g?g.p:q.p,Ls=ligas().filter(l=>l.p===(p||pais)&&l.p!=='INT'),pn=p=>PAISES[p]||p,ps=[...new Set(ligas().map(l=>l.p))].filter(p=>p!=='INT'&&p!==pais).sort((a,b)=>ORDEN.indexOf(a)-ORDEN.indexOf(b));
  const na=I.na=I.na||[...I.a.reduce((m,[j])=>m.set(j[3],(m.get(j[3])||0)+1),new Map())].filter(([p,n])=>n>4&&(NACION[p]||PAISES[p])).map(([p])=>[p,NACION[p]||PAISES[p]]).sort((a,b)=>a[1].localeCompare(b[1]));
  const c=(t,x,k='')=>`<label${k}><span>${t}</span>${x}</label>`;
  return`<section class="mc-p m2-p"><h2>Filtros</h2><div>${c('Juega en',mrcSel('p','País donde juega',[['','Cualquier país'],[pais,pn(pais)],...ps.map(p=>[p,pn(p)])],p),Ls.length>1?'':' class="an"')}${Ls.length>1?c('División',mrcSel('l','División',[['','Todas'],...Ls.map(l=>[l.id,l.name.replace(' de '+pn(l.p),'')])],g?g.id:'')):''}${c('Nació en',mrcSel('na','País de nacimiento',[['','Cualquier país'],...na.filter(x=>x[0]===pais),...na.filter(x=>x[0]!==pais)],q.na))}${c('Edad',mrcSel('ed','Edad',[['','Cualquiera'],['j','Hasta 21'],['m','De 22 a 28'],['g','29 o más']],q.ed))}${c('Precio',mrcSel('al','Precio',[['1','Me alcanza'],['','Cualquiera']],q.al?'1':'').replace('class="si"','class=""').replace('class=""',`class="${q.al?'':'si'}"`))}${c('Primero',mrcSel('or','Orden',[['nv','Los mejores'],['te','Más futuro'],['jo','Los más jóvenes']],q.or))}</div></section>`;
}
function vMercado(){
  mrcEstado();if(ui.mrcO)return mrcJ(ui.mrcO)||(ui.mrcO.r&&ui.mrcO.r.t==='si')?vMrcOferta():(ui.mrcO=null,vMercado());if(ui.mrcV)return vMrcVender();
  const V=mrcVentana();return`${mrcFila()}${V.ab?'':`<p class="mrc-av">${V.tx}</p>`}<div class="${mrcDos()?'mrc-2':'mrc-l'}" id="mrcL">${mrcLista()}</div>`;
}
// en la ficha: si vendría y por qué
const mrcVend=(t,j)=>{const q=mrcQuiere(t,j,mrcCtx()),x=mrcInt(t,jk(j)).x;return`<p class="m2-q ${x||q.p<.25?'no':q.p<MRC_VI?'du':'si'}"><b>${x?'No quiso venir':mrcVa(q.p)}</b>${x?'':`<span>${mrcMot(q)}</span>`}</p>`;};
function mrcAct2(a){ // los toques nuevos. Devuelve si ya se ocupó
  const q=mrcQ();if(a==='mrcMia'){const si=q.l==='mia';q.l=si?'':'mia';q.p='';}else if(a==='mrcVi')q.vi=!q.vi;else if(a==='mrcMas')q.mas=!q.mas;else if(a==='mrcTodos')Object.assign(q,{pu:'',al:false,p:'',l:'',vi:false,na:'',ed:''});else return false;
  mrcPinta();return true;
}
/* --- el dedo en la regla y en los botones de más y menos --- */
const mrcArr=e=>{const g=$('.m2-g'),r=g.firstElementChild.getBoundingClientRect(),j=mrcJ(ui.mrcO);if(j)mrcMonto(mrcRegla(mrcInfo(ui.mrcO.t,j)).m(Math.max(0,Math.min(1,(e.clientX-r.left)/r.width))));};
let mrcMa=0,mrcMf=0; // mantener apretado: repite cada vez más rápido
const mrcSuelta=()=>{clearTimeout(mrcMa);mrcMa=0;};
document.addEventListener('pointerdown',e=>{
  const x=e.target.closest&&e.target.closest('.m2-g,.m2-o [data-act=mrcPaso]');mrcMf=0;if(!x||!ui.mrcO||e.button)return;
  if(x.matches('.m2-g')){try{x.setPointerCapture(e.pointerId);}catch(_){}x.dataset.v=1;mrcArr(e);return;}
  const d=+x.dataset.v,va=n=>{if(!x.isConnected||x.disabled)return;mrcMf=1;mrcPaso(d);mrcMa=setTimeout(va,n>14?45:110,n+1);};mrcSuelta();mrcMa=setTimeout(va,420,0);
});
document.addEventListener('pointermove',e=>{const g=e.target.closest&&e.target.closest('.m2-g');if(g&&g.dataset.v&&ui.mrcO)mrcArr(e);});
for(const n of['pointerup','pointercancel'])document.addEventListener(n,()=>{mrcSuelta();const g=$('.m2-g');if(g)delete g.dataset.v;});
