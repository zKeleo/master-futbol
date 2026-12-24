/* ---------- Mi jugador: la selección ----------
   Cuatro veces por año hay doble fecha. Si estás entre los mejores de tu país en tu puesto, te convocan (M.sl): amistosos, eliminatorias, copa del continente o Mundial (mimundial.js), con el mismo
   motor, las mismas jugadas y las mismas pantallas que en tu club. Mientras dura, la selección ocupa el lugar del club: S.mc es la de tu país y
   M.sl.c guarda lo del club (con tu técnico, tu hinchada y tus números del año), que vuelve igual al terminar. Las selecciones existen en S.teams y
   S.jug solo ese rato ('sel:URU').
   M.sl: {k ('am' amistosos, 'el' eliminatorias, 'rep' repechaje, 'cc' copa del continente, 'mu' Mundial), w (ventana del ciclo), p (país), n (número), L (los convocados), ps:[{r (rival), id, loc, d (día), L (sus jugadores), res, g}], i (cuál toca), c, le}
   M.se: {pj...: lo jugado (an), tec, hin, nu, ve (convocatorias), ri (últimos rivales)} */
const SL_ID=p=>'sel:'+p,SL_Q=[3,2,3,2,2,3,2,2,2,2]; // cuántos se llevan de cada puesto: 23
const slN=p=>NACION[p]||PAISES[p]||p;
// el nivel de una selección cuando en la partida casi no hay jugadores de ese país (medido con el paquete Mundo)
const SL_NV=Object.fromEntries('ENG90,ESP90,FRA90,BRA88,GER87,POR87,ARG87,NED86,ITA86,BEL85,CRO84,NOR84,MAR84,USA83,SEN83,DEN83,TUR83,COL82,KSA79,ALG82,JPN82,SUI82,MEX82,SWE82,AUT81,ECU81,NGA81,URU81,POL81,GRE81,SCO81,KOR81,UKR80,CIV80,SRB80,CZE79,CAN79,BIH79,PAR78,CMR78,HUN78,WAL78,CHI78,EGY78,COD77,GEO77,KOS77,SVK76,IRL76,MLI76,MNE76,TUN76,BFA76,AUS76,GHA76,SVN76,RUS78,ISL75,ALB75,RSA74,ROU74,PAN74,VEN74,ISR74,IRN74,NIR74,GUI73,CRC73,CPV73,QAT73,FIN72,PER72,UAE72,UZB72,IRQ72,ANG71,GAB71,ARM71,BUL70,SUR70,JAM70,JOR70,HON70,DOM70,GNB70,CUW70,GAM69,MKD69,IDN69,BOL69,NZL68,HAI68,CHN68,SYR67,SLV66,GUA65,THA64,ZAM64,TAN64,TRI64,IND60,NCA63'.split(',').map(x=>[x.slice(0,3),+x.slice(3)]));
const slNv0=p=>SL_NV[p]||{E:66,S:70,N:58,F:63,A:57,O:48}[SEL_CONF[p]]||55;
// con un paquete chico faltan los que juegan en otros continentes: a las inventadas se les baja lo mismo que les falta, en promedio, a las que sí están
let SL_DE=0,SL_FU={};const slNivel=p=>slNv0(p)+SL_DE;
const slFechas=()=>{const T=S.se.total;return(T>=12?[.2,.42,.64,.84]:[.5]).map(x=>Math.max(1,Math.min(T-1,Math.round(T*x))));};
function slPorPais(){const o={};for(const t in S.jug)if(!t.startsWith('sel:'))for(const j of S.jug[t])if(!j[13]&&edadJ(j)<=36)(o[j[3]]=o[j[3]]||[]).push(j);
  SL_DE=0;SL_FU={};const L=Object.keys(o).filter(p=>SL_NV[p]&&o[p].length>=40).map(p=>slFuerza(p,o)-SL_NV[p]);SL_DE=L.length?mjLim(L.reduce((a,b)=>a+b,0)/L.length,-15,6):0;return o;}
// los que faltan se inventan, siempre los mismos durante cuatro años
function slInventa(p){
  const y=Math.floor(S.year/4)*4,r=rng(hash('sel'+p+y)),nv=slNivel(p),R=[];
  SL_Q.forEach((n,pu)=>{for(let i=0;i<n;i++){const l=Math.round(nv+1.5-i*2.6+(r()-.5)*3);R.push([nombreNuevo(p,r),0,PU_L(pu),p,y-21-Math.floor(r()*9),l,l,0,0,null,[],0,''+pu]);}});return R;
}
const slLin=j=>PU_L(+puDe(j)[0]); // en qué línea va, según su puesto
// los 23 de un país. yo: [mi jugador, con cuánto me miran]
function slPlantel(p,O,yo){
  let L=(O[p]||[]).slice();if(L.length<40)L=L.concat(slInventa(p));const v=j=>yo&&j===yo[0]?yo[1]:j[5]-Math.max(0,edadJ(j)-33)*.8,V=new Set(),R=[];if(yo)L.push(yo[0]);L.sort((a,b)=>v(b)-v(a));
  const pone=j=>{if(V.has(jk(j)))return false;V.add(jk(j));R.push(j);return true;};
  SL_Q.forEach((n,pu)=>{for(const j of L){if(!n)break;if(+puDe(j)[0]===pu&&pone(j))n--;}for(const j of L){if(!n)break;if(slLin(j)===PU_L(pu)&&pone(j))n--;}});return R;
}
// los números: cada uno el suyo si está libre y es hasta el 26; manda el mejor
function slNumeros(L,nu){
  const u=new Set(),O=L.slice().sort((a,b)=>b[5]-a[5]),R=new Map();const libre=(a)=>{for(let i=a;i<27;i++)if(!u.has(i))return i;for(let i=2;i<27;i++)if(!u.has(i))return i;return 27;};
  const yo=L.find(j=>j[13]);if(yo&&nu){u.add(nu);R.set(yo,nu);}L.filter(j=>j[2]==='P'&&!R.has(j)).sort((a,b)=>b[5]-a[5]).forEach((j,i)=>{const n=[1,12,23].find(n=>!u.has(n))||libre(13);u.add(n);R.set(j,n);});
  for(const j of O)if(!R.has(j)&&j[1]>1&&j[1]<27&&!u.has(j[1])){u.add(j[1]);R.set(j,j[1]);}for(const j of O)if(!R.has(j)){const n=libre(j[13]?14:2);u.add(n);R.set(j,n);}
  return L.map(j=>{const x=j.slice(0,13);x[1]=R.get(j);x[2]=slLin(j);x[10]=[];if(j[13])x[13]=1;return x;});
}
const slFuerza=(p,O)=>(O[p]||[]).length<40?slNivel(p):SL_FU[p]=SL_FU[p]||fuerzaJ(slPlantel(p,O));
// cómo te ven: tu nivel, cómo venís jugando y si sos titular en tu club
function slMeVen(){
  const M=S.mj,A=M.an,n=A.nn,mi=A.mi/Math.max(1,S.mc.bal[0]*90);return mjJ()[5]+(n?mjLim((A.no/n-6.45)*4,-2.5,3)*Math.min(1,n/6):0)-(mi<.3?3:mi<.55?1:0)+(M.se&&M.se.an.pj>2?mjLim((M.se.tec-50)*.05,-1.5,1.5):0);
}
function slRivales(p,O){
  const co=SEL_CONF[p],yo=slFuerza(p,O),ya=(S.mj.se||{}).ri||[],R=[];
  // casi siempre de tu continente, y parejos
  const L=Object.keys(SEL_COL).filter(q=>q!==p&&NACION[q]).map(q=>{const f=slFuerza(q,O),c=SEL_CONF[q]===co;return[q,(ya.includes(q)?.02:1)*((c||f>yo-6?Math.exp(-Math.pow((f-yo)/(c?11:8),2)):0)+(c?.01:0)),c];});
  while(R.length<2){const c=Math.random()<.72,V=L.filter(x=>!R.includes(x[0])&&x[1]>0),W=V.filter(x=>x[2]===c),q=pvSorteo((W.length?W:V).map(x=>[x[0],x[1]]));if(!q)break;R.push(q);}return R;
}
function slConv(){ // después de cada fecha
  const M=S.mj;if(M.ret||M.sl||!SEL_COL[M.p])return;const F=slFechas(),q0=F.indexOf(S.se.fecha);if(q0<0)return;
  const ci=ciDe(),w=ciW(ci,S.year,F.length<4?1:q0);ciPasa(ci,w-1);const k=ciVentana(ci,w),afuera=()=>{ciPasa(ci,w);M.ver=k==='cc'||w===13?w===13?'mu':'cc':null;ui.torL=null;};M.ver=null;
  if(k==='no'||S.se.fecha>=S.se.total||tiFalta(mjK())>0)return afuera();
  const O=slPorPais(),yo=mjJ(),L=slPlantel(M.p,O,[yo,slMeVen()]);if(!L.includes(yo))return afuera();const N=slNumeros(L,M.se&&M.se.nu),R=k==='am'?slRivales(M.p,O):[];if(k==='am'&&R.length<2)return afuera();
  const e=M.se=M.se||{an:mjAnio(),tec:50,hin:45,nu:0,ve:0,ri:[],y0:S.year};e.nu=N.find(j=>j[13])[1];e.ve++;e.ri=[...e.ri,...R].slice(-5);const z=Math.random()<.5?1:0;ui.torL=null;
  M.sl={k,w,p:M.p,n:e.nu,L:N,i:0,ps:R.map((r,i)=>({r,id:SL_ID(r),loc:i?1-z:z,d:i?'Martes':'Jueves',L:slNumeros(slPlantel(r,O))}))};if(k!=='am')slOtro(O);
}
// en las eliminatorias y los torneos, el partido que sigue depende de cómo te fue
function slOtro(O){const s=S.mj.sl,x=ciProx(s);if(!x)return;O=O||slPorPais();s.ps.push({...x,id:SL_ID(x.r),L:slNumeros(slPlantel(x.r,O))});}
function slTeam(p,L){const id=SL_ID(p),c=SEL_COL[p];if(SEL_RAYAS.has(p))FRANJAS.add(slN(p));S.teams[id]={id,n:slN(p),p,lv:Math.round(fuerzaJ(L)*10)/10,base:50,c1:c[0],c2:c[1],loc:1,sel:1};S.jug[id]=L;return id;}
const slCambio=()=>{PLANT.clear();S.jugN=(S.jugN||0)+1;PV_CC=['',''];S.mj.pl=null;};
function slEntra(){ // la selección toma el lugar del club
  const M=S.mj,s=M.sl,e=M.se;if(s.c)return;const en=mjEn(),k=mjK();s.c={mc:S.mc,tec:M.tec,hin:M.hin,an:M.an};M.tec=e.tec;M.hin=e.hin;M.an=e.an;const t=slTeam(s.p,s.L);
  S.mc={dt:mjDT(t),club:t,plata:0,hasta:9999,cl:0,pide:{t:'',pos:99},conf:60,f:mjForma(t,M.pu),on:[],en:{},les:{},pg:[],al:{},gl:{},am:{},sus:{},inf:{},tr:{},pj:{},bal:[0,0,0,0],nov:[],his:[],can:[],fal:[]};
  for(const j of s.L)S.mc.en[jk(j)]=84+Math.floor(Math.random()*16);S.mc.en[k]=en;slCambio();
}
function slAbre(){ // el partido que toca, listo para empezar
  const s=S.mj.sl,x=s.ps[s.i];slEntra();if(s.i)for(const k in S.mc.en)S.mc.en[k]=Math.round(S.mc.en[k]+(100-S.mc.en[k])*(s.k==='mu'||s.k==='cc'?.5:.35));
  slTeam(x.r,x.L);slCambio();const t=S.mc.club;S.mc.pv={c:'sel'};pvCon(mjOnce);S.mc.pv=pvCon(()=>pvNuevo('sel',x.loc?t:x.id,x.loc?x.id:t,x.n?1:0));ui.pvf=null;ui.pvc=null;ui.tab='mcSem';
}
function slCierra(){ // terminó uno: lo que te dejó, sin tocar el campeonato
  const M=S.mj,s=M.sl,m=S.mc,p=m.pv,x=s.ps[s.i],k=mjK();delete m.pv;clearTimeout(tPv);
  mjPartido('sel',p,Math.sign(p.gm-p.gr));for(const q in p.en)if(q!==k&&m.en[q]!=null)m.en[q]=Math.max(20,Math.round(m.en[q]-15*pvJugo(p,q)/90));
  if(p.les.includes(k)){s.le=1+Math.floor(Math.pow(Math.random(),2)*9*ecMedico());m.les[k]=S.se.fecha+s.le+1;}
  x.res=[p.gm,p.gr];x.g=p.go.filter(g=>!g[0]&&g[1]===k).length;x.j=p.en[k]!=null?1:0;x.L=null;p.sx={k:s.k,d:x.d};if(s.k&&s.k!=='am'){ciAnota(s,x);p.sx.pen=x.pen;p.sx.camp=x.camp;s.i++;ui.torL=null;slOtro();}else s.i++;return p;
}
function slSale(){ // de vuelta al club
  const M=S.mj,s=M.sl,c=s.c;
  if(c){const k=mjK(),e=mcEn(k),u=M.se,J=s.ps.reduce((n,x)=>n+(x.j||0),0),G=s.ps.reduce((n,x)=>n+(x.g||0),0);u.tec=50+(M.tec-50)*.85;u.hin=45+(M.hin-45)*.9;u.an=M.an;
    S.mc=c.mc;M.tec=c.tec;M.hin=c.hin;M.an=c.an;if(J)M.hin=mjMueve(M.hin,J*.8+G*2);S.mc.en[k]=Math.min(100,Math.round(e+(100-e)*.45));
    if(s.le){S.mc.les[k]=S.se.fecha+s.le;M.leV=S.mc.les[k];if(s.le>=2)M.le={d:s.le};}}
  for(const t of Object.keys(S.teams))if(t.startsWith('sel:')){delete S.teams[t];delete S.jug[t];}M.sl=null;if(s.w!=null&&s.k)ciPasa(M.ci,s.w);slCambio();mjPone();
}
// si se pasa la fecha sin mirar, los partidos se juegan solos
function slSimula(){const s=S.mj.sl;while(s.i<s.ps.length){if(!s.c||!S.mc.pv)slAbre();pvSolo(S.mc.pv);slCierra();}slSale();}
function slSigue(){const s=S.mj.sl;ui.pvf=null;if(s.k&&s.k!=='am'){delete S.mc.pv;ui.tab='mjTor';return;} // a la tabla o a las llaves
  while(s.i<s.ps.length){slAbre();if(!S.mc.pv.mj.no)return;pvSolo(S.mc.pv);slCierra();} // te lesionaste en el primero: el otro lo jugás de afuera
  slSale();ui.tab='mcSem';}
const slEn=()=>!!(S.mj&&S.mj.sl&&S.mj.sl.c);
function slMira(){if(!slEn()||pvA()||ui.pvf)return;const s=S.mj.sl;if(s.k&&s.k!=='am'){if(ui.tab!=='inicio')ui.tab='mjTor';}else if(s.i>=s.ps.length){slSale();ui.tab='mcSem';}else if(ui.tab!=='inicio')ui.tab='mjConv';}
// el botón de la convocatoria y el de cada partido
function slIr(){const s=S.mj.sl;if(s.k&&s.k!=='am'&&!s.c){slEntra();ui.tab='mjTor';return;}slAbre();if(S.mc.pv.mj.no&&s.k&&s.k!=='am'){pvSolo(S.mc.pv);slCierra();ui.tab='mjTor';}}
/* --- la convocatoria: la lista es una hoja escrita por el técnico --- */
function vMjConv(){
  const M=S.mj,s=M.sl,n=slN(s.p),x=s.ps[s.i]||s.ps[0],id=SL_ID(s.p);if(!S.teams[id]){const c=SEL_COL[s.p];if(SEL_RAYAS.has(s.p))FRANJAS.add(n);S.teams[id]={id,n,p:s.p,lv:50,base:50,c1:c[0],c2:c[1],loc:1,sel:1};}
  const A=s.L.map(j=>apellidoJ(j[0],j[3])),nom=j=>{const a=apellidoJ(j[0],j[3]);return A.filter(q=>q===a).length>1&&j[0].trim().includes(' ')?j[0][0]+'. '+a:a;};
  const g=(t,q)=>`<div><h2>${t}</h2><ul>${s.L.filter(j=>j[2]===q).sort((a,b)=>(a[13]?1:0)-(b[13]?1:0)||b[5]-a[5]).map(j=>{const a=nom(j);return`<li class="${j[13]?'yo':''}${a.length>13?' l':''}">${esc(a)}</li>`;}).join('')}</ul></div>`;
  const pa=(x,i)=>{const r=x.res;return`<div class="sl-p${s.i===0||x===s.ps[s.i]?'':' ya'}"><b>${esc(slN(x.r))}</b><span>${r?`${r[0]>r[1]?'Ganaron':r[0]<r[1]?'Perdieron':'Empataron'} ${r[0]} a ${r[1]}`:`${x.d}, ${x.loc?'de local':'de visitante'}`}</span></div>`;};
  const v=M.se.ve,ci=M.ci,to=s.k==='mu'||s.k==='cc'?ci[s.k]:null,gr=to&&to.g[torGr(to,s.p)].eq.filter(q=>q!==s.p).map(slN),tx=to?`Grupo ${String.fromCharCode(65+torGr(to,s.p))}, con ${gr.slice(0,2).join(', ')} y ${gr[2]}`:s.k==='el'?`Estás en la lista de ${n} para las eliminatorias`:s.k==='rep'?`${n} se juega el Mundial en dos partidos`:s.i?`Queda el partido del ${x.d.toLowerCase()}`:v>1?`Estás otra vez en la lista de ${n} para la doble fecha`:`El técnico de ${n} te vio y te quiere en la próxima doble fecha`;
  return`<div class="ptd sl"><div class="sl-y">${mjFig(M.c,id,s.n,{vb:'0 14 270 302',arq:!M.pu})}</div>
<div class="sl-d"><h1>${s.k==='mu'?'Vas al Mundial':to?`Vas a la ${to.n.replace(/ \d+$/,'')}`:s.i?'Con la selección':'Te convocaron'}</h1><p>${esc(tx)}</p>
<div class="sl-h">${g('Arqueros','P')}${g('Defensas','D')}${g('Volantes','M')}${g('Delanteros','A')}</div>
<div class="sl-f">${to?`<div class="sl-p"><b>${esc(to.n)}</b><span>Primero, ${esc(slN(x.r))}</span></div>`:(s.k==='el'?[0,1].map(i=>{const f=ci.fx[2*ci.V.indexOf(s.w)+i].find(f=>f.includes(s.p));return{r:f[0]===s.p?f[1]:f[0],loc:f[0]===s.p,d:i?'Martes':'Jueves'};}):s.ps).map(pa).join('')}${mjBoton('mjIrS',s.i?`Jugar contra ${esc(slN(x.r))}`:'Ir con la selección')}</div></div></div>`;
}
// en Mi carrera: la camiseta de tu país y lo que hiciste con ella
function slCarrera(){
  const M=S.mj,e=M.se,A=e&&(slEn()?M.an:e.an);if(!A||!A.pj)return'';const[a,b]=SEL_COL[M.p],D='M17 6 L6 13 L11 25 L16 22.5 V46 H44 V22.5 L49 25 L54 13 L43 6 C40 10.5 35.5 12.5 30 12.5 S20 10.5 17 6Z',ar=!M.pu;
  const cam=`<svg class="cam" width="50" height="42" viewBox="3 4 54 45" aria-hidden="true"><defs><clipPath id="slc"><path d="${D}"/></clipPath></defs><path d="${D}" fill="${ar?'#2E9E6B':a}"/>${!ar&&SEL_RAYAS.has(M.p)?`<g clip-path="url(#slc)">${[8,17.5,27.5,37.5,47].map(x=>`<rect x="${x}" width="5" height="50" fill="${b}"/>`).join('')}</g>`:''}<path d="M17 6C20 10.500 24.500 12.500 30 12.500S40 10.500 43 6L40.500 5C38 8.300 34.500 9.800 30 9.800S22 8.300 19.500 5Z" fill="${b}"/><path d="${D}" fill="none" stroke="#F2F4F8" stroke-width="1.600" stroke-linejoin="round"/><text x="30" y="38" text-anchor="middle" style="font:800 20px/1 var(--tit)" fill="#fff" stroke="#0B1530" stroke-width="3.500" stroke-linejoin="round" paint-order="stroke">${e.nu}</text></svg>`;
  const n=slN(M.p);return`<div class="ca-u ca-sl" role="button" tabindex="0" data-act="mjTorV">${cam}<div><b class="${n.length>12?'l':''}">Con ${esc(n)}</b><small>${e.tit&&e.tit.length?`Campeón: ${esc(e.tit.slice(-1)[0][1])} ${e.tit.slice(-1)[0][0]}`:`${A.pj} ${mjPl(A.pj,'partido','partidos')}, ${A.g} ${mjPl(A.g,'gol','goles')}`}</small></div></div>`;
}
