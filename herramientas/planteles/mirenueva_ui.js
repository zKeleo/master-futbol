/* --- las pantallas de los contratos: la lista, la charla y la cláusula que pagaron --- */
const rnCuantos=()=>S.se.fin?0:rnLista().filter(([j,i])=>i&&rnPuede(j)&&!rnE().dj[jk(j)]).length;
const rnEst=(j,im)=>{const k=jk(j),R=rnE(),f=rnFin(j);return R.sa[k]?['Ya arregló con otro club','no']:R.dj[k]?['Se va a fin de año','no']:f>S.year?[`Hasta ${f}`,'']:!im?['Lo renueva el club','']:R.no[k]===S.year+mrcVentana().id?['Cortó la charla','no']:[mrcLugar(mcL(),j)?'Promesa':'Titular',''];};
// los que se terminan este año y, de los importantes, los que se terminan el que viene
function rnTodos(){const h=mcL().filter(j=>!j[13]&&!bqSin(jk(j))),a=rnLista(),b=h.filter(j=>rnFin(j)===S.year+1&&(rnSl(j)||[])[3]!==S.year&&rnImp(j)).sort((x,y)=>y[5]-x[5]).map(j=>[j,true]);return[a.filter(x=>x[1]),b,a.filter(x=>!x[1])];}
function vRn(){
  const M=S.mc,R=rnE(),G=rnTodos(),T=G.flat();if(!T.length)return`<div class="mrc-l mrc-nada"><p>A nadie se le termina el contrato este año ni el que viene.</p></div>`;
  const e=T.find(([j])=>jk(j)===ui.rnS)||T[0],[j,im]=e,k=jk(j),fila=([q,i])=>{const x=jk(q),[tx,c]=rnEst(q,i);return`<button class="mf m2 rn-f" data-act="rnSel" data-v="${esc(x)}" aria-pressed="${x===k}"><span class="d">${q[1]||''}</span><span class="no">${esc(q[0])}<small${c?` class="${c}"`:''}>${tx}</small></span>${puj(q)}<span class="r suave">${edadJ(q)}</span><span class="nv ${nvC(q[5])}">${q[5]}</span><span class="r num">${ctPl(mrcRed(i?rnPide(q).p:rnNorm(q)))}</span></button>`;};
  const TT=['Se les termina este año','Se les termina el que viene','Suplentes, los renueva el club'];
  const [a,b]=colores(S.teams[M.club]),P=rnPide(j),Q=rnQuiere(j),pu=rnPuede(j),dj=R.dj[k],sa=R.sa[k],cl=rnCl(j),f=rnFin(j);
  const est=sa?['no','Se va a '+esc(nombre(sa)),'Llega libre cuando termine el año']:!Q.p?['no','No quiere renovar',Q.tx]:Q.p<.5?['no','No se convence',Q.no]:Q.p<.75?['du','Lo duda',Q.no]:['si','Quiere quedarse',Q.tx];
  const bt=sa||S.se.fin?'':`${pu&&Q.p?`<button class="btn prim" data-act="rnHabla" data-v="${esc(k)}">Hablar con él</button>`:''}${f===S.year?`<button class="btn" data-act="rnDeja" data-v="${esc(k)}" aria-pressed="${!!dj}">${dj?'Que se quede':'Dejarlo ir'}</button>`:''}`;
  return`<div class="mrc-2 rn"><div class="mrc-l">${G.map((g,i)=>g.length?`<p class="mrc-ab">${TT[i]}</p>${g.map(fila).join('')}`:'').join('')}</div>
<section class="mc-p fj" style="--c1:${a};--c2:${b}"><header>${camiseta(M.club,j[1]||'',j[2]==='P',82)}<div><b${j[0].length>15?' class="l"':''}>${esc(j[0])}</b><span class="rn-s">${puj(j)}${edadJ(j)} años</span></div><em class="nv ${nvC(j[5])}">${j[5]}</em></header><dl><div><dt>${im?'Pide por año':'Cobraría por año'}</dt><dd>${ctPl(im?P.p:mrcRed(rnNorm(j)))}</dd></div><div><dt>Contrato</dt><dd>hasta ${f}</dd></div>${cl?`<div><dt>Cláusula</dt><dd>${ctPl(cl)}</dd></div>`:''}<div><dt>Vale</dt><dd>${ctPl(valorJ(j,M.club))}</dd></div></dl><p class="m2-q ${est[0]}"><b>${est[1]}</b><span>${est[2]}</span></p><div class="rn-b">${bt}</div></section></div>`;
}
/* la charla */
const rnPie=(O,j)=>{const mas=O.s-rnNorm(j)*(rnSl(j)?rnSl(j)[0]:1),c=fpHay()?fpCuenta(0,0,mas):null;return`Pagarías <b>${ctPl(-ecAnual().sueldos+mas)}</b> por año en jugadores`+(c&&c.p>FP_TOPE?`<span class="fp-of">Tu plantel pasaría a costar el ${fpPc(Math.max(FP_TOPE+1,c.p))}. El límite es ${FP_TOPE} %</span>`:'');};
function rnMotivos(j){const Q=rnQuiere(j).F||[];return Q.slice(0,3).map(([v,t])=>`<li${v<0?' class="men"':''}>${t}</li>`).join('')||'<li>Está cómodo acá</li>';}
function vRnHabla(){
  const O=ui.mrcO,j=mcJ(O.k),M=S.mc,nu=O.nu?' mrc-ap':'';O.nu=0;if(!j)return'';const ap=esc(apellidoJ(j[0],j[3])),an=rnAnios(j),R=O.r,ya=R.t!=='habla';
  const L=`<section class="mc-p mrc-j rn-j"><div class="mrc-q">${camiseta(M.club,j[1]||'',j[2]==='P',72)}<div><b>${esc(j[0])}</b><button class="mrc-c" data-act="equipo" data-id="${M.club}">${dot(M.club)}<span>${esc(nombre(M.club))}</span></button></div></div><div class="mrc-d"><div><b>${edadJ(j)}</b><span>años</span></div><div><b>${j[5]}</b><span>nivel</span></div><div><b>${teTx(j,M.club)}</b><span>puede llegar</span></div></div><p>${puTx(j)}. Contrato hasta ${rnFin(j)}.</p><ul class="m2-mo">${rnMotivos(j)}</ul></section>`;
  if(ya){const si=R.t==='rsi',c=rnCl(j);return`<div class="mrc-of">${L}<section class="mc-p mrc-r${nu}"><h2>${si?'Contrato firmado':'No hubo acuerdo'}</h2><b class="mrc-g">${si?`${ap} se queda hasta ${R.y}`:`${ap} no renovó`}</b><p>${si?`Va a cobrar ${ctPl(O.s)} por año.${rnHay()?` Si otro club lo quiere sin negociar, tiene que pagar ${ctPl(c)}.`:''}`:`${R.tx}. ${mrcVentana().id==='a'?'En la segunda mitad del año podés volver a hablar.':'Este año ya no quiere hablar más.'}`}</p><div class="mrc-bs"><button class="btn${si?' prim':''}" data-act="mrcVolver">Volver a los contratos</button></div></section></div>`;}
  const G=suR(O),x=G.pos(O.s)*100,a=G.pos(O.piso)*100,b=G.pos(O.pi)*100,X=O.dc;
  const dice=R.no?`${R.no}. ${O.va?'':'Es la última. '}${R.ig?'No baja de':'Ahora pide'} <b>${ctPl(O.pi)}</b>.`:`Pide <b>${ctPl(O.pi)}</b> por año. ${X.tx}.`;
  return`<div class="mrc-of">${L}<section class="mc-p mrc-o m2-o su-o rn-o${nu}"><h2>Renovar por ${an===1?'un año':an+' años'}</h2><span class="m2-v">Hoy cobra ${ctPl(mrcRed(X.c))}</span><p class="su-p">${dice}</p>
<div class="mrc-m"><button data-act="mrcPaso" data-v="-1" aria-label="Ofrecer menos">−</button><div class="mrc-cifra num" aria-live="polite">${plata(O.s)}</div><button data-act="mrcPaso" data-v="1" aria-label="Ofrecer más"${O.s>=G.P?' disabled':''}>+</button></div>
<div class="m2-g"><div><i style="left:0;width:${a}%"></i><i style="left:${a}%;width:${b-a}%"></i><i style="left:${b}%;right:0"></i></div><u style="--x:${x/100}"></u><input type="range" min="0" max="1000" value="${Math.round(x*10)}" data-ch="mrcR" aria-label="Sueldo por año" aria-valuetext="${plata(O.s)}"></div>
${rnHay()?`<div class="rn-c" role="group" aria-label="Cláusula"><span>Cláusula<i> en US$</i></span>${RN_CL.map((q,i)=>`<button data-act="rnClau" data-v="${i}" aria-pressed="${O.i===i}"><b>${q[2]}</b> ${ctPl(rnMonto(j,i)).replace(/^US\$\s/,'')}</button>`).join('')}</div>`:''}
<div class="rn-fi"><div><div class="m2-rs su-r">${suBarra(O,j)}</div><p id="mrcQ">${rnPie(O,j)}</p></div><button class="btn prim" data-act="suCierra">Firmar</button></div></section></div>`;
}
/* pagaron la cláusula de uno: el dibujo y lo que decide */
const RN_CARA={F:[2,5,10,14],A:[1,8],S:[0,4,6,7,11,15,4],o:[0,3,6,9,15,4]};
function rnCara(j){const c=SEL_CONF[j[3]]||'o',h=hash(jk(j)),e=edadJ(j),L=c==='F'||c!=='A'&&h%100<18?RN_CARA.F:RN_CARA[c]||RN_CARA.o;return e>=34&&L!==RN_CARA.F&&c!=='A'?[12,13][h%2]:L[(h>>7)%L.length];}
const rnMira=()=>!S.mj&&S.mc&&!S.se.fin&&ui.tab==='mcSem'&&!ui.mrcR&&!!(ui.rnR||rnCp()&&ui.rnNo!==rnCp().k+rnCp().f);
function vRnCp(){
  const M=S.mc,R=ui.rnR,x=R||rnCp(),j=R?R.j:mcJ(x.k),ap=esc(apellidoJ(j[0],j[3])),c=R?null:rnConv(x),q=c&&c.p;
  const izq=`<section class="mc-p rn-e"><div class="rn-esc">${dot(x.t)}</div>${mjFig(rnCara(j),M.club,j[1],{vb:'0 0 270 264',fondo:false,arq:j[2]==='P'}).replace('xMidYMin slice','xMidYMin meet')}<footer><b>${esc(j[0])}</b><span>${edadJ(j)} años, nivel ${j[5]}</span></footer></section>`;
  if(R)return`<div class="rn-p">${izq}<section class="mc-p mrc-r mrc-ap"><h2>${R.si?'Rechazó la oferta':'Pase cerrado'}</h2><b class="mrc-g">${R.si?`${ap} se queda`:`${ap} se fue a ${esc(nombre(x.t))}`}</b><p>${R.si?`Firmó hasta ${rnFin(j)} y va a cobrar ${ctPl(R.s)} por año.`:`${R.c?`Lo pensó, pero ${mrcMin(R.c)}. `:''}Entraron ${ctPl(x.m)} para fichar.`}</p><div class="mrc-bs">${R.si?'':`<button class="btn" data-act="mrcReemp" data-v="${j[2]}">Buscar un reemplazo</button>`}<button class="btn prim" data-act="rnSigue">Seguir</button></div></section></div>`;
  return`<div class="rn-p">${izq}<section class="mc-p rn-d"><h2>Pagaron la cláusula de ${ap}</h2><b class="rn-m num">${ctPl(x.m)}</b><button class="mrc-c" data-act="equipo" data-id="${x.t}">${dot(x.t)}<span>${esc(nombre(x.t))}</span></button><p>El club no puede negarse: decide él.</p>
<div class="m2-r"><p><span>Él <b>${q>=.6?'prefiere quedarse':q>=.35?'lo duda':'se quiere ir'}</b>: ${mrcMin(c.tx)}</span><em class="num">${mrcPc(q)}</em></p><i><u style="width:${q*100}%"></u></i></div>
<div class="rn-b2"><button class="btn" data-act="rnVaya">Dejarlo ir</button><button class="btn prim" data-act="rnQueda">Convencerlo, ${ctPl(rnSube(j))} por año</button></div></section></div>`;
}
/* lo que aparece en La semana: [la fila, si va arriba] */
function rnFilas(){
  const M=S.mc,o=[];if(S.mj||S.se.fin)return o;const R=rnE(),f=S.se.fecha,x=rnCp(),ap=n=>esc(apellidoJ(n,'')),fila=(a,b,c='')=>`<div class="mc-f"><span>${a}<small>${b}</small></span>${c}</div>`,ver='<button class="btn chico" data-act="rnVer">Verlos</button>';
  if(x)o.push(fila(`Pagaron la cláusula de ${ap(x.k.split('|')[0])}`,'Si jugás sin contestar, se va','<button class="btn chico" data-act="rnAbre">Responder</button>'));
  if(R.ido&&f-R.ido[3]<2)o.push(fila(`${esc(R.ido[0])} se fue a ${esc(nombre(R.ido[1]))}`,`Pagaron su cláusula de ${plata(R.ido[2])}`));
  if(f===0&&M.rni&&M.rni.length)o.push(fila(M.rni.length>1?`Se fueron libres ${M.rni.length} jugadores`:`${esc(M.rni[0][0])} se fue libre`,M.rni.length>1?M.rni.slice(0,3).map(q=>ap(q[0])).join(', ')+(M.rni.length>3?` y ${M.rni.length-3} más`:''):'Se le terminó el contrato. Juega en '+esc(nombre(M.rni[0][1]))));
  if(R.saf&&f-R.saf[1]<2&&R.sa[R.saf[0]]&&mcJ(R.saf[0]))o.push(fila(`${esc(R.saf[0].split('|')[0])} arregló con ${esc(nombre(R.sa[R.saf[0]]))}`,'Se va gratis a fin de año'));
  const n=rnCuantos();if(n&&(f<2||ctMitad())){const j=rnLista().find(([j,i])=>i&&rnPuede(j)&&!R.dj[jk(j)])[0];o.push(fila(n>1?`Contratos por renovar: ${n}`:`Falta renovarle a ${ap(j[0])}`,ctMitad()?n>1?'Ya los puede tentar otro club':'Ya lo puede tentar otro club':n>1?'Se terminan este año':'Se termina este año',n>1?ver:ver.replace('Verlos','Verlo')));}
  return o;
}
function rnAct(a,v){
  scrollTo(0,0);
  if(a==='rnVer'){ui.tab='mcMerc';ui.mrcO=null;ui.mrcV='rn';}
  else if(a==='rnSel')ui.rnS=v;
  else if(a==='rnHabla'){ui.rnS=v;ui.mrcV='rn';rnAbre(v);}
  else if(a==='rnDeja'){const D=rnE().dj;if(D[v])delete D[v];else D[v]=1;guardar();}
  else if(a==='rnClau')rnCambia(+v);
  else if(a==='rnAbre')ui.rnNo=null;
  else if(a==='rnNoV'){const x=rnCp();ui.rnNo=x&&x.k+x.f;}
  else if(a==='rnSigue')ui.rnR=null;
  else if(a==='rnQueda'||a==='rnVaya'){const x=rnCp();if(!x)return;const j=mcJ(x.k).slice(),s=rnSube(mcJ(x.k)),c=rnConv(x).tx,si=a==='rnQueda'?rnQueda():(rnVa(),false);ui.rnR={si,t:x.t,m:x.m,j,s,c:a==='rnQueda'&&!si?c:''};}
}
