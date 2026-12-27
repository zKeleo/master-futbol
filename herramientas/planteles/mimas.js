/* ---------- lo que un paquete puede sumar ----------
   Datos opcionales de clubes, jugadores, torneos y países (la lista está en formato.md). Regla: el que no los trae queda exactamente como siempre, sin gastar ni un número al azar de más.
   Club: ropa {m,sh,so} (mangas, pantalón y medias), k2 (la suplente), tela y tela2 (imagen de la camiseta), info.dt, pres, socios, hin, plata, ins. Jugador: el lugar 12 del paquete, que en la partida es j[14].
   Torneo: logo, col, metal, imp, tramo. País: S.fichas[código] = {ban, img, c1, c2, k, m, sh, so, nom, plata, tal, conf, nv}. Ajustes: cambios, mercado.
   Las imágenes van a la misma caja que los escudos y en la partida queda 'db'. Sus claves: t1~1 y t1~2 (telas), c~liga (logo), p~TIZ (bandera). El ~ no puede estar en un id, así que no se pisan. */

/* ---- limpiar ----  lo usan la entrada de paquetes de afuera (paqLimpia), el creador y las partidas viejas: arma cosas nuevas copiando solo lo conocido */
const msHex=v=>typeof v==='string'&&HEX.test(v)?v.toLowerCase():undefined,msPropio=(o,k)=>Object.prototype.hasOwnProperty.call(o,k),MS_INS=['pre','can','med','fis'];
const msVacio=o=>Object.keys(o).length?o:null;
function msEstilo(k){const m=typeof k==='string'&&/^([a-z])(?::#?([0-9a-f]{3}|[0-9a-f]{6}))?$/i.exec(k);return m&&msPropio(KIT_P,m[1])?m[1]+(m[2]?':'+m[2].toLowerCase():''):undefined;}
function msRopa(o){o=paqObj(o);const r={};for(const k of['m','sh','so']){const c=msHex(o[k]);if(c)r[k]=c;}return msVacio(r);}
function msKit2(o){o=paqObj(o);const c1=msHex(o.c1);if(!c1)return null;const k=msEstilo(o.k);return{c1,c2:msHex(o.c2)||c1,...(k?{k}:{}),...msRopa(o)};}
function msInfo(I,r,T){I=paqObj(I);for(const k of['dt','pres']){const x=T(I[k],30);if(x)r[k]=x;}for(const[k,a,b]of[['socios',0,5e6],['hin',100,25e4],['plata',1e5,2e9]]){const x=paqN(I[k],a,b,0);if(x)r[k]=x;}
  const n={},q=paqObj(I.ins);for(const k of MS_INS){const x=paqN(q[k],1,5,0);if(x)n[k]=x;}if(msVacio(n))r.ins=n;return r;}
function msJx(o,an){o=paqObj(o);const r={};if(paqDe(o.pie,['D','I','A']))r.pie=o.pie;for(const[k,a,b]of[['con',an,an+10],['cl',0,2e9],['su',1e3,5e8],['val',1e3,1e9],['car',0,15]]){const x=paqN(o[k],a,b,null);if(x!==null)r[k]=x;}return msVacio(r);}
function msComp(c,d){const col=msHex(c.col);if(col)d.col=col;if(paqDe(c.metal,['oro','plata','bronce']))d.metal=c.metal;const i=paqN(c.imp,1,5,0);if(i)d.imp=i;
  if(c.type==='copa'&&Array.isArray(c.tramo)&&c.tramo.length===2){const a=paqN(c.tramo[0],0,95,0),b=paqN(c.tramo[1],0,100,100);if(b-a>=5&&(a||b<100))d.tramo=[a,b];}return d;}
function msFicha(f){
  f=paqObj(f);const r={},b=paqObj(f.ban),c=paqLis(b.c,3).map(msHex).filter(Boolean);if(c.length>1)r.ban={d:paqDe(b.d,['h','v','d'])||'h',c};if(typeof f.img==='string'&&f.img)r.img=f.img;
  const c1=msHex(f.c1),k=msEstilo(f.k);if(c1){r.c1=c1;r.c2=msHex(f.c2)||c1;}if(k)r.k=k;Object.assign(r,msRopa(f));if(typeof f.nom==='string'&&/^[A-Z]{3}$/.test(f.nom))r.nom=f.nom;
  for(const k of['plata','tal']){const x=paqN(f[k],1,5,0);if(x)r[k]=x;}if(paqDe(f.conf,['S','E','N','F','A','O']))r.conf=f.conf;const n=paqN(f.nv,40,95,0);if(n)r.nv=n;return msVacio(r);
}
// las fichas de los países que estén en ps; id: cómo se llama ahora cada código (paqLimpia cambia los raros)
function msFichas(o,ps,id=p=>p){const r={};o=paqObj(o);for(const p of Object.keys(o).slice(0,PAQ_LIM.paises)){const q=id(p);if(!q||!msPropio(ps,q))continue;const f=msFicha(o[p]);if(f)r[q]=f;}return msVacio(r);}
function msConfig(F,cf){const n=paqN(F.cambios,1,9,0);if(n&&n!==5)cf.cambios=n;if(paqDe(F.mercado,['siempre','inicio']))cf.mercado=F.mercado;return cf;}
// todas las imágenes de un paquete: [dónde está, en qué campo]
const msImagenes=pk=>[...pk.equipos.flatMap(t=>['escudo','tela','tela2'].filter(k=>t[k]).map(k=>[t,k])),...pk.competiciones.filter(c=>c.logo).map(c=>[c,'logo']),...Object.values(pk.fichas||{}).filter(f=>f.img).map(f=>[f,'img'])];

/* ---- las imágenes ----  se muestran con una dirección corta (blob:), que se arma una vez: una cancha con 22 camisetas de tela no repite 22 veces la imagen */
const MS_U=new Map(),msSrc=(v,k)=>v==='db'?ESC[k]||'':typeof v==='string'&&v.length<2e6&&SEG_IMG.test(v)?v:'';
function msUrl(s){
  let u=MS_U.get(s);if(u)return u;if(!SEG_IMG.test(s))return'';
  try{const b=atob(s.slice(s.indexOf(',')+1)),a=new Uint8Array(b.length);for(let i=0;i<a.length;i++)a[i]=b.charCodeAt(i);u=URL.createObjectURL(new Blob([a],{type:/^data:([^;]+)/.exec(s)[1]}));}catch(e){return'';}
  if(MS_U.size>300){for(const x of MS_U.values())URL.revokeObjectURL(x);MS_U.clear();}MS_U.set(s,u);return u;
}
// lo que esta partida tiene guardado en la caja de imágenes
function msClaves(st){const L=[];for(const id in st.teams){const t=st.teams[id];if(t.escudo==='db')L.push(id);if(t.tela==='db')L.push(id+'~1');if(t.tela2==='db')L.push(id+'~2');}for(const c of st.comps)if(c.logo==='db')L.push('c~'+c.id);for(const p in st.fichas||{})if(st.fichas[p].img==='db')L.push('p~'+p);return L;}
const msGuarda=(o,k,clave)=>{if(typeof o[k]==='string'&&SEG_IMG.test(o[k])){(ESC_NUEVOS=ESC_NUEVOS||{})[clave]=o[k];o[k]='db';}else delete o[k];};

/* ---- países ----  las tablas de siempre (selecciones, colores, nombres) se corrigen al entrar a la partida y se dejan como estaban al salir. Lo llama usarPaises */
let MS_V=[];
function msPaises(ps,f){
  for(const[o,k,v]of MS_V.reverse())if(v===undefined)delete o[k];else o[k]=v;MS_V=[];for(const k in FICHAS)delete FICHAS[k];const pon=(o,k,v)=>{MS_V.push([o,k,o[k]]);o[k]=v;};
  for(const p in f||{}){const x=f[p];if(!x||typeof x!=='object')continue;FICHAS[p]=x;if(x.conf&&SEL_CONF[p]!==x.conf)pon(SEL_CONF,p,x.conf);if(x.nv)pon(SL_NV,p,x.nv);if(!SEL_CONF[p])continue;
    if(ps&&ps[p]&&NACION[p]!==ps[p])pon(NACION,p,ps[p]);if(x.c1)pon(SEL_COL,p,[x.c1,x.c2||x.c1]);else if(!SEL_COL[p])pon(SEL_COL,p,x.ban?x.ban.c.slice(0,2):['#22345F','#F2F4F8']);}
}
const msNomDe=p=>FICHAS[p]&&FICHAS[p].nom||p,msRico=(p,si)=>FICHAS[p]&&FICHAS[p].plata?FICHAS[p].plata>3:si,MS_PLATA=[.25,.45,.8,1,1.271],MS_TAL=[.3,.6,1.2,2,3],msTal=p=>FICHAS[p]&&FICHAS[p].tal?MS_TAL[FICHAS[p].tal-1]:TALENTO[p]||.6;
// hace algo con los países de otro paquete (el creador inventa jugadores sin que esté abierto como partida)
function msCon(H,fn){if(!H.fichas&&!(S&&S.fichas))return fn();usarPaises(H.paises,H.fichas);try{return fn();}finally{usarPaises(S?S.paises:{},S&&S.fichas);}}
const msBanCss=b=>{const c=b.c.filter(x=>HEX.test(x)),n=c.length;return n<2?'#2A3F70':`linear-gradient(${{h:'180deg',v:'90deg',d:'135deg'}[b.d]||'180deg'},${c.map((x,i)=>`${x} ${(i/n*100).toFixed(1)}% ${((i+1)/n*100).toFixed(1)}%`).join(',')})`;};
function msBan(p,k='',f=FICHAS[p]){if(!f)return'';const s=f.img&&msSrc(f.img,'p~'+p),u=s&&msUrl(s);return u?`<i class="bd bi ${k}"><img src="${u}" alt=""></i>`:f.ban&&Array.isArray(f.ban.c)?`<i class="bd ${k}" style="background:${msBanCss(f.ban)}"></i>`:'';}

/* ---- camisetas ---- */
const kitCierra=(o,b)=>{const osc=figLum(o.a)<figLum(o.b)?o.a:o.b;o.sh??=o.e==='l'?b:osc;o.so??=o.a;o.c??=o.e==='j'?o.b:figLum(o.b)>.5?'#16244A':'#F2F4F8';return o;};
const msViste=(o,r)=>{if(r)for(const k of['m','sh','so'])if(HEX.test(r[k]))o[k]=r[k];return o;};
// una camiseta escrita como {c1,c2,k,m,sh,so}
const msKit=q=>{const[e,c]=(q.k||'l').split(':'),b=HEX.test(q.c2)?q.c2:q.c1;return kitCierra(msViste({e:msPropio(KIT_P,e)?e:'l',a:q.c1,b,c:c?'#'+c:undefined,m:null},q),b);};
function kit2T(t){const q=t&&t.k2;if(!q||!HEX.test(q.c1))return null;const k=['2',t.id,JSON.stringify(q),t.tela2?1:0].join();let o=KIT_M.get(k);if(o)return o;o=msKit(q);if(t.tela2)o.te=t.tela2==='db'?t.id+'~2':t.tela2;if(o.te&&o.te.length>99)return o;KIT_M.set(k,o);return o;}
// la de la selección, si el paquete la dice
const msSel=p=>{const f=FICHAS[p],c=SEL_COL[p];return f&&(f.c1||f.k||f.m||f.sh||f.so)&&c?msKit({...f,k:f.k||SEL_KIT[p]||'l',c1:'#'+figHex(c[0]),c2:'#'+figHex(c[1])}):null;};
const msTela=k=>{const s=k&&k.te&&(k.te.length>99?k.te:ESC[k.te]);return s?msUrl(s):'';};
// para las pantallas del creador: con el color de las mangas a la vista aunque no se haya elegido (am: 1 le avisa al dibujo que ese color no cambia nada)
const msAlaVista=k=>{const r={...k};if(!r.m){r.m='#'+figHex(kitMan(k,0).c);r.am=1;}for(const q of['a','b','c','sh','so'])if(r[q])r[q]='#'+figHex(r[q]);return r;};
/* Cuándo chocan dos camisetas: la misma cuenta que hacen las jugadas dibujadas (camisetas() en jugadas.js). Cambia el de visitante si con su suplente alcanza; si no, el local; si no, los dos.
   Si nadie tiene suplente devuelve null y todo sigue como siempre (las jugadas le ponen al rival una lisa) */
const msRgb=c=>{const h=figHex(c);return[0,2,4].map(i=>parseInt(h.slice(i,i+2),16));},msDif=(a,b)=>{const x=msRgb(a),y=msRgb(b);return Math.hypot((x[0]-y[0])*.8,x[1]-y[1],(x[2]-y[2])*.8)/255;},msChoca=(A,B)=>msDif(A.a,B.a)<.42||A.e!=='l'&&B.e!=='l'&&msDif(A.b,B.a)<.3;
let KH=null;const kitDe=t=>KH&&KH[t]||kitT(S.teams[t]);
function pvKits(p){
  if(!p||!S.mc)return null;const a=S.teams[S.mc.club],b=S.teams[p.r];if(!a||!b||!(a.k2||b.k2))return null;const A=kitT(a),B=kitT(b);if(!msChoca(A,B))return null;const A2=kit2T(a),B2=kit2T(b),v=p.loc?[[A,B2],[A2,B]]:[[A2,B],[A,B2]];
  for(const[x,y]of[...v,[A2,B2]])if(x&&y&&!msChoca(x,y))return{[a.id]:x,[b.id]:y};return null;
}

/* ---- torneos ---- */
const msClaro=c=>{const x=msRgb(c),l=figLum(c);if(l>=.5)return'#'+figHex(c);const k=(.5-l)/(1-l)*1.05;return'#'+x.map(v=>Math.round(v+(255-v)*k).toString(16).padStart(2,'0')).join('');}; // sobre el fondo oscuro del juego, un color oscuro no se ve
const MS_ORO=['#D9A92B','#F7D259','#E0AE2E','#FFF0B0','#C4922A'],MS_METAL={plata:['#97A3B6','#DDE4ED','#B4BFCE','#FFFFFF','#7F8B9E'],bronce:['#A5622F','#DC9760','#BD7640','#F6D2AE','#844B22']};
const msLogo=(id,k='',c=comp(id))=>{const s=c&&c.logo&&msSrc(c.logo,'c~'+id),u=s&&msUrl(s);return u?`<i class="lg-c ${k}"><img src="${u}" alt=""></i>`:'';};
const msCol=(id,c=comp(id))=>!c?'':HEX.test(c.col||'')?msClaro(c.col):msPropio(MS_METAL,c.metal)?MS_METAL[c.metal][1]:'',msTono=id=>{const c=msCol(id);return c?` style="--campeon:${c}"`:'';};
// el cartel del campeón: el color del torneo con la letra que se lea
const msCartel=id=>{const c=comp(id);return c&&HEX.test(c.col||'')?` style="background:${c.col};color:${figLum(c.col)>.45?'#0E1A36':'#F2F4F8'}"`:'';};
const msCopa=id=>{const c=comp(id),m=c&&msPropio(MS_METAL,c.metal)&&MS_METAL[c.metal],l=msLogo(id,'ll-co');return l||(m?MS_ORO.reduce((s,x,i)=>s.split(x).join(m[i]),LL_COPA):LL_COPA);};
/* La importancia (1 a 5) manda solo si el paquete la dice. Sin ella, como siempre: las copas entre países pesan como un 4 y las de un país como un 2; en las ligas lo normal es 3.
   ronda y camp: los premios en plata; gente: cuánta va a la cancha; conf: cuánto suma un título en la confianza y en la fama del técnico; hin: cuánto crece la hinchada */
const MS_IM={ronda:[.006,.012,.02,.035,.055],camp:[.02,.05,.08,.13,.2],gente:[.65,.8,.95,1.15,1.35],liga:[.45,.7,1,1.4,2],conf:[5,10,15,20,28],hin:[.02,.04,.05,.07,.1]};
const impD=c=>c&&c.imp>=1&&c.imp<=5?Math.round(c.imp):0,impO=c=>impD(c)||(c&&c.p==='INT'?4:2),impV=(c,k,v)=>impD(c)?MS_IM[k][impD(c)-1]:v,impL=l=>impV(l,'liga',1),impP=c=>impD(c)?(impD(c)-3)*5:0;
const impOrden=(L,de=x=>x)=>L.some(x=>impD(comp(de(x))))?L.slice().sort((a,b)=>impO(comp(de(b)))-impO(comp(de(a)))):L;
// las copas ganadas en el año, pesadas (1 es lo de siempre): null si ninguna dice su importancia
const impGano=(h,t)=>{const L=Object.keys(h.copas).filter(k=>h.copas[k].champ===t);return L.some(k=>impD(comp(k)))?L.reduce((s,k)=>s+impV(comp(k),'conf',15),0)/15:null;};
// en qué parte de la temporada se juega una copa
function msFechas(D,L,t){if(!Array.isArray(t)||D>=L)return repartir(D,L);let a=Math.round(L*t[0]/100),b=Math.round(L*t[1]/100);if(b-a<D+1){b=Math.min(L,a+D+1);a=Math.max(0,b-D-1);}return repartir(D,b-a).map(f=>f+a);}

/* ---- jugadores ----  lo que dice el paquete del contrato vale mientras siga en ese club (j[11]: el año en que se fue a otro) */
const jxC=j=>!j[11]&&j[14]||null,carJ=j=>j[14]&&j[14].car!=null?j[14].car:hash(j[0])%16,jxPie=j=>({D:'derecho',I:'zurdo',A:'le pega con las dos'})[j[14]&&j[14].pie]||'';
// en Mi club: los que traen sueldo arrancan cobrando eso. S.mc.sl guarda cuántas veces lo normal cobra cada uno, hasta cuándo y la cláusula
function msSueldos(t){const L=(S.jug[t]||[]).filter(j=>jxC(j)&&jxC(j).su);if(!L.length)return;const b=ecAnual().base,s=suSuma(t),M=S.mc;for(const j of L){const x=jxC(j),n=b*suPe(j,t)/s;if(n>0)(M.sl=M.sl||{})[jk(j)]=[Math.round(Math.max(.1,Math.min(20,x.su/n))*100)/100,Math.max(S.year,x.con||ctFin(t,j)),ctCl(t,j,valorJ(j,t),false)];}}

/* ---- de paquete a partida y al revés ---- */
function msTeam(t,e){const r=msRopa(e.ropa),k=msKit2(e.k2);if(r)t.ropa=r;if(k)t.k2=k;for(const[q,c]of[['tela','~1'],['tela2','~2']])if(e[q]){t[q]=e[q];msGuarda(t,q,t.id+c);}}
function msEstado(st){ // al final, con los niveles ya puestos: lo que el paquete dice en plata se guarda como "cuántas veces lo normal", así después cambia con el jugador y con el club
  for(const id in st.jug||{})for(const j of st.jug[id]){const x=j[14];if(!x||!x.val)continue;x.vf=Math.max(1e-6,Math.min(1e6,x.val/valorDe(j[5],j[6],st.year-j[4],st.teams[id])));}
  for(const t of Object.values(st.teams)){const v=t.info&&+t.info.plata;if(!v||!st.jug||!st.jug[t.id])continue;t.pf=Math.max(1e-6,Math.min(1e6,v/Math.max(1e5,Math.round(st.jug[t.id].reduce((s,j)=>s+valorDe(j[5],j[6],st.year-j[4],t)*(j[14]&&j[14].vf||1),0)*.12/5e4)*5e4)));}
  for(const c of st.comps)if(c.logo)msGuarda(c,'logo','c~'+c.id);for(const p in st.fichas||{})if(st.fichas[p].img)msGuarda(st.fichas[p],'img','p~'+p);
}
function msSaca(t,e){if(t.ropa)e.ropa=clone(t.ropa);if(t.k2)e.k2=clone(t.k2);for(const[q,c]of[['tela','~1'],['tela2','~2']]){const s=t[q]&&msSrc(t[q],t.id+c);if(s)e[q]=s;}}
function msSacaJ(j,t){const x=j[14];if(!x)return[];const r={},c=jxC(j);if(x.pie)r.pie=x.pie;if(c)for(const k of['con','cl','su'])if(c[k]!=null&&!(k==='con'&&c.con<S.year))r[k]=c[k];if(x.vf)r.val=Math.max(1e3,Math.min(1e9,Math.round(valorJ(j,t))));if(x.car!=null)r.car=x.car;return msVacio(r)?[r]:[];}
const msSacaC=L=>L.map(c=>{const d=clone(c);if(d.logo){const s=msSrc(d.logo,'c~'+c.id);if(s)d.logo=s;else delete d.logo;}return d;});
function msSacaF(){const o={};for(const p in S.fichas||{}){const f=clone(S.fichas[p]);if(f.img){const s=msSrc(f.img,'p~'+p);if(s)f.img=s;else delete f.img;}if(msVacio(f))o[p]=f;}return msVacio(o)?{fichas:o}:{};}
// una partida que llega de afuera, o tocada a mano, no puede traer cualquier cosa en estos lugares
function msNormal(s){
  if(s.fichas){const f={};for(const p in paqObj(s.fichas)){const x=msFicha(s.fichas[p]);if(!x)continue;if(x.img&&x.img!=='db'&&!SEG_IMG.test(x.img))delete x.img;f[p]=x;}s.fichas=f;}
  for(const c of s.comps||[]){if(c.col!=null&&!msHex(c.col))delete c.col;if(c.logo!=null&&c.logo!=='db'&&!(typeof c.logo==='string'&&SEG_IMG.test(c.logo)))delete c.logo;}
  if(s.teams)for(const id in s.teams){const t=s.teams[id];if(t&&t.k2){const k=msKit2(t.k2);if(k)t.k2=k;else delete t.k2;}if(t&&t.ropa){const r=msRopa(t.ropa);if(r)t.ropa=r;else delete t.ropa;}}
}

/* ---------- el creador: lo nuevo ----------  mismo estilo que cdpClub y cdpComp (ver FUNCIONES.md). null saca el dato; lo que no se nombra no se toca */
const CDP_IMP=[[1,'Muy poca'],[2,'Poca'],[3,'Normal'],[4,'Mucha'],[5,'La más grande']],CDP_METAL=[['oro','Dorada'],['plata','Plateada'],['bronce','De bronce']],CDP_CONF=[['S','Sudamérica'],['E','Europa'],['N','Norte y Centroamérica'],['F','África'],['A','Asia'],['O','Oceanía']],
  CDP_BAN=[['h','Franjas acostadas'],['v','Franjas paradas'],['d','En diagonal']],CDP_PIE=[['D','Derecho'],['I','Zurdo'],['A','Las dos']],CDP_PLATA=[[1,'Muy poca'],[2,'Poca'],[3,'Normal'],[4,'Mucha'],[5,'Muchísima']],CDP_TAL=[[1,'Casi ninguna'],[2,'Pocas'],[3,'Algunas'],[4,'Muchas'],[5,'Muchísimas']],
  CDP_MERCADO=[['normal','Al empezar y a mitad de año'],['siempre','Todo el año'],['inicio','Solo al empezar']],CDP_INS=[['pre','Predio de entrenamiento'],['can','Cantera'],['med','Cuerpo médico'],['fis','Preparación física']];
const msSin=v=>v==null||v==='',cdpColorMal=()=>cdpMal('Ese color no se entiende.');
// junta el estilo (e) y el tercer color (c3) con lo que ya había, y los paños sueltos. base: los colores si todavía no hay. Devuelve la ropa nueva o {mal}
function msVisteCdp(v0,c,base){
  const r={...v0};for(const k of['c1','c2','m','sh','so'])if(k in c){if(msSin(c[k]))delete r[k];else{const h=msHex(c[k]);if(!h)return cdpColorMal();r[k]=h;}}
  if('e'in c||'c3'in c){const[e0,k0]=(r.k||'l').split(':'),e='e'in c?c.e||'l':e0,k='c3'in c?msSin(c.c3)?'':String(c.c3).replace('#',''):k0;if(!msPropio(KIT_P,e))return cdpMal('Ese estilo de camiseta no existe.');if(k&&!HEX.test('#'+k))return cdpColorMal();r.k=e+(k?':'+k.toLowerCase():'');}
  if(base&&!r.c1)r.c1=base[0];if(r.c1&&!r.c2)r.c2=base?base[1]:r.c1;return r;
}
// la parte nueva de cdpClub: t es el club, c los cambios, I la ficha que se está armando. Devuelve {mal}, o si la ficha cambió
function msClubCdp(t,c,I){
  let ca=0;for(const[k,n]of[['completo',80],['dt',30],['pres',30]])if(k in c){ca=1;const v=cdpTx(c[k]??'',n);if(v)I[k]=v;else delete I[k];}
  for(const[k,a,b]of[['socios',0,5e6],['hin',100,25e4],['plata',1e5,2e9]])if(k in c){ca=1;if(+c[k])I[k]=cdpEnt(c[k],a,b,a);else delete I[k];}
  if('ins'in c){ca=1;const n=c.ins?{...I.ins,...paqObj(c.ins)}:{},r={};for(const k of MS_INS)if(+n[k])r[k]=cdpEnt(n[k],1,5,3);if(msVacio(r))I.ins=r;else delete I.ins;}
  if('gol'in c){ca=1;const n=c.gol&&cdpTx(c.gol[0],40);if(n)I.gol=[n,cdpEnt(c.gol[1],0,9999,0)];else delete I.gol;}
  if('tit'in c){ca=1;const r={};for(const k of Object.keys(paqObj(c.tit)).slice(0,40)){const v=cdpEnt(c.tit[k],0,999,0);if(v&&(cdpC(k)||paqClave(k)))r[k]=v;}if(msVacio(r))I.tit=r;else delete I.tit;}
  if('loc'in c){const v=+c.loc;cdpPE(t,'loc',msSin(c.loc)||!Number.isFinite(v)?null:Math.max(.3,Math.min(2,Math.round(v*100)/100)));}
  if('filial'in c){if(c.filial){const g=cdpT(c.filial);if(!g||g===t)return cdpMal('Elegí otro club.');if(g.filial)return cdpMal('Ese club ya es filial de otro.');if(cdpClubes().some(x=>x.filial===t.id))return cdpMal('Este club tiene filiales: no puede ser filial de otro.');}cdpPE(t,'filial',c.filial||null);}
  if('ropa'in c){const r={};if(c.ropa)for(const k of['m','sh','so'])if(k in c.ropa)r[k]=c.ropa[k];const v=c.ropa?msVisteCdp(t.ropa||{},r):{};if(v.mal)return v;cdpPE(t,'ropa',msVacio(v));}
  if('k2'in c){let r=null;if(c.k2){const[a,b]=colores({p:'~',n:t.n,c1:t.c1,c2:t.c2});r=msVisteCdp(t.k2||{},c.k2,['#'+figHex(b),'#'+figHex(a)]);if(r.mal)return r;}cdpPE(t,'k2',r);if(!r)cdpPE(t,'tela2',null);}
  for(const k of['tela','tela2'])if(c[k]===null)cdpPE(t,k,null);return ca;
}
function msCompCdp(o,c){
  if('col'in c){const h=msHex(c.col);if(!h&&!msSin(c.col))return cdpColorMal();cdpPC(o,'col',h);}if('metal'in c)cdpPC(o,'metal',paqDe(c.metal,['plata','bronce'])||null);if('imp'in c)cdpPC(o,'imp',c.imp?cdpEnt(c.imp,1,5,3):null);if(c.logo===null)cdpPC(o,'logo',null);
  if('tramo'in c&&o.type==='copa'){const t=c.tramo&&[cdpEnt(c.tramo[0],0,95,0),cdpEnt(c.tramo[1],0,100,100)];if(t&&t[1]-t[0]<5)return cdpMal('Ese pedazo de la temporada es muy corto.');cdpPC(o,'tramo',t&&(t[0]||t[1]<100)?t:null);}
}
// la parte nueva de cdpJugArma: r es el jugador ya copiado
function msJugCdp(r,c){
  const an=CDP.p.H.anio,x={...r[11]};if('alt'in c)r[9]=c.alt?cdpEnt(c.alt,140,220,null):null;if(c.pj!=null)r[7]=cdpEnt(c.pj,0,2000,0);if(c.go!=null)r[8]=cdpEnt(c.go,0,2000,0);
  for(const k of['pie','con','cl','su','val','car'])if(k in c){if(msSin(c[k]))delete x[k];else x[k]=k==='pie'?c[k]:+c[k];}const q=msJx(x,an);r.length=11;if(q)r.push(q);return r;
}
function cdpPaisFicha(k,c){return cdpHace('Ficha del país',P=>{
  if(!P.H.paises[k])return cdpMal('Ese país no está.');const F={...P.H.fichas};if(!c){delete F[k];cdpPH('fichas',msVacio(F));return;}const r=msVisteCdp(F[k]||{},c);if(r.mal)return r;
  if('c1'in c&&!r.c1)delete r.c2;if(r.c2&&!r.c1){const q=SEL_COL[k];r.c1=q?'#'+figHex(q[0]):r.c2;}
  if('ban'in c){if(!c.ban)delete r.ban;else{const q=paqLis(c.ban.c,3).map(msHex);if(q.length<2||q.some(x=>!x))return cdpMal('La bandera necesita dos o tres colores.');r.ban={d:c.ban.d,c:q};}}if(c.img===null)delete r.img;
  for(const q of['nom','plata','tal','conf','nv'])if(q in c){if(msSin(c[q]))delete r[q];else r[q]=c[q];}const f=msFicha(r);if(f)F[k]=f;else delete F[k];cdpPH('fichas',msVacio(F));});}
async function msFoto(n,f,pon){const P=CDP.p;let m;if(!P)return cdpMal('No hay ningún paquete abierto.');try{m=await cdpImagen(f);}catch(e){return cdpMal(e.message);}if(CDP.p!==P)return cdpMal('Se cerró el paquete.');return cdpHace(n,()=>pon(m.d,P)||cdpOk({w:m.w,h:m.h,bytes:m.d.length}));}
const cdpTela=(id,f,sup)=>msFoto('Tela de la camiseta',f,d=>{const t=cdpT(id);if(!t)return cdpMal('Ese club no está.');if(sup&&!t.k2){const r=cdpClub(id,{k2:{}});if(r&&r.mal)return r;}cdpPE(t,sup?'tela2':'tela',d);});
const cdpLogo=(id,f)=>msFoto('Logo del torneo',f,d=>{const c=cdpC(id);if(!c)return cdpMal('Ese torneo no está.');cdpPC(c,'logo',d);});
const cdpBandera=(k,f)=>msFoto('Bandera',f,(d,P)=>{if(!P.H.paises[k])return cdpMal('Ese país no está.');cdpPH('fichas',{...P.H.fichas,[k]:{...(P.H.fichas||{})[k],img:d}});});
function cdpConfig(c){return cdpHace('Ajustes',P=>{const f={...P.H.config},V={sorpresas:['pocas','normal','muchas'],evolucion:['fijos','real','suave','movido'],mercado:['normal','siempre','inicio']};
  for(const k in V)if(k in c){if(!c[k]||c[k]===V[k][k==='mercado'?0:1])delete f[k];else if(V[k].includes(c[k]))f[k]=c[k];}if('localia'in c){if(c.localia===null||c.localia===true)delete f.localia;else f.localia=!!c.localia;}if('cambios'in c){const n=c.cambios?cdpEnt(c.cambios,1,9,5):5;if(n===5)delete f.cambios;else f.cambios=n;}cdpPH('config',msVacio(f));});}
// cambia el año en que arranca y corre todo con él: nadie queda más viejo ni más joven
function cdpAnio(y){return cdpHace('Año en que arranca',P=>{
  y=cdpEnt(y,1950,2100,P.H.anio);const d=y-P.H.anio;if(!d)return;cdpPH('anio',y);for(const t of P.E.values()){if(t.pl)cdpPE(t,'pl',t.pl.map(j=>{const r=j.slice();r[4]+=d;if(r[11]&&r[11].con)r[11]={...r[11],con:r[11].con+d};return r;}));if(t.info&&t.info.fund>y)cdpPE(t,'info',{...t.info,fund:y});}
  for(const c of P.C.values())if(c.cada)cdpPC(c,'cada',{...c.cada,desde:c.cada.desde+d});if(P.H.campeones)cdpPH('campeones',Object.fromEntries(Object.entries(P.H.campeones).map(([k,L])=>[k,L.map(x=>[x[0]+d,x[1]])])));
  if(P.H.previas)cdpPH('previas',Object.fromEntries(Object.entries(P.H.previas).map(([k,o])=>[k,Object.fromEntries(Object.entries(o).map(([a,v])=>[+a+d,v]))])));});}
function cdpCampeones(id,L){return cdpHace('Campeones de antes',P=>{const c=cdpC(id);if(!c)return cdpMal('Ese torneo no está.');const v=paqLis(L,250).filter(Array.isArray).map(x=>[cdpEnt(x[0],1850,P.H.anio,0),cdpT(x[1])?x[1]:cdpTx(x[1],CDP_LIM.club)]).filter(x=>x[0]&&x[1]).sort((a,b)=>a[0]-b[0]),q={...P.H.campeones};if(v.length)q[id]=v;else delete q[id];cdpPH('campeones',msVacio(q));});}
function cdpContinente(n,ps,antes){return cdpHace('Continente',P=>{n=cdpTx(n,CDP_LIM.pais);const L=(P.H.continentes||[]).map(x=>[x[0],x[1].slice()]),i=L.findIndex(x=>x[0]===(antes||n));if(!n)return cdpMal('El grupo necesita un nombre.');if(L.some((x,k)=>k!==i&&cdpN(x[0])===cdpN(n)))return cdpMal('Ya hay un grupo con ese nombre.');
  const v=[...new Set(ps||(i<0?[]:L[i][1]))].filter(p=>P.H.paises[p]);if(!v.length)return cdpMal('Elegí al menos un país.');if(i<0&&L.length>=12)return cdpMal('Entran hasta 12 grupos.');const me=[n,v];if(i<0)L.push(me);else L[i]=me;for(const x of L)if(x!==me)x[1]=x[1].filter(p=>!v.includes(p));cdpPH('continentes',L.filter(x=>x[1].length));});}
function cdpContinenteSaca(n){return cdpHace('Sacar continente',P=>{const L=(P.H.continentes||[]).filter(x=>x[0]!==n);cdpPH('continentes',L.length?L:null);});}
function cdpPrevia(l,y,t,pts,pj){return cdpHace('Puntos de antes',P=>{const c=cdpC(l);if(!c||c.type!=='liga'||!cdpT(t))return cdpMal('Elegí una liga y un club.');y=cdpEnt(y,P.H.anio-9,P.H.anio-1,P.H.anio-1);const o={...P.H.previas},a={...o[l]},b={...a[y]};if(msSin(pts)||!+pj)delete b[t];else{const n=cdpEnt(pj,1,400,1);b[t]=[cdpEnt(pts,0,n*10,0),n];}if(msVacio(b))a[y]=b;else delete a[y];if(msVacio(a))o[l]=a;else delete o[l];cdpPH('previas',msVacio(o));});}
// lo que cdpRevisa mira de lo nuevo
function msRevisa(t,a,di){const I=t.info||{},pr=cdpPriv(I.dt)||cdpPriv(I.pres)||cdpPriv(I.completo)||cdpPriv(I.apodo);if(pr)di('ev2','mal',`${t.n}: en la ficha parece haber ${pr}`,a);if(t.k2&&msChoca(cdpKit(t),msKit(t.k2)))di('ek','ojo',`${t.n}: la suplente es muy parecida a la titular`,{...a,campo:'k2'},n=>`${n} clubes tienen la suplente muy parecida a la titular`);}
const msPesa=(P,k)=>{let n=0;for(const t of P.E.values())n+=((t.tela||'').length+(t.tela2||'').length)*k;for(const c of P.C.values())n+=(c.logo||'').length*k;for(const f of Object.values(P.H.fichas||{}))n+=(f.img||'').length*k;return n;};

/* ---- para dibujar ----  no cambian nada */
const msAutoIns=t=>{const r=rng(hash(t.id+t.n+'ins')),b=t.lv>=74?4:t.lv>=62?3:t.lv>=50?2:1,o={};for(const k in EC_INS){const x=r();if(k!=='est')o[k]=ecEntre(b+(x<.22?-1:x>.8?1:0),1,b<4?b+1:5);}return o;};
function cdpMasClub(id){
  const t=cdpT(id);if(!t)return null;const I=t.info||{},an=CDP.p.H.anio,A=msCon(CDP.p.H,()=>{const pl=t.pl||plantelInventado({...t},an),V=pl.reduce((s,j)=>s+(j[11]&&j[11].val||valorDe(j[5],j[6],an-j[4],t)),0);let g=900*Math.pow(V/(contClub(t.p)==='S'?.5:.9)/3e5,.54);if(I.cap)g=Math.min(g,I.cap*.9);return{plata:Math.max(1e5,Math.round(V*.12/5e4)*5e4),hin:Math.max(100,Math.round(g/100)*100)};}),q=t.k2&&msKit(t.k2);if(q&&t.tela2)q.te=t.tela2;
  const T=I.tit||{},ls=cdpLigas().filter(l=>l.p===t.p),tt=[['liga',(ls.find(l=>l.tier===1)||{}).name||'Primera división'],...(ls.some(l=>l.tier===2)?[['segunda',ls.find(l=>l.tier===2).name]]:[])];for(const c of cdpCopas())if((c.p===t.p||c.p==='INT')&&!c.efecto&&!tt.some(x=>x[0]===(c.tit||c.id)))tt.push([c.tit||c.id,c.name]);
  return{completo:I.completo||'',apodo:I.apodo||'',cap:I.cap||'',fund:I.fund||'',dt:I.dt||'',pres:I.pres||'',socios:I.socios||'',hin:I.hin||'',plata:I.plata||'',loc:t.loc??1,filial:t.filial||'',gol:I.gol||null,tit:T,ins:I.ins||{},ropa:{m:'',sh:'',so:'',...t.ropa},k2:t.k2?{c1:t.k2.c1,c2:t.k2.c2,c3:'#'+figHex(q.c),estilo:q.e,m:t.k2.m||'',sh:t.k2.sh||'',so:t.k2.so||''}:null,
    tela:t.tela||null,tela2:t.tela2||null,kit:msAlaVista(cdpKit(t)),kit2:q?msAlaVista(q):null,auto:{...A,ins:msAutoIns(t)},titulos:tt.map(([k,n])=>[k,n,T[k]||0])};
}
function cdpMasJug(id,i){const t=cdpT(id),j=t&&t.pl&&t.pl[i];if(!j)return null;const x=j[11]||{},an=CDP.p.H.anio;return{pie:x.pie||'',con:x.con||'',cl:x.cl??'',su:x.su||'',val:x.val||'',car:x.car??'',alt:j[9]||'',pj:j[7],go:j[8],auto:{val:msCon(CDP.p.H,()=>Math.round(valorDe(j[5],j[6],an-j[4],t))),car:hash(j[0])%16}};}
const cdpMasTorneo=id=>{const c=cdpC(id);return c?{logo:c.logo||null,col:c.col||'',metal:c.metal||'oro',imp:c.imp||'',tramo:c.tramo||[0,100],auto:{imp:c.type==='liga'?3:impO({p:c.p})}}:null;};
function cdpMasPais(k){const H=CDP.p.H,f=(H.fichas||{})[k]||{};if(!H.paises[k])return null;return msCon({paises:H.paises,fichas:null},()=>{const c0=SEL_COL[k],au={nom:mmListas(k)?k:'ARG',plata:k==='ENG'?5:/^(ESP|ITA|GER|FRA)$/.test(k)?4:contClub(k)==='S'&&k!=='BRA'?2:3,tal:MS_TAL.reduce((m,v,i)=>Math.abs(v-(TALENTO[k]||.6))<Math.abs(MS_TAL[m]-(TALENTO[k]||.6))?i:m,0)+1,conf:SEL_CONF[k]||'',nv:SEL_CONF[k]?slNv0(k):{E:66,S:70,N:58,F:63,A:57,O:48}[f.conf]||55},
  q=msKit({...f,k:f.k||SEL_KIT[k]||'l',c1:f.c1||(c0?'#'+figHex(c0[0]):f.ban?f.ban.c[0]:'#22345F'),c2:f.c2||(c0?'#'+figHex(c0[1]):f.ban?f.ban.c[1]:'#F2F4F8')});
  return{n:H.paises[k],ban:f.ban||null,img:f.img||null,c1:'#'+figHex(q.a),c2:'#'+figHex(q.b),c3:'#'+figHex(q.c),estilo:q.e,m:f.m||'',sh:f.sh||'',so:f.so||'',nom:f.nom||'',plata:f.plata||'',tal:f.tal||'',conf:f.conf||'',nv:f.nv||'',kit:msAlaVista(q),bandera:msBan(k,'',f)||bandera(k),auto:au,sel:!!(f.conf||au.conf)};});}
const cdpMasDatos=()=>{const H=CDP.p.H;return{anio:H.anio,config:{sorpresas:'normal',evolucion:'real',localia:true,cambios:5,mercado:'normal',...H.config},continentes:clone(H.continentes||[])};};
const cdpCaras=()=>Array.from({length:FIG_N},(_,i)=>i),cdpCara=(n,k)=>{k=k||{e:'l',a:'#F2F4F8',b:'#8FA3C9',c:'#8FA3C9'};return`<svg class="mjf" viewBox="0 0 270 316" preserveAspectRatio="xMidYMin slice" aria-hidden="true">${figCuerpo('f'+(n%FIG_N),'ropa','camiseta',k.a,k.b,k)}</svg>`;};
const cdpNombresDe=()=>[...new Set([...Object.keys(MM_JN),...Object.keys(NOM_PAIS)])].filter(k=>/^[A-Z]{3}$/.test(k)&&(NACION[k]||PACK_BASE.paises[k])).map(k=>[k,NACION[k]||PACK_BASE.paises[k]]).sort((a,b)=>a[1].localeCompare(b[1]));
