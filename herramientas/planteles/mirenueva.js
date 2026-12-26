/* ---------- los contratos de los tuyos ----------
   Al que se le termina el contrato hay que renovarle antes de fin de año. A los suplentes los renueva el club solo; a los titulares y a las promesas los arreglás vos.
   Desde la mitad del año otro club puede arreglar con ellos y se van gratis. Y si alguien paga la cláusula, el club no puede decir que no: la última palabra la tiene él.
   S.mc.sl[clave] (misueldos.js) suma la cláusula, que queda fija en plata desde que firma, y el año en que renovó. Por eso el pibe que explota se vuelve barato si no le renovás.
   S.mc.rn = {no: {clave: ventana en que cortó la charla}, dj: {clave: 1, lo dejás ir}, sa: {clave: club con el que ya arregló}, cp: {k, t, m, f}, la cláusula que pagaron y espera respuesta,
   cy: el último año en que pagaron una, g: el año en que empezó esto en una partida vieja}. S.mc.rni = los que se fueron libres al empezar el año: [nombre, club]. */
const rnE=()=>S.mc.rn=S.mc.rn||{no:{},dj:{},sa:{}},rnSl=j=>(S.mc.sl||{})[jk(j)];
// en una partida empezada de antes, ese año no se le termina a nadie
function rnFin(j){const x=rnSl(j),c=S.mc.club;if(x)return x[1];const a=ctFin(c,j);return a===S.year&&rnE().g===S.year?a+3+Math.floor(ctH(c,j)*3):a;}
const rnImp=j=>mrcLugar(mcL(),j)===0||j[5]>S.teams[S.mc.club].lv+1||edadJ(j)<=22&&j[6]-j[5]>=4&&j[6]>=S.teams[S.mc.club].lv+2;
const rnToca=j=>!j[13]&&!bqSin(jk(j))&&rnFin(j)===S.year;
const rnLista=()=>mcL().filter(rnToca).map(j=>[j,rnImp(j)]).sort((a,b)=>b[1]-a[1]||b[0][5]-a[0][5]);
const rnAnios=j=>{const e=edadJ(j);return e>=35?1:e>=33?2:e>=31?3:4;};
/* la cláusula: tres alturas, y la más alta la cobra en el sueldo. Solo donde todos los contratos la llevan */
const RN_CL=[[1.5,.94,'Baja'],[2.4,1,'Normal'],[3.6,1.12,'Alta']],rnHay=()=>CT_SI.test(S.teams[S.mc.club].p),rnMonto=(j,i)=>rnHay()?ctRed(valorJ(j,S.mc.club)*RN_CL[i][0]):0;
function rnCl(j){const x=rnSl(j),c=S.mc.club;return x&&x[2]!=null?x[2]:ctCl(c,j,valorJ(j,c),mcL().filter(q=>q[5]>j[5]).length<2);}
/* cuánto pide */
const rnNorm=j=>{const c=S.mc.club;return ecAnual().base*suPe(j,c)/suSuma(c);};
function rnPide(j,i=1){
  const k=jk(j),e=edadJ(j),m=rnNorm(j),x=rnSl(j),c=m*(x?x[0]:1),L=(j[10]||[]).filter(r=>r[0]<S.year).slice(-2),cae=L.length&&Math.max(...L.map(r=>r[4]))-j[5]>=2,sube=e<=25&&L.length&&j[5]-L[0][4]>=3,ex=j[5]-S.teams[S.mc.club].lv,su=mrcLugar(mcL(),j)>0;
  let p=sube?Math.max(c*1.04,m*1.08):cae||e>=33?Math.min(c,m)*(e>=35?.75:.88):(c+m)/2*(1+Math.max(0,Math.min(.1,(ex-4)*.02)));if(su&&!sube)p*=.94;if(bqEs(k))p*=1.1;if(ctMitad())p*=1.06;
  p=Math.min(p,Math.max(m*1.2,c*.92)); // los aumentos no se van sumando sin fin
  p=mrcRed(p*(.97+hash(k+S.year)%7/100)*(rnHay()?RN_CL[i][1]:1));
  return{p,c,m,piso:p*(cae||e>=33?.78:.86),tx:cae?'Sabe que no viene en su mejor momento':e>=33?'A su edad quiere seguir y no se pone difícil':sube?'Creció mucho y lo sabe':ex>=6?'Es la figura y quiere cobrar como tal':p>=c*1.08?'Quiere ganar más que ahora':'Está cómodo y pide parecido a lo que gana'};
}
/* si quiere quedarse */
function rnQuiere(j){
  const k=jk(j),e=edadJ(j),Y=S.teams[S.mc.club],ex=j[5]-Y.lv,b=bqEs(k),F=[];if(rnE().sa[k])return{p:0,tx:'Ya arregló con otro club'};if(b===2)return{p:0,tx:'Pidió irse porque no juega'};
  if(b===1)F.push([-.4,'Quiere jugar más']);if(ex>6&&e<30)F.push([-Math.min(.6,(ex-6)*.06),'Quiere un club más grande']);
  if((S.mc.sal||[]).some(x=>x.k===k&&x.v==null))F.push([.08,'Se formó en el club']);if(j[3]===Y.p&&e>=30)F.push([.06,'Está en su casa']);if(mrcLugar(mcL(),j)===0)F.push([.04,'Es titular']);else if(e<=23)F.push([-.1,'Busca minutos']);
  const p=Math.max(.04,Math.min(.97,F.reduce((s,x)=>s+x[0],.9))),o=F.sort((x,y)=>Math.abs(y[0])-Math.abs(x[0]));return{p,F:o,tx:o.length?o[0][1]:'Está cómodo acá',no:(o.find(x=>x[0]<0)||[0,'Quiere cambiar de aire'])[1]};
}
const rnPuede=j=>{const k=jk(j),R=rnE();return(rnSl(j)||[])[3]!==S.year&&rnFin(j)-S.year<=1&&!S.se.fin&&!R.sa[k]&&R.no[k]!==S.year+mrcVentana().id;};
const rnDice=(O,j)=>{const q=rnQuiere(j).p;if(!q||O.s<O.piso)return 0;const g=O.s/O.pi;return g>=1?Math.min(.98,q+Math.min(.25,.35*Math.log2(g))):q*(.3+.7*(O.s-O.piso)/Math.max(1,O.pi-O.piso));};
// la charla va en ui.mrcO, como un fichaje, con rn:1: así la barra y los botones son los mismos. i: cuál de las tres cláusulas
function rnAbre(k,i=1){const j=mcJ(k);if(!j||!rnPuede(j))return null;const x=rnPide(j,i);return ui.mrcO={t:S.mc.club,k,rn:1,i,m:0,s:x.p,pi:x.p,piso:x.piso,va:2,dc:x,nu:1,r:{t:'habla'}};}
function rnCambia(i){const O=ui.mrcO,j=O&&O.rn&&mcJ(O.k);if(!j||!suEs()||O.i===i)return;const f=(rnHay()?RN_CL[i][1]/RN_CL[O.i][1]:1);O.i=i;O.pi=mrcRed(O.pi*f);O.piso*=f;O.s=mrcRed(O.s*f);}
function rnFirma(j,s,i,an){(S.mc.sl=S.mc.sl||{})[jk(j)]=[Math.round(s/rnNorm(j)*100)/100,S.year+an,rnMonto(j,i),S.year];const R=rnE();delete R.dj[jk(j)];}
function rnCierra(){
  const O=ui.mrcO,j=O&&O.rn&&mcJ(O.k);if(!j||!suEs()||!rnPuede(j))return;O.nu=1;const p=rnDice(O,j);
  if(Math.random()<p){const an=rnAnios(j);rnFirma(j,O.s,O.i,an);O.r={t:'rsi',y:S.year+an};}
  else if(O.s<O.pi&&O.va>0){O.va--;O.r.no=O.s<O.piso?'Por esa plata ni lo piensa':'Le parece poco';const p0=O.pi;if(O.s>=O.piso)O.pi=Math.min(p0,Math.max(O.s+mrcPasoDe(O.s),mrcRed(O.pi-(O.pi-O.s)*.4)));O.r.ig=O.pi===p0;}
  else{rnE().no[O.k]=S.year+mrcVentana().id;O.r={t:'rno',tx:O.s<O.pi?'Quería cobrar más':rnQuiere(j).no||rnQuiere(j).tx};}
  guardar();
}
/* a qué club se iría: el mejor que lo quiera y no sea el rival de siempre */
function rnClub(j,m,ab=2){
  const c=S.mc.club,Y=S.teams[c],C=Object.keys(S.jug).filter(t=>{const T=S.teams[t];return T&&t!==c&&T.filial!==c&&Y.filial!==t&&T.lv>=Y.lv-ab&&j[5]>=T.lv-5&&j[5]<=T.lv+9&&S.jug[t].length<30&&mrcPuedeIr(c,t,j)&&(!m||mrcCaja(t)>=m)&&!clasicoNombre(c,t);});
  if(!C.length)return null;const a=()=>C[Math.floor(Math.random()*C.length)],x=a(),y=a();return S.teams[x].lv>=S.teams[y].lv?x:y;
}
/* después de cada fecha */
function rnFecha(){
  const M=S.mc;if(!M||S.mj)return;const R=rnE();if(R.cp&&R.cp.f<S.se.fecha){const x=R.cp,j=mcJ(x.k);if(j&&rnVa())R.ido=[j[0],x.t,x.m,S.se.fecha];}
  if(ctMitad())for(const[j,im]of rnLista()){const k=jk(j);if(!im||R.sa[k]||R.dj[k]||Math.random()>(edadJ(j)>=33?.02:.045))continue;const t=rnClub(j,0,6);if(t){R.sa[k]=t;R.saf=[k,S.se.fecha];}}
  rnPagan(.011);
}
/* pagan una cláusula: una por año como mucho, y solo si vale la pena */
function rnPagan(p){
  const M=S.mc,R=rnE();if(R.cp||R.cy===S.year||!mrcVentana().ab||S.se.fin)return;
  const C=mcL().filter(j=>j[11]!==S.year&&!j[13]&&!bqSin(jk(j))&&!R.sa[jk(j)]&&!mrcQuedan(M.club,j)&&rnImp(j)).map(j=>{const m=rnCl(j),v=valorJ(j,M.club);return m?[j,m,Math.max(0,Math.min(1,(v/m-.3)/.5))*(edadJ(j)<=29?1:.35)]:null;}).filter(x=>x&&x[2]>0).sort((a,b)=>b[2]*b[1]-a[2]*a[1]).slice(0,6);
  for(const[j,m,w]of C){if(Math.random()>p*w)continue;const t=rnClub(j,m);if(!t)continue;R.cp={k:jk(j),t,m,f:S.se.fecha};R.cy=S.year;M.of=M.of.filter(o=>o.k!==jk(j));return;}
}
const rnCp=()=>{const x=!S.mj&&S.mc&&S.mc.rn&&S.mc.rn.cp;return x&&mcJ(x.k)&&S.teams[x.t]?x:null;};
function rnVa(){const R=rnE(),x=rnCp();delete R.cp;if(!x)return null;const j=mcJ(x.k);mrcMover(j,S.mc.club,x.t,x.m);return x;}
// para convencerlo: un cuarto más de sueldo y contrato nuevo
const rnSube=j=>mrcRed(rnNorm(j)*(rnSl(j)?rnSl(j)[0]:1)*1.25);
function rnConv(x=rnCp()){const j=mcJ(x.k),T=S.teams[x.t],Y=S.teams[S.mc.club],F=[];
  F.push([-Math.max(-.12,Math.min(.5,(T.lv-Y.lv)*.035)),T.lv>Y.lv+3?'Es un club más grande':'No es más club que el tuyo']);if(contClub(T.p)==='E'&&contClub(Y.p)!=='E')F.push([-.18,'Siempre quiso jugar en Europa']);if(j[3]===T.p&&T.p!==Y.p)F.push([-.12,'Vuelve a su país']);
  if((S.mc.sal||[]).some(s=>s.k===x.k&&s.v==null))F.push([.14,'Se formó en el club']);if(bqEs(x.k))F.push([-.3,'Quiere jugar más']);if(edadJ(j)>=30&&j[3]===Y.p)F.push([.12,'Está en su casa']);
  return{p:Math.max(.04,Math.min(.85,F.reduce((s,y)=>s+y[0],.55))),tx:F.sort((a,b)=>Math.abs(b[0])-Math.abs(a[0]))[0][1]};}
function rnQueda(){const x=rnCp();if(!x)return null;const j=mcJ(x.k),R=rnE();if(Math.random()<rnConv(x).p){rnFirma(j,rnSube(j),2,Math.max(rnAnios(j),1));delete R.cp;guardar();return true;}rnVa();return false;}
/* termina el año: antes de que cambie el número de la temporada */
function rnCierre(){
  const M=S.mc;if(!M||S.mj||!S.jug)return;const R=rnE();M.rni=[];if(R.cp)rnVa();
  for(const[j,im]of rnLista()){
    const k=jk(j),q=rnQuiere(j).p,t0=R.sa[k],se=t0||R.dj[k]||im||!q,B=S.jug[M.club];
    if(!se||mrcQuedan(M.club,j)){rnFirma(j,rnNorm(j),1,se?1:Math.min(3,rnAnios(j)));continue;}
    const t=t0&&S.teams[t0]&&S.jug[t0]?t0:rnClub(j,0,6)||rnClub(j,0,30);if(!t){rnFirma(j,rnNorm(j),1,1);continue;}
    B.splice(B.indexOf(j),1);j[1]=numLibre(S.jug[t],j[1]);j[11]=S.year+1;S.jug[t].push(j);M.vt=(M.vt||[]).filter(x=>x!==k);M.rni.push([j[0],t,j[5]]);
  }
  M.rn={no:{},dj:{},sa:{},cy:R.cy};if(M.rni.length){PLANT.clear();S.jugN=(S.jugN||0)+1;S.teams[M.club].lv=nivelJ(M.club);}
}
