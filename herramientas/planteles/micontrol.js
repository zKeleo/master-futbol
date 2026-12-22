/* ---------- control económico de Mi club ----------
   En la primera división de los países de Europa y de Brasil, el plantel no puede costar más del 70 % de lo que entra al club (FP_TOPE).
   Cuesta: los sueldos de un año y lo que se gastó de más en pases, repartido en tres años. Se revisa al terminar la temporada:
   e.fp cuenta los años seguidos pasado. 1: aviso y multa. 2: no se ficha hasta volver al límite. 3: además, un año sin copas
   internacionales (S.mc.fpv={t (club), y (año)}, lo mira clasificados). e.nt: lo gastado en pases los dos años de antes; e.pz: los premios del año pasado. */
const FP_TOPE=70,FP_PARTE=.78; // de los sueldos del club, la parte de los jugadores y el técnico
const fpHay=()=>{const l=S.jug&&S.mc&&mcLiga(),p=l&&S.teams[S.mc.club].p;return!!l&&l.tier===1&&(contClub(p)==='E'||p==='BRA');};
const fpNeto=e=>-((e.an.compras||0)+(e.an.ventas||0));
// mas: lo que se está por pagar; suma: lo que sube el valor del plantel con ese jugador
function fpCuenta(mas=0,suma=0){
  const e=ec(),A=ecAnual(),l=mcLiga(),q=ecNivelV(S.mc.club),pz=Math.max(e.an.premios||0,e.pz==null?ecPremioLiga(e,Math.min(S.mc.pide.pos,l.teams.length),l.teams.length):e.pz);
  const neto=(fpNeto(e)+mas+(e.nt||[]).reduce((a,b)=>a+b,0))/3,su=-A.sueldos*FP_PARTE*Math.pow((q+suma)/q,.75),en=A.socios+A.tele+A.spon+e.nh*ecVan(e)*ecEntrada(e)+pz+Math.max(0,-neto),fi=Math.max(0,neto);
  return{en,su,fi,p:(su+fi)/en*100,ps:Math.round(su/en*100),pf:Math.round(fi/en*100),libre:en*FP_TOPE/100-su-fi};
}
// al terminar la temporada
function fpCierre(h){ // cuenta la liga en la que jugó, no a la que subió
  const e=ec(),id=Object.keys(h.ligas).find(k=>h.ligas[k].tabla.some(r=>r[0]===S.mc.club)),l=id&&comp(id);if(!fpHay()||!l||l.tier!==1){e.fp=0;return;}
  const c=fpCuenta();if(c.p<=FP_TOPE){e.fp=0;return;}
  e.fp=Math.min(3,(e.fp||0)+1);if(e.fp===1){e.mu=Math.round(c.en*.03);mcMover('multas',-e.mu,'Multa por pasarte del límite');}
  if(e.fp===3)S.mc.fpv={t:S.mc.club,y:S.year+1};
}
const fpFuera=()=>{const f=S.mc&&S.mc.fpv;return f&&f.y===S.year?f.t:null;}; // el que este año no puede jugar copas internacionales
const fpPc=x=>Math.round(x)+' %',fpNo=()=>fpHay()&&(ec().fp||0)>=2&&fpCuenta().p>FP_TOPE;
const fpNoTx=()=>`No podés fichar: tu plantel cuesta el ${fpPc(Math.max(FP_TOPE+1,fpCuenta().p))} de lo que entra y el límite es ${FP_TOPE} %. Vendé a alguien para volver.`;
// en la oferta: si con ese pase te pasás
function fpOferta(){
  const O=ui.mrcO,j=mrcJ(O);if(!j||!fpHay())return'';const c=fpCuenta(O.m,valorDe(j[5],j[5],27,S.teams[S.mc.club]));
  return c.p>FP_TOPE?`<span class="fp-of">Tu plantel pasaría a costar el ${fpPc(Math.max(FP_TOPE+1,c.p))}. El límite es ${FP_TOPE} %</span>`:'';
}
function fpAviso(){
  if(!fpHay())return'';const e=ec(),c=fpCuenta(),f=e.fp||0,ver='<button class="btn chico" data-act="ecVer" data-v="fp">Ver</button>',fila=(a,b)=>`<div class="mc-f"><span>${a}<small>${b}</small></span>${ver}</div>`;
  if(fpFuera()===S.mc.club)return fila('Este año no jugás copas internacionales','Te pasaste del límite tres años seguidos');
  if(f>=2&&c.p>FP_TOPE&&!S.se.fin)return fila('No podés fichar hasta que vendas',`Tu plantel cuesta el ${fpPc(Math.max(FP_TOPE+1,c.p))} de lo que entra`);
  if(S.se.fin&&f===1)return fila(`Te multaron con ${plata(e.mu)}`,`Tu plantel costó más del ${FP_TOPE} % de lo que entró`);
  return c.p>FP_TOPE&&!S.se.fin?fila(`Tu plantel cuesta el ${fpPc(Math.max(FP_TOPE+1,c.p))} de lo que entra`,`El límite es ${FP_TOPE} % y se revisa al terminar la temporada`):'';
}
function vEcFp(){
  const e=ec(),c=fpCuenta(),f=Math.min(2,e.fp||0),pasa=c.p>FP_TOPE,w=Math.min(100,c.p);
  const P=['El primer año, un aviso y una multa','Si seguís, no podés fichar hasta que vendas','Al tercero, un año sin copas internacionales'];
  return`<div class="fp"><section class="mc-p"><h2>Tu plantel cuesta</h2><div class="fp-g"><b class="num${pasa?' bj':''}">${fpPc(pasa?Math.max(FP_TOPE+1,c.p):Math.min(FP_TOPE,c.p))}</b><span>de lo que entra al club</span></div>
<div class="fp-r"><u class="${pasa?'sa':''}" style="width:${w}%"></u><i style="left:${FP_TOPE}%"></i><em style="left:${FP_TOPE}%">límite ${FP_TOPE} %</em></div>
<p>Sueldos del plantel <b>${plata(c.su)}</b> por año${c.fi>0?`, pases <b>${plata(c.fi)}</b>`:''}. Entran <b>${plata(c.en)}</b>.</p>
<p>${pasa?`Te pasaste por <b>${plata(-c.libre)}</b> por año. Vendé a alguien antes de que termine la temporada.`:`Te queda lugar para sumar <b>${plata(c.libre)}</b> por año entre sueldos y pases.`}</p></section>
<section class="mc-p"><h2>Si te pasás</h2>${P.map((t,i)=>`<div class="fp-p${i===f?' si':''}"><b class="num">${i+1}</b><span>${t}</span></div>`).join('')}<p>Lo que gastás en pases se reparte en tres años.</p></section></div>`;
}
