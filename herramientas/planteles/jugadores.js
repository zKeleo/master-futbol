/* ---------- planteles ----------
   S.jug guarda, por club, una lista de jugadores: [nombre, dorsal, puesto (P/D/M/A), país, año en que nació, nivel, techo, partidos,
   goles, altura, temporadas]. Vienen en el paquete (equipo.pl); si un club no trae, se inventan. Las temporadas [[año, club, partidos,
   goles, nivel]…] se anotan solo para los clubes de tu país y para el que haya pasado por ahí. Una partida de antes de los planteles
   no tiene S.jug y sigue con los goleadores de siempre. El nivel del club ES el de sus jugadores (fuerzaJ: los once mejores por puesto). Lo que antes movía el nivel solo
   (evolucionar) ahora es a lo que el club apunta (t.ob): con eso y su caja (t.cj) sale a comprar, y el nivel queda en lo que consiguió. */
const PUESTO={P:'Arquero',D:'Defensa',M:'Volante',A:'Delantero'},PUESTOS=[['P','Arqueros'],['D','Defensas'],['M','Volantes'],['A','Delanteros']],ONCE={P:1,D:4,M:3,A:3};
const edadJ=j=>S.year-j[4];
const CONT_CLUB={};for(const[k,l]of Object.entries({S:'URU ARG BRA PAR CHI COL ECU PER BOL VEN',E:'ENG ESP ITA GER FRA POR NED BEL TUR SCO GRE SUI AUT DEN NOR SWE POL CZE CRO SRB UKR ROU SVK AZE HUN SVN CYP ISR BUL ARM FIN GIB BIH KAZ LVA AND LTU GEO ALB',N:'MEX USA CAN CRC GUA HON SLV PAN NCA JAM BLZ DOM HAI SUR TRI',F:'EGY MAR ALG TUN RSA NGA GHA CIV SEN COD SDN TAN ANG MTN GUI CMR LBY MLI MOZ TOG ZAM'}))l.split(' ').forEach(p=>CONT_CLUB[p]=k);
const contClub=p=>CONT_CLUB[p]||'A';
function apellidoJ(n,c){
  const w=n.split(' ');if(w.length<2||w.length>5)return n;if(/^(KOR|CHN|PRK|HKG|TPE|VIE)$/.test(c||''))return w[0].length>1?w[0]:n;
  if(/^(j[uú]nior|jr\.?|neto|filho|sobrinho)$/i.test(w[w.length-1]))return w.length>2?w.slice(-2).join(' '):n;
  let i=w.length-1;while(i>1&&/^(de|da|do|dos|das|del|la|las|los|van|der|den|von|di|el|al|bin|ben|mac|le|du|san|ter|ten)$/i.test(w[i-1]))i--;return w.slice(i).join(' ');
}
const fuerzaJ=L=>{let s=0,n=0;for(const p in ONCE){const x=L.filter(j=>j[2]===p).map(j=>j[5]).sort((a,b)=>b-a).slice(0,ONCE[p]);s+=x.reduce((a,b)=>a+b,0);n+=x.length;}return n?s/n:50;};
const nivelJ=t=>Math.max(1,Math.min(99,Math.round(fuerzaJ(S.jug[t])*10)/10));
// cambiar el nivel de un club a mano mueve a todos sus jugadores
function moverPlantel(t,d){d=Math.round(d);if(d)for(const j of S.jug[t]){j[5]=Math.max(1,Math.min(99,j[5]+d));j[6]=Math.max(j[5],Math.min(99,j[6]+d));}PLANT.clear();S.jugN=(S.jugN||0)+1;S.teams[t].lv=nivelJ(t);}
//VALOR
function plata(v){return v>=9.95e5?'US$ '+(v>=9.95e7?Math.round(v/1e6):(v/1e6).toFixed(1).replace('.',',').replace(',0',''))+' M':v>=1e4?'US$ '+Math.round(v/1e4)*10+' mil':'US$ '+Math.max(1,Math.round(v/1e3))+' mil';}
const valorJ=(j,tid)=>valorDe(j[5],j[6],edadJ(j),S.teams[tid]);
const NOM_ESP=['Álvaro,Hugo,Pablo,Marcos,Adrián,Javier,Sergio,Iker,Unai,Jorge,Raúl,Rubén,Iván,Miguel,Alejandro,Carlos,Dani,Mario,Víctor,Aitor,Gorka,Jon,Pau,Marc,Oriol,Arnau,Joan,Samuel,Nacho,Óscar,Izan,Alberto,Manu,Asier,Guillermo','García,Martínez,López,Sánchez,Pérez,Martín,Ruiz,Hernández,Jiménez,Moreno,Muñoz,Alonso,Gutiérrez,Navarro,Domínguez,Vázquez,Ramos,Gil,Serrano,Blanco,Molina,Morales,Ortega,Delgado,Castro,Ortiz,Rubio,Marín,Sanz,Iglesias,Garrido,Etxeberria,Agirre,Puig,Vidal,Ferrer,Soler,Roca,Pascual,Santana'].map(x=>x.split(','));
function nombreNuevo(p,r=Math.random){const br=p==='BRA',e=p==='ESP'?NOM_ESP:NOM_PAIS[p],N=e?e[0]:br?NOM_PT:NOM_ES,A=e?e[1]:br?APE_PT:APE_ES;return N[Math.floor(r()*N.length)]+' '+A[Math.floor(r()*A.length)];}
const numLibre=(L,d)=>{const u=new Set(L.map(j=>j[1]));if(d&&!u.has(d))return d;for(let i=2;i<99;i++)if(!u.has(i))return i;return 99;};
// un plantel inventado, siempre igual para el mismo club
function plantelInventado(t,year){
  const r=rng(hash(t.id+t.n+'pl')),L=[],sud=contClub(t.p)==='S'; // en Sudamérica los titulares son más veteranos: los jóvenes buenos se van

  for(const[p,n]of[['P',3],['D',8],['M',8],['A',6]])for(let i=0;i<n;i++){const tit=i<ONCE[p],gr=r()<.12?0:tit?(sud?1.5+Math.max(0,Math.min(4,(t.lv-45)/4)):3.3):sud?1+Math.max(0,Math.min(2,(t.lv-50)/10)):1.5,e=Math.min(37,17+Math.floor(gr+r()*r()*8+r()*12)),lv=Math.max(20,Math.min(96,Math.round(t.lv+1.5-(i<ONCE[p]?i*.8:ONCE[p]*.8+2+(i-ONCE[p])*1.4)+r()*2-1)));
    L.push([nombreNuevo(t.p,r),0,p,t.p,year-e,lv,e<27?Math.min(97,lv+Math.round((27-e)*r()*.9)):lv,Math.round(Math.max(0,e-18)*r()*28),0,null]);}
  L.sort((a,b)=>b[5]-a[5]).forEach((j,i)=>{j[1]=j[2]==='P'&&!L.some(x=>x[1]===1)?1:i+2;j[8]=Math.round(j[7]*(j[2]==='A'?.3:j[2]==='M'?.09:j[2]==='D'?.03:0));});return L;
}
function armarPlanteles(st){st.jug=st.jug||{};for(const t of Object.values(st.teams))if(!st.jug[t.id]||st.jug[t.id].length<11)st.jug[t.id]=[...(st.jug[t.id]||[]),...plantelInventado(t,st.year)].slice(0,26);for(const t of Object.values(st.teams))t.lv=Math.round(fuerzaJ(st.jug[t.id])*10)/10;}
// los que pueden hacer goles, con lo que pesa cada uno: puesto, nivel y si es titular
function plantelGol(tid){
  const k='j'+tid;let P=PLANT.get(k);if(P)return P;const L=S.jug[tid],top=Math.max(...L.map(j=>j[5])),B={P:0,D:1.1,M:3.6,A:10},n={};
  P=L.map((j,i)=>[j,i]).sort((a,b)=>b[0][5]-a[0][5]||a[1]-b[1]).map(([j,i])=>{const q=n[j[2]]=(n[j[2]]||0)+1,gol=j[7]>30?Math.min(1.7,.65+1.4*j[8]/j[7]*(j[2]==='A'?1.6:j[2]==='M'?4:12)):1;return{n:j[0],ap:apellidoJ(j[0],j[3]),j:i,w:(B[j[2]]||0)*(q<=ONCE[j[2]]?1:q<=ONCE[j[2]]*2?.28:.05)*Math.pow(1.09,j[5]-top)*gol};}).filter(x=>x.w>0).sort((a,b)=>b.w-a.w).slice(0,16);
  if(!P.length)P=[{n:L[0][0],ap:apellidoJ(L[0][0],L[0][3]),j:0,w:1}];PLANT.set(k,P);return P;
}
// al terminar la temporada: partidos y goles de cada uno
function anotarJugadores(){
  if(!S.jug)return;const G={},PJ={};
  for(const cid of[...Object.keys(S.se.ligas),...Object.keys(S.se.copas)])for(const[cl,a,b,ga,gb]of jugadosDe(cid)){PJ[a]=(PJ[a]||0)+1;PJ[b]=(PJ[b]||0)+1;if(!ga&&!gb)continue;const g=goles(cid,cl,a,b,ga,gb);[a,b].forEach((t,k)=>{const P=plantel(t,S.se.year);g[k].forEach(([x])=>{const q=t+'.'+P[x].j;G[q]=(G[q]||0)+1;});});}
  for(const tid in S.jug){const n=PJ[tid]||0,L=S.jug[tid],q={},mio=S.teams[tid]&&S.teams[tid].p===S.miPais;if(!n)continue;
    L.map((j,i)=>[j,i]).sort((a,b)=>b[0][5]-a[0][5]).forEach(([j,i])=>{const k=q[j[2]]=(q[j[2]]||0)+1,o=ONCE[j[2]],g=G[tid+'.'+i]||0;let pj=Math.round(n*(k<=o?.72+Math.random()*.24:j[2]==='P'?.06:k<=o*2?.3+Math.random()*.3:Math.random()*.18));pj=Math.min(n,Math.max(pj,Math.ceil(g*.7)));
      j[7]+=pj;j[8]+=g;if(mio||j[10]){(j[10]=j[10]||[]).push([S.se.year,tid,pj,g,j[5]]);if(j[10].length>14)j[10].shift();}});}
}
/* El mercado entre dos temporadas: cada uno cumple un año, mejora o baja, algunos se retiran; los clubes compran según cuánto les
   falta para su nivel y su plata; los huecos se llenan con juveniles. Deja en S.pases lo que se ve en el libro de pases. */
// idea de Trazado: uno de cada siete envejece más tarde (sale del nombre, no se guarda)
function dura(j){let h=7;for(const c of j[0]+j[4])h=(h*31+c.charCodeAt(0))%9973;return h%7?0:2+h%3;}
function mercadoJugadores(antes){
  const J=S.jug,az=Math.random,ids=Object.keys(J).filter(t=>S.teams[t]),P=[];
  const total={},sale={},llega={},nuevo=new Set(),RET=[],CAN=[],BAL={};
  for(const t of ids){J[t]=J[t].filter(j=>{const lg=dura(j),e0=edadJ(j)-(j[2]==='P'?3:0),e=e0>29?Math.max(29,e0-lg):e0,ul=j[10]&&j[10][j[10].length-1],bien=ul&&ul[0]===S.year-1?ul[2]>=20?1.25:ul[2]<8?.6:1:1;
      // una gran temporada de joven sube el techo
      if(e<23&&ul&&ul[0]===S.year-1&&ul[2]>=20&&j[5]>=S.teams[t].lv&&az()<(j[6]<86?.4:.25))j[6]=Math.min(97,j[6]+1);
      if(S.mc&&!S.mj&&typeof mcMio==='function'&&mcMio(t)&&edadJ(j)<=24&&j[5]<j[6]){/* los pibes de tu club ya crecieron durante el año: canPlantel y canJugo */}
      else if(e<27&&j[5]<j[6])j[5]+=Math.min(j[6]-j[5],Math.round((e<=20?1.7:e<=23?1.2:.8)*bien*(j[6]-j[5]>14?2:1)*(j[5]>=88?.8:1)*az()*1.6));
      else if(e>=30)j[5]-=Math.round((e>=35?3.6:e>=33?2.8:1.6)*az());else if(az()<.3)j[5]+=az()<.5?1:-1;
      j[5]=Math.max(18,Math.min(97,j[5]));if(e>=27||j[6]<j[5])j[6]=j[5];
      const er=edadJ(j)-lg,se=er>=34&&az()<(er-33)*.13+(j[5]<S.teams[t].lv-8?.25:0);if(se)RET.push([j[0],j[2],edadJ(j),t,j[7],j[8],Math.max(j[5],...(j[10]||[]).map(r=>r[4])),j[1]]);return !se;});
    total[t]=J[t].reduce((s,j)=>s+valorJ(j,t),0);const T=S.teams[t];T.cj=Math.min(total[t]*.35+2e5,(T.cj==null?total[t]*.2:T.cj*.8)+total[t]*.09+4e4);}
  const pozo=[];for(const t of ids)for(const j of J[t])(pozo[j[5]]=pozo[j[5]]||[]).push([t,j]);
  for(const t of shuffle(ids.slice())){const T=S.teams[t],L=J[t],ob=T.ob==null?T.lv:T.ob,dif=ob-fuerzaJ(L);let n=Math.round(1.4+dif*.55+gauss()*1.1);n=Math.max(L.length<22?2:0,Math.min(6,n));
    for(let k=0;k<n;k++){
      // el puesto que más lejos está de lo que pide el club
      let pu='M',peor=-99;for(const p in ONCE){const x=L.filter(j=>j[2]===p).map(j=>j[5]).sort((a,b)=>b-a).slice(0,ONCE[p]),f=ob-(x.reduce((a,b)=>a+b,0)+(ONCE[p]-x.length)*(ob-12))/ONCE[p]+az()*3;if(f>peor){peor=f;pu=p;}}
      let b=null;for(let i=0,cu=T.lv>=80?150:T.lv>=70?80:46;i<cu;i++){const lv=Math.round(ob-1.5+az()*(4+Math.max(0,dif))),z=pozo[lv];if(!z||!z.length)continue;const[f,j]=z[Math.floor(az()*z.length)],F=S.teams[f],e=edadJ(j);
        if(j[2]!==pu||f===t||nuevo.has(j)||(sale[f]||0)>=4||J[f].length<20||F.filial===t||T.filial===f)continue;
        // el que llegó hace poco se queda, y a otro continente se va el que da un salto, el que vuelve a su país o el que sigue la plata
        if(j[11]&&S.year-j[11]<3&&!(F.lv>T.lv+2))continue;const mc=contClub(F.p)===contClub(T.p);if(!mc&&!(contClub(T.p)==='E'&&T.lv>=60)&&!/^(KSA|USA|MEX|QAT|UAE|JPN|CHN)$/.test(T.p)&&j[3]!==T.p)continue;
        const sube=F.lv<T.lv-1.5,sobra=F.lv>T.lv+2&&j[5]<F.lv-3&&j[6]<F.lv,vuelve=e>=31&&j[3]===T.p&&F.p!==T.p;if(!sube&&!sobra&&!vuelve)continue;if(clasicoNombre(f,t)&&az()<.95)continue;
        const v=valorJ(j,f)*(e>=33?.3:.8+az()*.5);if(v>T.cj||(v>6e7&&az()<.6)||(v>1.3e8&&az()<.7))continue;
        const pt=(F.p===T.p?3:mc?1.4:0)+(j[3]===T.p?1.6:0)+(vuelve?3:0)+(contClub(T.p)==='E'&&contClub(F.p)==='S'&&e<27?2:0)+(e<27?.6:0)+(e<28&&j[5]>F.lv+5?4+(contClub(T.p)==='E'?2:0):0)+az()*3;if(!b||pt>b.pt)b={pt,f,j,v,e};}
      if(!b)continue;const{f,j,v,e}=b;J[f].splice(J[f].indexOf(j),1);sale[f]=(sale[f]||0)+1;nuevo.add(j);j[11]=S.year;if(j[10]==null)j[10]=null;j[1]=numLibre(L,j[1]);L.push(j);
      const c=az()<(e>=32?.45:.07)?0:Math.round(v/5e4)*5e4||5e4;BAL[t]=BAL[t]||[0,0];BAL[t][1]+=c;BAL[f]=BAL[f]||[0,0];BAL[f][0]+=c;T.cj-=c;S.teams[f].cj=(S.teams[f].cj||0)+c*.85;P.push([j[0],j[2],e,f,t,c,j[1]]);}
  }
  for(const t of ids){const T=S.teams[t],L=J[t],ob=T.ob==null?T.lv:T.ob;
    for(const[p,m]of[['P',3],['D',8],['M',8],['A',5]]){let n=L.filter(j=>j[2]===p).length;while(n++<m)CAN.push([juvenil(L,T,p,ob),t]);}
    if(az()<.6)CAN.push([juvenil(L,T,'DMMAA'[Math.floor(az()*5)],ob),t]);
    while(L.length>30){let k=-1;L.forEach((j,i)=>{if(edadJ(j)>21&&L.filter(x=>x[2]===j[2]).length>(j[2]==='P'?2:6)&&(k<0||j[5]<L[k][5]))k=i;});if(k<0)break;L.splice(k,1);}
    // el trabajo del año (entrenador, preparación, momento del club) empuja un poco a todo el plantel hacia donde apunta
    const g=ob-fuerzaJ(L),a=Math.sign(g)*Math.min(Math.abs(g)*.6,2.2);for(const j of L){const d=Math.floor((a>0&&(j[5]>=88||edadJ(j)>=31)?a*.25:a)+az());if(d){j[5]=Math.max(18,Math.min(97,j[5]+d));if(j[6]<j[5]||edadJ(j)>=27)j[6]=j[5];}}
    T.lv=nivelJ(t);delete T.ob;
  }
  PLANT.clear();
  // para el libro: los más caros que tocan a cada país, sin guardar los miles que no se miran
  P.sort((a,b)=>b[5]-a[5]);const c={},g=[];P.forEach((x,i)=>{const p=S.teams[x[3]].p,q=S.teams[x[4]].p,lim=k=>k===S.miPais?60:10;if(i<25||(c[p]||0)<lim(p)||(c[q]||0)<lim(q)){c[p]=(c[p]||0)+1;if(q!==p)c[q]=(c[q]||0)+1;g.push(x);}});
  const porP=(l,n,cl)=>{const c={};return l.filter(x=>{const p=S.teams[cl(x)].p;return(c[p]=(c[p]||0)+1)<=(p===S.miPais?n*2:n);});};
  RET.sort((a,b)=>b[6]*4+Math.min(b[4],600)/10-a[6]*4-Math.min(a[4],600)/10);CAN.sort((a,b)=>b[0][6]-a[0][6]||b[0][5]-a[0][5]);
  S.pases={y:S.year,l:g,niv:antes||{},n:P.length,r:porP(RET,3,x=>x[3]),c:porP(CAN,3,x=>x[1]).map(([j,t])=>[j[0],j[2],edadJ(j),t,j[6]]),b:Object.fromEntries(Object.entries(BAL).filter(([t])=>{const l=ligas().find(l=>l.teams.includes(t));return l&&l.tier===1;}).map(([t,x])=>[t,x.map(v=>Math.round(v/1e4)*1e4)]))};
}
// cantera: el club pone el punto de partida; las joyas dependen de lo futbolero que es el país y pueden salir de cualquier club
const TALENTO={BRA:3,ARG:3,URU:2.6,FRA:3,ESP:3,ENG:2.6,GER:2.4,POR:2.6,NED:2.4,ITA:2.2,BEL:1.8,CRO:1.8,COL:1.8,SEN:1.8,CIV:1.6,NGA:1.6,MAR:1.6,ECU:1.6,NOR:1.4,DEN:1.4,GHA:1.4,PAR:1.3,CHI:1.2,SRB:1.4,USA:1,JPN:1.2,KOR:1.1,MEX:1};
function juvenil(L,T,p,ob=T.lv){const e=17+Math.floor(Math.random()*3),lv=Math.max(18,Math.min(80,Math.round(ob-5-Math.random()*7))),joya=ob>=48&&Math.random()<.012*(TALENTO[T.p]||.6);
  let te=lv+3+Math.random()*6+(Math.random()<.08?5:0);if(joya)te=Math.max(te,81+Math.random()*15);if(te>90)te=90+(te-90)*.75;
  L.push([nombreNuevo(T.p),numLibre(L,30+Math.floor(Math.random()*20)),p,T.p,S.year-e,joya?Math.max(lv,Math.min(68,lv+4)):lv,Math.min(97,Math.round(te)),0,0,null]);return L[L.length-1];}
/* lo que se ve */
const FRANJAS=new Set('Peñarol,Barcelona,Atlético de Madrid,Inter,Milan,Juventus,Newcastle United,Racing Club,Estudiantes,San Lorenzo,Grêmio,Botafogo,Atlético Mineiro,Real Sociedad,Athletic Club,Betis,Atalanta,Sunderland,Rayados,Monterrey,Chivas,Guadalajara,PSV,Porto,Alianza Lima,Junior,River Plate Montevideo'.split(','));
let camN=0;
function camiseta(tid,num,arq,w=44){
  const t=S.teams[tid],[a,b]=colores(t),c1=arq?'#2E9E6B':a,c2=arq?'#2E9E6B':b,k='cam'+(++camN),D='M17 6 L6 13 L11 25 L16 22.5 V46 H44 V22.5 L49 25 L54 13 L43 6 C40 10.5 35.5 12.5 30 12.5 S20 10.5 17 6Z';
  const f=arq?'':FRANJAS.has(t.n)?[8,17.5,27.5,37.5,47].map(x=>`<rect x="${x}" width="5" height="50" fill="${c2}"/>`).join(''):`<path d="M5 12L11 26 16 23V6z M55 12L49 26 44 23V6z" fill="${c2}"/>`;
  return`<svg class="cam" width="${w}" height="${Math.round(w*.84)}" viewBox="3 4 54 45" aria-hidden="true"><defs><clipPath id="${k}"><path d="${D}"/></clipPath></defs><path d="${D}" fill="${c1}"/><g clip-path="url(#${k})">${f}</g><path d="${D}" fill="none" stroke="#F2F4F8" stroke-width="1.6" stroke-linejoin="round"/><text x="30" y="38" text-anchor="middle" fill="#fff" stroke="#0B1530" stroke-width="5" stroke-linejoin="round" paint-order="stroke">${num||''}</text></svg>`;
}
function vPlantel(tid){
  const L=S.jug[tid].map((j,i)=>[j,i]).sort((a,b)=>b[0][5]-a[0][5]||edadJ(a[0])-edadJ(b[0]));
  let h=`<div class="jf enc"><span></span><span>${L.length} jugadores valen ${plata(L.reduce((s,[j])=>s+valorJ(j,tid),0))}</span><span class="r">Edad</span><span class="r">Nivel</span><span class="r">Valor</span></div>`;
  for(const[p,n]of PUESTOS){const l=L.filter(x=>x[0][2]===p);if(l.length)h+=`<h3 class="jf-t">${n}</h3>`+l.map(([j,i])=>`<button class="jf" data-act="jugador" data-id="${tid}" data-i="${i}"><span class="d">${j[1]||''}</span><span class="no">${esc(j[0])}</span><span class="r e">${edadJ(j)}</span><span class="nv">${j[5]}</span><span class="r">${plata(valorJ(j,tid))}</span></button>`).join('');}
  return h;
}
function pJugador(tid,i){
  const j=S.jug[tid]&&S.jug[tid][i];if(!j)return pEquipo(tid);const T=S.teams[tid],e=edadJ(j),R=(j[10]||[]).slice().reverse(),sp=R.reduce((s,r)=>s+r[2],0),sg=R.reduce((s,r)=>s+r[3],0),pais=PAISES[j[3]]||'';
  const act=S.se.fecha&&!S.se.fin?golesDe(tid,i):null;
  const fila=(a,b,p,g,n)=>`<tr><td><span class="cl">${b?dot(b):''}${esc(a)}</span></td><td class="r">${p}</td><td class="r">${g}</td><td class="r">${n}</td></tr>`;
  return`<div class="jg">${camiseta(tid,j[1],j[2]==='P',86)}<div><h1>${esc(j[0])}</h1><p>${PUESTO[j[2]]}, ${e} años<br>${[pais,j[9]?(j[9]/100).toFixed(2).replace('.',',')+' m':''].filter(Boolean).map(esc).join(', ')}</p></div><button class="cerrar" data-act="cerrar" aria-label="Cerrar">×</button></div>
<div class="jd"><div><b>${j[5]}</b><span>nivel</span></div><div><b>${teTx(j,tid)}</b><span>puede llegar a</span></div><div><b>${plata(valorJ(j,tid))}</b><span>vale hoy</span></div></div>
<table class="tt"><thead><tr><th>${R.length||act?'En tu partida':'Su carrera'}</th><th class="r">PJ</th><th class="r">Goles</th><th class="r">Nivel</th></tr></thead><tbody>${act?fila(S.se.year+' '+T.n,tid,'',act.g,j[5]):''}${R.map(r=>fila(r[0]+' '+nombre(r[1]),r[1],r[2],r[3],r[4])).join('')}${j[7]-sp>0||!R.length?fila(R.length||act?'Antes de tu partida':'Hasta hoy, en liga','',j[7]-sp,j[8]-sg,''):''}</tbody></table>
<button class="btn jg-v" data-act="alPlantel" data-id="${tid}">${dot(tid)} Plantel de ${esc(T.n)}</button>`;
}
// goles de un jugador en lo que va de la temporada
function golesDe(tid,i){let g=0;for(const cid of[...Object.keys(S.se.ligas).filter(k=>S.se.ligas[k].teams.includes(tid)),...Object.keys(S.se.copas)])for(const[cl,a,b,ga,gb]of jugadosDe(cid)){if(a!==tid&&b!==tid)continue;const k=a===tid?0:1;if(!(k?gb:ga))continue;const P=plantel(tid,S.se.year);goles(cid,cl,a,b,ga,gb)[k].forEach(([x])=>{if(P[x].j===i)g++;});}return{g};}
const FLE='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
function vPases(){
  const X=S.pases,ps=[...new Set(X.l.flatMap(x=>[x[3],x[4]]).map(t=>S.teams[t]&&S.teams[t].p).filter(Boolean))].sort((a,b)=>(b===S.miPais)-(a===S.miPais)||ORDEN.indexOf(a)-ORDEN.indexOf(b)),v=ui.lpP==='TODOS'||ps.includes(ui.lpP)?ui.lpP:ps[0]||'TODOS',tb=X.r&&ui.lpT==='ret'?'ret':'pas',es=t=>S.teams[t]&&(v==='TODOS'||S.teams[t].p===v);
  const cab=`<div class="lp-cab"><div><h1>Libro de pases</h1><p class="sub">Entre la temporada ${X.y-1} y la ${X.y}</p></div>${X.r?`<div class="seg mc-pasos"><button data-act="lpTab" data-v="pas" aria-pressed="${tb==='pas'}">Pases</button><button data-act="lpTab" data-v="ret" aria-pressed="${tb==='ret'}">Retiros y cantera</button></div>`:''}</div><div class="chips linea">${ps.length>1?[ps[0],'TODOS',...ps.slice(1)].map(p=>chip('lpPais',p,p==='TODOS'?'Todo el mundo':PAISES[p],p===v)).join(''):''}</div>`;
  const cl=t=>`<button data-act="equipo" data-id="${t}" aria-label="${esc(nombre(t))}">${dot(t)}</button>`;
  if(tb==='ret'){
    const R=X.r.filter(x=>es(x[3])),C=X.c.filter(x=>es(x[3])),g=R[0],fi=(t,n,s,q)=>`<div class="sv2">${cl(t)}<span class="no"><b>${esc(n)}</b><small>${s}</small></span><b class="num">${q}</b></div>`;
    return cab+`<div class="lp3 ig"><section class="lp-es"><h2>Se va un grande</h2>${g?`${camiseta(g[3],g[7]||'',g[1]==='P',78)}<h3>${esc(g[0])}</h3><p>Se retira a los ${g[2]} en ${esc(nombre(g[3]))}</p><div class="lp-tri"><span><b class="num">${g[4]}</b>partidos</span><span><b class="num">${g[5]}</b>goles</span><span><b class="num">${g[6]}</b>mejor nivel</span></div>`:'<p>Este año no se retiró nadie.</p>'}</section>
<section class="pp"><h2 class="h2d">También se retiran<small>Partidos</small></h2>${R.slice(1,ui.lpMas?20:5).map(x=>fi(x[3],x[0],`${PUESTO[x[1]]}, ${x[2]} años`,x[4])).join('')||'<p class="nota">Nadie más.</p>'}</section>
<section class="pp"><h2 class="h2d">Suben de la cantera<small>Puede llegar a</small></h2>${C.slice(0,ui.lpMas?20:4).map(x=>fi(x[3],x[0],`${PUESTO[x[1]]}, ${x[2]} años`,x[4])).join('')||'<p class="nota">No subió nadie.</p>'}</section></div>${(R.length>5||C.length>4)&&!ui.lpMas?'<button class="btn lp-mas" data-act="lpMas">Ver más</button>':''}`;
  }
  const de=X.l.filter(x=>es(x[3])||es(x[4])),T=de[0]&&de[0][5]?de[0]:null,l=de.slice(T?1:0,ui.lpMas?60:T?5:9),f=t=>S.teams[t]&&S.teams[t].p===v;
  const B=X.b?Object.entries(X.b).filter(([t])=>es(t)).sort((a,b)=>Math.max(...b[1])-Math.max(...a[1])).slice(0,5):[],mx=Math.max(1,...B.flatMap(x=>x[1]));
  const cuentas=B.length?`<section class="pp"><h2>Cuentas del año</h2><div class="lp-ley"><span><i class="ve"></i>Vendió</span><span><i class="ga"></i>Gastó</span></div>${B.map(([t,[a,b]])=>`<div class="lp-b">${cl(t)}<span><i class="ve" style="width:${a/mx*100}%"></i><i class="ga" style="width:${b/mx*100}%"></i></span><b class="num ${a>=b?'sb':'bj'}">${a>=b?'+':'−'}${plata(Math.abs(a-b)).replace('US$ ','')}</b></div>`).join('')}</section>`:'';
  return cab+`<div class="lp3">${T?`<section class="lp-es"><h2>El pase del año</h2><div class="lp-v">${camiseta(T[3],T[6]||'',T[1]==='P',60)}<span class="fl">${FLE}</span>${camiseta(T[4],T[6]||'',T[1]==='P',60)}</div><h3>${esc(T[0])}</h3><b class="lp-pl">${plata(T[5])}</b><p>${PUESTO[T[1]]}, ${T[2]} años. De ${esc(nombre(T[3]))} a ${esc(nombre(T[4]))}</p></section>`:''}
<section class="pp"><h2>${T?'Los que siguen':'Los más caros'}</h2>${l.map(([n,p,e,a,b,c])=>`<div class="ps"><span class="no"><b>${esc(n)}</b><small>${PUESTO[p]}, ${e} años</small></span>${cl(a)}<span class="fl">${FLE}</span>${cl(b)}<span class="num">${c?plata(c):'Libre'}</span></div>`).join('')||'<p class="nota">No hubo más pases.</p>'}${de.length>l.length+1&&!ui.lpMas?'<button class="btn lp-mas" data-act="lpMas">Ver más pases</button>':''}</section>${cuentas}</div>`;
}
