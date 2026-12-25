/* ---------- contratos y cláusulas ----------
   No se guardan: salen del jugador, del club y del año en que llegó, así que son siempre los mismos. A las figuras de los clubes grandes no las venden:
   o pagás la cláusula, o esperás a que se les termine el contrato y no renueven. S.mc.pre = [{k, t}], los que ya firmaron para venir gratis;
   S.mc.lib = los que llegaron así este año. */
const ctH=(t,j,x='')=>hash(t+'|'+jk(j)+'|'+x)%1000/1000;
const CT_SI=/^(ESP|POR|BRA|ARG|URU)$/; // donde todos los contratos llevan cláusula
function ctFin(t,j){const L=3+Math.floor(ctH(t,j)*3);let a=j[11]?j[11]+L-1:2026+Math.floor(ctH(t,j,'f')*5);while(a<S.year)a+=L;return a===S.year&&!S.hist.length&&j[5]>=88?a+L:a;} // el primer año no arranca con las figuras de verdad yéndose
// se le termina este año y no quiere renovar
const ctLibre=(t,j)=>ctFin(t,j)===S.year&&!j[13]&&ctH(t,j,S.year)<.15+(j[5]-S.teams[t].lv>5?.17:0)+(edadJ(j)>=30?.1:0);
const ctRed=x=>{const p=x>=3e8?5e7:x>=1e8?1e7:mrcPasoDe(x);return Math.round(x/p)*p;};
function ctCl(t,j,v,fig){const T=S.teams[t],g=T.lv>=84&&(fig||j[5]>=88),h=ctH(t,j,'c');if(!CT_SI.test(T.p)&&(T.p==='FRA'||ctH(t,j,'k')>=.35))return 0;return ctRed(v*(g?(T.p==='ESP'?3.1:2.1)+h*1.1:fig?1.9+h*.7:1.5+h*.6));}
const ctCerrado=(t,j,fig,tit)=>{const T=S.teams[t];return(fig||tit&&j[5]>=88)&&T.lv>=80&&T.lv>=S.teams[S.mc.club].lv-9&&ctH(t,j,'v'+S.year)<.7;};
// desde la mitad de la temporada puede arreglar con otro club
const ctMitad=()=>{const V=mrcVentana();return!S.se.fin&&S.se.fecha>0&&(V.ab||V.id==='b');};
const ctPre=(t,j)=>(S.mc.pre||[]).some(x=>x.t===t&&x.k===jk(j));
const ctPl=v=>plata(v).replace(/ /g,'\u00a0'); // la plata no se parte en dos renglones
const ctPrima=v=>mrcRed(v*.3);
function ctFirma(){
  const O=ui.mrcO,j=mrcJ(O),M=S.mc;if(!j||!ctMitad()||!ctLibre(O.t,j)||ctPre(O.t,j)||mcJ(O.k)||fpNo())return;const v=valorJ(j,O.t),m=ctPrima(v),r=mrcEstado(),q=mrcVentana().id+'|'+O.t+'|'+O.k,it=r.int[q]=r.int[q]||{n:0};if(m>M.plata||it.x)return;
  const Q=mrcQuiere(O.t,j,mrcCtx(),1.6);O.nu=1;
  if(Math.random()<Q.p){(M.pre=M.pre||[]).push({k:O.k,t:O.t});canPlata('compras',-m,'Prima de '+j[0]);O.r={t:'lib'};}else{it.n=3;it.x=1;O.r={t:'nj',lib:1,tx:mrcMin(Q.con[0]||'Prefiere otro club')};}
  guardar();
}
// al empezar la temporada, antes del mercado de los demás
function ctLlegan(){
  const M=S.mc;if(!M||S.mj)return;M.lib=[];const B=S.jug[M.club];
  for(const{k,t}of M.pre||[]){const A=S.jug[t]||[],j=A.find(x=>jk(x)===k);if(!j||A.length<14||B.some(x=>jk(x)===k))continue;A.splice(A.indexOf(j),1);j[1]=numLibre(B,j[1]);j[11]=S.year;if(j[10]==null)j[10]=null;B.push(j);M.lib.push(k);}
  M.pre=[];PLANT.clear();S.jugN=(S.jugN||0)+1;
}
const ctTx=(t,j,cl)=>`Contrato hasta ${ctFin(t,j)}${ctLibre(t,j)?', y no renueva':''}${cl?`. Cláusula de ${ctPl(cl)}`:''}.`;
/* lo que va a la derecha en vez de la oferta, cuando el club no lo vende o el jugador queda libre */
function ctPanel(O,I,j,cl,caja){
  const M=S.mc,v=I.v;
  if(ctPre(O.t,j))return caja('Queda libre','Ya firmó con vos','Llega gratis cuando empiece la próxima temporada.','');
  if(ctLibre(O.t,j)&&ctMitad()&&!O.co&&!mcJ(O.k)&&!I.it.x&&!fpNo()){const m=ctPrima(v),f=m-M.plata,q=mrcQuiere(O.t,j,mrcCtx(),1.6);
    return caja('Queda libre a fin de año','No renueva con '+cl,`Puede firmar ahora y llegar gratis la próxima temporada. Pide una prima de ${ctPl(m)}${f>0?`, y te faltan ${ctPl(f)}`:''}. ${mrcVa(q.p)}.`,(mrcVentana().ab&&!I.no2?'<button class="btn" data-act="ctComprar">Comprarlo ya</button>':'')+`<button class="btn prim" data-act="ctFirma"${f>0?' disabled':''}>Firmar con él</button>`);}
  if(!mrcVentana().ab||I.no2||!I.cer)return'';
  if(!I.cl)return caja('Vale '+ctPl(v),cl+' no lo vende',`Es intocable y no tiene cláusula. Su contrato termina en ${ctFin(O.t,j)}.`,'');
  const f=I.cl-M.plata;return caja('Vale '+ctPl(v),cl+' no lo vende',`Se va solo si alguien paga la cláusula de ${ctPl(I.cl)}. ${f>0?`Te faltan ${ctPl(f)}.`:`Te quedarían ${ctPl(-f)}. ${mrcVa(I.p)}.`}`+(f>0?'':fpOferta()),`<button class="btn prim" data-act="ctClau"${f>0?' disabled':''}>Pagar la cláusula</button>`);
}
// en La semana: el mejor de los que quedan libres y vendrían, desde la mitad del año
let CT_A=null;
function ctAviso(){
  if(S.mj||!ctMitad())return'';const M=S.mc,k=[S.gid,S.year,S.se.fecha,M.club,(M.pre||[]).length].join('|');
  if(!CT_A||CT_A.k!==k){CT_A={k,o:null};const c=mrcCtx(),lv=S.teams[M.club].lv;for(const[j,t]of mrcIdx().a){if(j[5]<lv-1)break;if(t===M.club||edadJ(j)>33||!ctLibre(t,j)||ctPre(t,j)||mrcInt(t,jk(j)).x||ctPrima(valorJ(j,t))>M.plata||mrcLugar(c.L,j,1)>1||mrcQuiere(t,j,c).p<MRC_VI)continue;CT_A.o=[t,jk(j),j[0]];break;}}
  const o=CT_A.o;return o?`<div class="mc-f"><span>${esc(o[2])} queda libre a fin de año<small>No renueva con ${esc(nombre(o[0]))}</small></span><button class="btn chico" data-act="ctVer" data-id="${o[0]}" data-v="${esc(o[1])}">Ver</button></div>`:'';
}
function ctAct(a,v,id){
  if(a==='ctFirma'){scrollTo(0,0);ctFirma();}else if(a==='ctComprar'){ui.mrcO.co=1;}else if(a==='ctClau'){const O=ui.mrcO,j=mrcJ(O),I=j&&mrcInfo(O.t,j);if(!I||!I.cl)return;O.m=I.cl;O.cla=1;mrcMandar();}
  else if(a==='ctVer'){ui.tab='mcMerc';ui.mrcV=false;mrcAbrir(id,v);}
}
