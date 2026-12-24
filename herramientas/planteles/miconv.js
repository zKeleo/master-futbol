/* ---------- Mi club: la energía y los convocados ----------
   La energía va de 0 a 100 y lo que muestra la barrita es lo que cuenta. Un partido entero gasta unos 28 puntos (más con presión, atacando o
   pasados los 31; el arquero, la mitad) y entre fecha y fecha se recupera un poco fijo más casi la mitad de lo que falta: el que juega siempre
   llega cerca de 80, y el que descansa una o dos fechas llega entero. Abajo de 75 rinde menos, cada vez más, y abajo de 50 se lesiona más fácil.
   Mi jugador tiene sus propias cuentas (S.mj): acá no se tocan. */
const EN_90=28,EN_MIN=95,EN_TI=EN_TI_,EN_K=EN_K_,EN_ROTA=EN_ROTA_; // lo que gasta un partido, los minutos que dura con lo agregado, con cuánto llega un titular, el ajuste de la dificultad y desde dónde rota el ayudante
const enPesa=e=>e<75?Math.pow(75-e,1.4)/11:0;
const enCl=e=>e<50?'f':e<70?'c':'',enTx=e=>e<50?'fundido':e<70?'cansado':'bien',enN=e=>Math.max(0,Math.min(100,Math.round(e)));
const enBar=e=>`<u class="ener" role="img" aria-label="Energía ${enN(e)} de 100, ${enTx(e)}"><s class="${enCl(e)}" style="width:${enN(e)}%"></s></u>`;
// cuánto gasta por minuto: 1 es lo normal
const enGasta=j=>(1+(mcPiernas()+mcPiernasT())*.045+Math.max(0,edadJ(j)-31)*.045)*(j[2]==='P'?.5:1)*(.94+Math.random()*.12);
const enAhora=(p,k)=>Math.max(5,mcEn(k)-EN_90*(p.km[k]||0)/EN_MIN);
// lo que bajó su nivel desde que entró, y lo que baja un equipo normal en ese minuto (los rivales no tienen energía: esto los empareja)
const enCae=(p,k)=>enPesa(enAhora(p,k))-enPesa(mcEn(k)),enNorma=t=>enPesa(EN_TI-EN_90*t/EN_MIN)*10/11+EN_K;
const enDescansa=(j,e)=>edadJ(j)>32?5+.41*(100-e):6+.45*(100-e);
// entre la liga y la copa de la misma fecha hay unos días: algo se recupera
function enEntre(){const m=S.mc;if(S.mj)return;for(const k in m.en){m.en[k]=Math.min(100,Math.round(m.en[k]+2+.05*(100-m.en[k])));if(m.en[k]>=100)delete m.en[k];}}
// cuánto vale para arrancar en ese puesto, pensando en cómo va a estar a mitad del partido
const enVale=(j,c)=>j[5]-puLejos(j,c)-enPesa(mcEn(jk(j))-(j[2]==='P'?6:13));

/* Los convocados: S.mc.on son los once y S.mc.bco el banco, hasta 12. S.mc.bcx guarda quién entró al banco por quién, para que vuelva cuando
   se cure. S.mc.mano dice que el equipo de este partido lo tocaste vos: ahí el ayudante no rota a nadie, solo completa huecos. */
const BCO_N=12,mcTanda=()=>S.year+'|'+S.mc.bal[0],mcMano=()=>{S.mc.mano=mcTanda();};
function mcBco(todo){
  const m=S.mc;if(S.mj||!m)return;const L=mcL().filter(j=>!m.on.includes(jk(j))&&!mcNo(jk(j))),hay=new Set(L.map(jk)),nuevo=todo||!Array.isArray(m.bco);
  let B=nuevo?[]:m.bco.slice(0,BCO_N),X=nuevo?[]:m.bcx||[];
  X=X.filter(([k,s])=>{if(!s){if(m.on.includes(k)||!mcJ(k)||B.includes(k))return false;if(!hay.has(k))return true;if(B.length<BCO_N)B.push(k);return false;}const i=B.indexOf(s);if(i<0)return false;if(k&&hay.has(k)&&!B.includes(k)){B[i]=k;return false;}return true;});
  const sale=[];B=B.map((k,i)=>{if(hay.has(k)&&B.indexOf(k)===i)return k;sale[i]=k&&mcJ(k)&&!m.on.includes(k)?k:'';return null;});
  const usa=new Set(B.filter(Boolean)),vale=j=>j[5]-enPesa(mcEn(jk(j))-13),Q=L.filter(j=>!usa.has(jk(j))).sort((a,b)=>vale(b)-vale(a)),
    pone=j=>{if(!j)return false;const k=jk(j);let i=B.indexOf(null);if(i<0){if(B.length>=BCO_N)return false;i=B.push(null)-1;}B[i]=k;usa.add(k);Q.splice(Q.indexOf(j),1);if(!nuevo)X.push([sale[i]||'',k]);return true;},
    son=p=>B.filter(k=>k&&mcJ(k)[2]===p).length;
  // siempre un arquero; después que no falte nadie en ninguna línea, y el resto por nivel
  if(!son('P')){const a=Q.find(j=>j[2]==='P');if(a&&!pone(a)){const x=X.map(q=>q[1]).reverse().find(k=>B.includes(k)),i=x?B.indexOf(x):B.length-1;usa.delete(B[i]);B[i]=null;pone(a);}}
  if(nuevo)for(const[p,n]of[['D',3],['M',3],['A',2]])while(son(p)<n&&pone(Q.find(j=>j[2]===p)));
  while(pone(Q.find(j=>j[2]!=='P')||Q[0]));
  B.forEach((k,i)=>{if(!k&&sale[i])X.push([sale[i],'']);}); // nadie para poner: su lugar lo espera
  if(nuevo){ // un pibe de la cantera que esté cerca del nivel
    const pibe=j=>canDeAca(jk(j))&&edadJ(j)<=21&&j[2]!=='P'&&j[5]>=S.teams[m.club].lv-10;if(!B.some(k=>pibe(mcJ(k)))){const c=Q.find(pibe),s=c&&B.map(mcJ).filter(j=>j[2]!=='P'&&son(j[2])>1).sort((a,b)=>vale(a)-vale(b))[0];if(s)B[B.indexOf(jk(s))]=jk(c);}
    const o=k=>'PDMA'.indexOf(mcJ(k)[2])*200-mcJ(k)[5];B.sort((a,b)=>o(a)-o(b));}
  m.bco=B.filter(Boolean);m.bcx=X;
}
// entra uno a la cancha y sale otro: el que sale se queda con su lugar en el banco
function bcoTrueque(entra,sale){
  const m=S.mc,B=m.bco;if(!B)return;const i=B.indexOf(entra);if(i>=0){B[i]=sale;return;}if(B.includes(sale))return;
  const x=(m.bcx||[]).find(q=>q[0]===entra&&(!q[1]||B.includes(q[1])));if(x){if(x[1])B[B.indexOf(x[1])]=sale;else B.push(sale);m.bcx=m.bcx.filter(q=>q!==x);}else if(B.length+(m.bcx||[]).filter(q=>!q[1]).length<BCO_N)B.push(sale); // los lugares guardados no se tocan
}
// el ayudante, antes de cada partido: solo saca a los muy cansados, si hay uno descansado que rinda más
function mcRota(){
  const m=S.mc,sl=mcSlots(m.f);if(m.mano===mcTanda())return;
  m.on.map((k,i)=>[k,i]).filter(([k])=>k&&mcEn(k)<EN_ROTA).sort((a,b)=>mcEn(a[0])-mcEn(b[0])).forEach(([k,i])=>{const j=mcJ(k),p=sl[i][3];let b=null,bv=enVale(j,p);for(const x of mcL()){const q=jk(x);if(m.on.includes(q)||mcNo(q)||mcEn(q)<70)continue;const v=enVale(x,p);if(v>bv){bv=v;b=q;}}if(b){mcFalta(i,k,b);m.on[i]=b;bcoTrueque(b,k);m.nov.push({k:'rota',j:b,s:k});}});
}

/* --- la pantalla --- */
// como si ya fuera el próximo partido: ahí se sabe quién está lesionado o suspendido
function cvCon(fn){const c=PV_C;PV_C=pvComp();try{return pvCon(fn);}finally{PV_C=c;}}
// cambia de lugar a dos. Un número es un lugar de la cancha; un texto, la clave de un jugador. Devuelve qué lo impide, o ''
function mcCambio(a,b){
  const m=S.mc,on=m.on.slice(),B=m.bco.slice(),lug=x=>typeof x==='number'?[on,x]:B.includes(x)?[B,B.indexOf(x)]:[null,0],[A,i]=lug(a),[C,q]=lug(b),ka=A?A[i]:a,kb=C?C[q]:b;
  if(!A&&!C)return'afuera';if(A)A[i]=kb||null;if(C)C[q]=ka||null;const N=B.filter(Boolean),ar=k=>k&&mcJ(k)[2]==='P';
  if(!N.some(ar)&&mcL().some(j=>j[2]==='P'&&!on.includes(jk(j))&&!mcNo(jk(j))))return'Tiene que ir un arquero al banco';
  m.on=on;m.bco=N;m.bcx=(m.bcx||[]).filter(x=>N.includes(x[1])&&x[1]!==ka&&x[1]!==kb);mcMano();return'';
}
function cvToca(x){
  const a=ui.mcSel;ui.cvN='';ui.cvF=false;
  if(typeof x==='string'){const no=cvCon(()=>mcSus(x)?`${cvAp(x)} está suspendido ${mcSu(x)===1?'un partido':mcSu(x)+' partidos'}`:mcLes(x)?(n=>`${cvAp(x)} vuelve en ${n} ${n===1?'fecha':'fechas'}`)(S.mc.les[x]-S.se.fecha):'');if(no){ui.cvN=no;return;}}
  if(a===x){ui.mcSel=null;return;}if(a==null||typeof a==='string'&&!mcJ(a)){ui.mcSel=x;return;}
  const r=cvCon(()=>mcCambio(a,x));if(r==='afuera')ui.mcSel=x;else if(r)ui.cvN=r;else{ui.mcSel=null;guardar();}
}
// el apellido con su ancho, en letras de un píxel, para que en el banco entre siempre entero
let CV_C=null;const cvW={},cvNom=j=>{const a=apellidoJ(j[0],j[3]);if(!cvW[a]){CV_C=CV_C||document.createElement('canvas').getContext('2d');CV_C.font='100px '+getComputedStyle(document.body).fontFamily;cvW[a]=(CV_C.measureText(a).width/100+.05).toFixed(2);}return`<span class="jn" style="--w:${cvW[a]}">${esc(a)}</span>`;};
const cvAp=k=>{const j=mcJ(k);return esc(apellidoJ(j[0],j[3]));};
// otra formación con los mismos convocados: los once que mejor entran en esos lugares, y el resto al banco
function cvForma(f){
  const m=S.mc;ui.cvF=false;ui.mcSel=null;if(f===m.f)return;
  cvCon(()=>{mcBco();const K=[...m.on,...m.bco].filter(k=>k&&mcJ(k)&&!mcNo(k)),v0=m.on.slice();m.f=f;m.fal=[];m.on=puArma(K.map(mcJ),mcSlots(f).map(s=>s[3]),enVale).map(j=>j?jk(j):null);
    const van=K.filter(k=>!m.on.includes(k)),B=m.bco.map(k=>van.includes(k)?k:null);for(const k of van)if(!B.includes(k)){const i=B.indexOf(null);if(i<0)B.push(k);else B[i]=k;}m.bco=B.filter(Boolean);m.bcx=[];mcMejores(true);mcBco();});mcMano();
}
function cvArma(){ui.mcSel=null;ui.cvF=false;ui.cvN='';cvCon(()=>{mcMejores();mcBco(true);});mcMano();}
// cuántos de los que quedan afuera entran a la vez: en el celular, de a una tanda
const cvEntran=()=>innerWidth>=1000&&innerHeight>=600?16:innerWidth>790?4:3;
// un poco más abiertos que en las otras pantallas, para que ningún apellido quede cortado contra la línea ni tape a otro
const cvX=x=>{const t=((x===46?43:x)-8)/77;return`calc(var(--cvm) + ${t.toFixed(3)}*(100% - 2*var(--cvm)))`;};
function vMcConv(){
  const m=S.mc;if(m.on.length!==11||m.on.some(k=>!k||!mcJ(k)||mcNo(k)))mcMejores(true);mcBco();
  const sl=mcSlots(m.f),sel=ui.mcSel,p0=typeof sel==='number'&&sl[sel]?sl[sel][3]:null,nv=j=>Math.round(p0!=null?mcRinde(j,p0):j[5]-enPesa(mcEn(jk(j)))),ta=k=>mcAm(k)===4?'<i class="ta" title="Una amarilla más y se pierde un partido"></i>':'';
  const ju=sl.map(([,x,y,p],i)=>{const k=m.on[i],j=k&&mcJ(k);return`<button class="ju${i===sel?' sel':''}" style="left:${cvX(x)};top:${y}%" data-act="mcJu" data-v="${i}" aria-pressed="${i===sel}">${j?camiseta(m.club,j[1]||'',j[2]==='P',38)+jugNom(j)+enBar(mcEn(k))+jugNv(Math.round(mcRinde(j,p)))+puFuera(j,p)+ta(k):'<span>Vacío</span>'}</button>`;}).join('');
  const F=mcL().filter(j=>!m.on.includes(jk(j))&&!m.bco.includes(jk(j))).sort((a,b)=>mcNo(jk(a))-mcNo(jk(b))||b[5]-a[5]),n=cvEntran(),pg=Math.max(1,Math.ceil(F.length/n)),g=ui.cvP=(ui.cvP||0)%pg;
  const s=sel==null?null:typeof sel==='number'?m.on[sel]&&mcJ(m.on[sel]):mcJ(sel),av=ui.cvN?`<p class="cv-de av" role="status">${ui.cvN}</p>`:s||p0!=null?`<p class="cv-de el">${p0!=null?`<span class="pu p${PU_L(p0)}">${PUS[p0][0]}</span>`:puj(s)}¿Por quién ${s?'lo cambiás':'entra'}?</p>`.replace('¿Por quién entra?','¿Quién entra?'):m.bco.some(canDeAca)?'<p class="cv-de ca">De tu cantera</p>':'';
  return`<div class="cv"><div class="cancha">${CANCHA}${ju}</div><div class="cv-d"><section class="mc-p cv-b"><h2>Al banco</h2>${av}<div class="cv-j">${m.bco.map(k=>{const j=mcJ(k);return`<button class="${k===sel?'sel':''}${canDeAca(k)?' pibe':''}" data-act="mcSup" data-v="${esc(k)}" aria-pressed="${k===sel}"><span class="cv-t">${puj(j)}${camiseta(m.club,j[1]||'',j[2]==='P',27)}${jugNv(nv(j))}${ta(k)}</span>${cvNom(j)}${enBar(mcEn(k))}</button>`;}).join('')}</div></section>
${F.length?`<section class="cv-a"><h2>Se quedan afuera${pg>1?` <span class="num">${F.length}</span>`:''}</h2><div>${F.slice(g*n,g*n+n).map(j=>{const k=jk(j),su=mcSus(k),no=mcNo(k);return`<button class="${no?'no':k===sel?'sel':''}${canDeAca(k)?' pibe':''}" data-act="mcSup" data-v="${esc(k)}" aria-pressed="${k===sel}"${no?' aria-disabled="true"':''}><span>${cvNom(j)}${no?`<small>${su?'Suspendido':'Lesionado'}</small>`:`<span class="cv-t">${puj(j)}${enBar(mcEn(k))}</span>`}</span>${no?'':`<b class="num">${nv(j)}</b>`}</button>`;}).join('')}${pg>1?`<button class="mas" data-act="cvPag" aria-label="Ver otros, ${g+1} de ${pg}">${MCI('<path d="M9 5l7 7-7 7"/>')}</button>`:''}</div></section>`:''}</div></div>`;
}
const vCvCab=()=>{const m=S.mc,ab=ui.cvF;return`<div class="mc-sub cv-cab"><div class="seg mc-pasos"${ab?' role="group" aria-label="Formación"':''}>${ab?Object.keys(FORMAS).map(f=>`<button class="num" data-act="mcFor" data-v="${f}" aria-pressed="${f===m.f}">${f}</button>`).join(''):MCE_T.map(([k,n])=>`<button data-act="estT" data-v="${k}" aria-pressed="${k==='once'}">${n}</button>`).join('')}</div><button class="btn chico cv-f" data-act="cvFor" aria-expanded="${!!ab}" aria-label="Formación ${m.f}">${m.f}${ICO(ab?'<path d="M6 15l6-6 6 6"/>':'<path d="M6 9l6 6 6-6"/>',16)}</button><button class="btn chico" data-act="mcAuto" aria-label="Que la arme el ayudante">Que la arme<span class="cv-l"> el ayudante</span></button></div>`;};
