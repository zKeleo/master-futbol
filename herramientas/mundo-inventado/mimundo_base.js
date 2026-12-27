/* ---------- el mundo inventado ----------
   El juego de la tienda no trae clubes ni jugadores reales: trae solo los formatos (MM_F: cuántos clubes tiene cada liga, de qué nivel por puesto, etapas,
   ascensos, copas y cupos) y todo lo demás sale de acá. mmArma(semilla) devuelve un paquete como los de siempre (validarPack, aplicarPack): la misma
   semilla da siempre el mismo mundo. MM_F lo arma compacta.js a partir de formatos.json; MM_T y MM_J salen de nombres.txt y jugadores.txt (arma_mimundo.py).
   Campos nuevos del equipo: k, la camiseta ('r', o 't:1d7a3e' con el tercer color; los estilos son los de KIT_N) y s, la sigla de tres letras. */
const MM_F=/*FORMATOS*/;
/* país>lugares>moldes>palabras. Lugares: A+B se pegan, A_B van separados, o sueltos; {} es el lugar, @ una palabra, *n cuánto sale. X=Y toma lo de Y y suma lo suyo */
const MM_T=`/*NOMBRES*/`;
/* nombres de jugadores por país: código>nombres>apellidos. X=Y+Z suma los de Y y Z; lo que no está acá sale de las listas del juego (mmJuego) */
const MM_J=`/*JUGADORES*/`;
/* extranjeros por liga: país>cada cien de primera, y de dónde vienen con lo que pesa cada uno>lo mismo de segunda. Sale de extranjeros.py */
const MM_X=`/*EXTRANJEROS*/`;
// los nombres de las copas; {} es "de " y el país
const MM_N=`/*TORNEOS*/`;
// lo que no se puede usar porque ya existe (clubes, ciudades con club y futbolistas). Van como números para no tener ningún nombre real en el juego
const MM_NO=new Set('/*NO*/'.split(' '));
const mmLim=s=>(/^[ -~]*$/.test(s)?s:s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[øØ]/g,'o').replace(/[łŁ]/g,'l').replace(/[đĐ]/g,'d').replace(/ı/g,'i').replace(/ß/g,'ss').replace(/æ/gi,'ae').replace(/ə/gi,'e')).toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
// la letra de los títulos no trae ş, ğ, ə, ł...: en los nombres de clubes van sin adorno ("Tassu"), así no salta a otra letra
const mmLat=s=>[...s].map(c=>c>'ÿ'?({'ı':'i','ł':'l','Ł':'L','đ':'d','Đ':'D','ə':'e','Ə':'E'})[c]||c.normalize('NFD')[0]:c).join('');
const mmH=s=>{let h=7;for(const c of mmLim(s))h=Math.imul(h,31)+c.charCodeAt(0)|0;return((h>>>0)%1679616).toString(36);},mmReal=s=>MM_NO.has(mmH(s));
const mmRng=a=>()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
// lo que entra sin cortarse: 19 letras, y no más de 125 puntos de ancho (la caja más angosta es la de la final de una copa)
const MM_LARGO=19,mmAncho=s=>[...s].reduce((a,c)=>a+(' ijl'.includes(c)?3.7:/[.'rtf1]/.test(c)?5.2:/[mwMW]/.test(c)?12.7:/[A-ZÁ-Ú0-9]/.test(c)?9.7:8.4),0);
const MM_C={};for(const l of MM_T.split('\n')){const[k,a,b='',c='']=l.split('>'),[q,de]=k.split('=');for(const p of q.split(','))MM_C[p]=de?{de:de.split(','),m:a,w:b}:{l:a,m:b,w:c};}
const MM_ME=new Map(),mmMemo=(k,f)=>{let v=MM_ME.get(k);if(!v)MM_ME.set(k,v=f());return v;}; // los moldes y las palabras se parten una sola vez
const mmMol=m=>m?mmMemo('m'+m,()=>m.split(';').map(x=>{const[t,n]=x.split('*');return[t,+n||1];})):[],mmPal=w=>w?mmMemo('w'+w,()=>w.split(',')):[];
// todos los lugares de una zona, ya sin los que existen
function mmLug(c){return c.L||(c.L=c.l.split('/').map(g=>{const s=/[+_]/.exec(g);if(!s)return g.split(',').filter(x=>!mmReal(x));const[A,B]=g.split(s[0]).map(x=>x.split(','));
  return A.flatMap(a=>B.filter(b=>a[a.length-1]!==b[0]&&!b.startsWith(a.toLowerCase())).map(b=>a+(s[0]==='_'?' ':'')+b)).filter(x=>!mmReal(x));}).filter(g=>g.length));}
function mmZona(p,r){const c=MM_C[p];if(!c.de)return{L:mmLug(c),M:mmMol(c.m),W:mmPal(c.w)};const z=mmZona(c.de[Math.floor(r()*c.de.length)],r);return{L:z.L,M:c.m[0]==='!'?mmMol(c.m.slice(1)):[...mmMol(c.m),...z.M],W:[...mmPal(c.w),...z.W]};}
// cuántas temporadas lleva cada liga (las demás, 60) y cuántas ediciones cada copa entre países; partidos por año donde hay promedios
const MM_ED={URU:120,ARG:118,BRA:68,PAR:105,CHI:92,COL:78,ECU:66,PER:98,BOL:72,VEN:68,ENG:122,ESP:92,ITA:112,GER:104,FRA:90,POR:90,NED:110,BEL:115,TUR:66,SCO:124,SUI:112,AUT:104,DEN:104,SWE:98,NOR:78,POL:88,CZE:33,CRO:34,SRB:20,UKR:34,ROU:98,MEX:88,USA:30,CAN:8,JPN:34,KOR:43,CHN:32,AUS:21,KSA:50,QAT:52,UAE:50,IRN:42,UZB:34,THA:30,IND:19,NZL:50,EGY:68,RSA:30,NGA:52,JAM:52,HON:60,PAN:36},
  MM_EI={'sud-1':66,'sud-2':24,'eur-1':70,'eur-2':54,'eur-3':5,'nor-1':60,'nor-2':6,'cen-1':20,'car-1':28,'asi-1':44,'asi-2':21,'asi-3':11,'oce-l':1,'oce-1':24,'afr-1':61,'afr-2':22,'mun-c':50,'mun-1':10,'sud-s':34,'eur-s':50,'afr-s':32,'nor-s':7},MM_PJ={uru1:37,arg1:32,par1:44,col1:36};
// los países que juegan cada copa entre países
const mmCopa=c=>/^(sud|eur|nor|cen|car|asi|oce|afr|mun)-[1-3slc]$/.test(c.id);
const mmCont=(K,id)=>{const k={sud:0,eur:1,nor:2,asi:3,oce:3,afr:4}[id.slice(0,3)],o='AUS NZL FIJ PNG SOL TAH VAN NCL ASA COK SAM TGA'.split(' ');return id==='nor-2'?['MEX','USA','CAN']:id==='cen-1'?['CRC','GUA','HON','SLV','PAN','NCA','BLZ']:id==='car-1'?['JAM','DOM','HAI','SUR','TRI']:id.startsWith('oce')?o.slice(1):id.startsWith('mun')?[...K[0][1],...K[1][1]]:id.startsWith('asi')?K[k][1].filter(p=>p==='AUS'||!o.includes(p)):K[k][1];};
const MM_DE={NED:'de los Países Bajos',UAE:'de los Emiratos',COD:'del Congo',IND:'de la India'},mmPs=()=>Object.fromEntries(MM_F.p.split(',').map(x=>[x.slice(0,3),x.slice(3)])),mmDe=(P,p)=>MM_DE[p]||'de '+P[p];
/* los colores: cada pareja con lo que sale. La primera letra es el color de la camiseta y la segunda el de los detalles */
const MM_TIN={r:'d0202e c8102e e0312f',R:'7d1a2e 8e1b2f',a:'1f3f91 1d57b8 0b4ea2',A:'14274e 1b2c6b',c:'7fc4ea 6cb4e4 8fd0ee',v:'14803c 1d7a3e 0a8a4a',V:'0e5230 0f5b3a',y:'f2c200 ffd21f f5b800',n:'1a1a1c',b:'ffffff',m:'5b2d8e 6a35a8',o:'ee6a1c f07d1a',t:'12807a',p:'ef8fb4'};
const MM_PAR='rb10 ab10 br5 ba6 nb5 bn6 rn6 ar6 ra3 vb8 bv3 ya5 ay4 yn6 ny2 bR1 cb6 bc2 mb3 bm1 ob1.6 on1 nr2 Rb4 Rc2 Ry1 Ab5 Ar3 Ay2 vy2 yv2 vn2 yr3 ry3 rA2 tb1 pn1 vr1 Vb2 Vy1 an2 cA2 oA.6 bA3 bV1'.split(' ').map(x=>[x.slice(0,2),+x.slice(2)]);
const MM_EST='l60 r17 g3 f3 m2.5 a3 h2.5 z1.5 v1.3 i1 t1 j1 y1 w1 o.8 x.8 q.5 k.4 u.6 d.3 c.3 n.2 s.3'.split(' ').map(x=>[x[0],+x.slice(1)]);
// donde se usan más (o menos) las rayas que en el resto
const MM_RAY={URU:2.6,ARG:3.4,ESP:2.8,NED:2.6,BRA:1.7,ITA:1.8,PAR:2,CHI:1.4,GER:.5,JPN:.5,USA:.3,CAN:.3,KSA:1.2,TUR:1.6,GRE:1.6};
/* combinaciones que son la marca de un club muy conocido: país y nombre, colores y estilos que no van juntos */
const MM_ICO=[[/^URU/,'yn ny','rgft'],[/^(ARG|URU|PAR|CHI|ECU|PER)/,'ay ab ba','hi'],[/^(ARG|URU|PER|PAR|BOL)/,'br','xzdrn'],[/^ARG/,'cb bc','rgf'],[/^(ESP|ECU|PER|VEN)/,'ra ar Ar Ra','rgft'],[/^ESP/,'rb br vb bv','rgf'],[/^ITA/,'nb bn an na Ar rn nr ab','rgf'],[/^ITA/,'cb Ry','l'],[/^(ENG|SCO)/,'bn nb rb br','rgf'],[/^(ENG|SCO)/,'Rc oA on','lm'],
  [/^SCO/,'vb bv','aol'],[/^POR/,'vb bv','ao'],[/^POR/,'ab ba','rgf'],[/^NED/,'br rb','vwrg'],[/^GER/,'yn ny','la'],[/^GER/,'br rb','hixz'],[/^BRA/,'rn nr','ao'],[/^BRA/,'Rv vb','rgtl'],[/^BRA/,'nb bn','rgxz'],[/^BRA/,'an ca','rgt'],[/^FRA/,'Ar ar ra','vwh'],[/^FRA/,'bc ba','l'],[/^PAR/,'ra ar','rgf'],[/^COL/,'vb bv','rgf'],[/^MEX/,'rb br','rgf'],[/^MEX/,'ya ay bV vb Vb','ly'],[/^TUR/,'yr ry nb bn yA ya Ay','rgfmlt'],[/^PER/,'ba ab ','rgf'],[/^CHI/,'bn ab','l'],[/^VEN/,'yn ny','rgf'],[/^ISR|^CYP/,'yn vb','l'],[/^SRB/,'rb br nb bn','rgf'],
  [/Atl[eé]ti/,'rb br ab cb nb bn','rgft'],[/Racing/,'cb bc','rgfl'],[/Real/,'ba bm bA bn ab ba bR','lrg'],[/United/,'rb rn rA','l'],[/City/,'cb cA bc','l'],[/Rovers/,'ab ba','mq'],[/Albion/,'ab ba Ab bA','rgf'],[/Wanderers/,'yn on','l'],[/Rangers/,'ab ar','l'],[/Thistle/,'yr ry','rgfa'],[/Athletic/,'rb br','rgf'],[/Olympique/,'ba bc ar','l'],[/Sporting/,'vb bv rb','aorg'],[/Nacional/,'ba vb bv','lrg'],[/Estudiantes|Unión/,'rb br','rgf'],[/Gimna/,'ba bA','hi'],[/Independien/,'rb rA','l'],[/Eintracht/,'rn nr','rgfl'],[/Fortuna/,'yn rb','l'],[/VfB/,'br','hi'],[/VfL/,'vb nb','l'],[/Alianza/,'ab Ab ba','rgf'],[/Universi/,'bR ab ar ya','l'],[/Austria/,'mb','l'],[/Al-H/,'ab ba','l'],[/Gremio/,'an cn','rgt'],[/AJ /,'ba','l'],[/Hapoel/,'rb','l'],[/Slovan/,'ba ab','l'],[/Excelsior/,'nr rn','rgf']];
const MM_FEO=/^(ANO|PUT|CUL|SEX|ASS|FAG|KKK|NAZ|PIS|TIT|CON|PED|CAG|CAC|PEN|VAG|FUK|FUC|CUM|GAY|MEA|POR|SID|MOR|BOL|KAK|SHI|COC|CIA|KGB|PIJ|PAJ|ORT|TET|TRO|BOB|FEO|MAL|HIV|SOB|DIK|COK|CUN|NIG|JAP|FAS|HAM|ETA|KOL|KUK|PIC|CHO|NEG)$/;
function mmArma(sem){
  const r=mmRng((sem==null?Math.random()*4294967296:sem)>>>0),al=a=>a[Math.floor(r()*a.length)],ent=(a,b)=>a+Math.floor(r()*(b-a+1)),mez=a=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;};
  const pes=L=>{let s=0;for(const x of L)s+=x[1];s*=r();for(const x of L)if((s-=x[1])<0)return x[0];return L[L.length-1][0];},gau=()=>Math.sqrt(-2*Math.log(1-r()))*Math.cos(6.2832*r()),P=mmPs(),T=[],ES=MM_F.e,TN=Object.fromEntries(MM_N.split('\n').map(x=>x.split('>')));
  /* ---- los formatos ---- */
  const n36=s=>s.split('.').flatMap(x=>{const[a,b=a]=x.split('-').map(y=>parseInt(y,36)),o=[];for(let i=a;i<=b;i++)o.push('t'+i);return o;}),pu=s=>{const[a,b=a]=s.split('-');return{desde:+a,hasta:+b};},K=MM_F.k.split(',').map(x=>{const[n,p]=x.split(':');return[n,p.split(' ')];});
  const eta=e=>{if(typeof e==='number')e=ES[e];const[id,n,q,x]=e,o={id,n,tipo:q[0]==='t'?'todos':'llave',...(q[0]==='t'?{vueltas:1}:{}),...x};
    if(q[1])o.entran=q.slice(1).split(',').map(s=>{const[a,b]=s.split(' '),[c,m]=b.split('*');return{e:a,...pu(c),...(m?{mejores:+m}:{})};});
    if(o.fijos)o.fijos=o.fijos.map(l=>l[0]==='#'?n36(l.slice(1)):l.split('.'));if(o.regiones)o.regiones=o.regiones.map(s=>{const[a,z]=s.split(' ');return{p:a.split('.'),z:+z};});if(o.puestos)o.puestos=o.puestos.split(' ').map(s=>s.split('-').map(Number));return JSON.parse(JSON.stringify(o));};
  const fue=s=>{const[a,b,c]=s.split(' '),k=a[0],q=a.slice(1);if(k==='=')return{equipo:n36(q)[0]};if(k==='#')return{lista:n36(q),cuantos:+b,...(c?{sino:c}:{})};if(k==='%')return{paises:(/^\d$/.test(q)?K[q][1]:q.split('.')).slice(),cuantos:+b,tope:+c};
    if(b[0]==='u')return{copa:a,ultimas:+b.slice(1)};if(k==='@')return{copa:q,...pu(b),...(c?{sino:c}:{})};return{liga:a,...pu(b.replace('^','')),...(b.endsWith('^')?{abajo:true}:{})};};
  // un lugar por club: el nivel de cada puesto de la liga se reparte al azar, así en cada partida los grandes son otros
  const pon=(p,lv,x)=>{const t={id:'t'+(T.length+1),p,lv,...x};T.push(t);return t;},niv=s=>s.match(/\d\d/g).map(Number),C=[],LG={};
  for(const[id,nv,b,x={}]of MM_F.l){const p=id.slice(0,3).toUpperCase(),g=[];let V=[];for(const s of nv.split(' ')){const k=s[0]==='*'?'*':/^\D/.test(s)?s.slice(0,3):'',v=niv(s);if(k!=='*')V.push(...v);for(const l of v)g.push(pon(k&&k!=='*'?k:p,l,k==='*'?{filial:1}:{}));}
    mez(V);for(const t of g)if(!t.filial)t.lv=V.pop();LG[id]=g;const tier=+id.slice(3);
    C.push({id,type:'liga',name:(tier===1?'Primera ':'Segunda ')+mmDe(P,p),p,tier,formato:'iv',baja:b?{a:p.toLowerCase()+(tier+1),n:+b.split('-')[0],up:+b.split('-')[1]}:null,teams:[],...x,...(x.etapas?{etapas:x.etapas.map(eta)}:{})});}
  const SN=MM_F.s.split(' ').map(s=>mez(niv(s)).map(l=>pon(s.slice(0,3),l)));
  for(const[id,n,p,f,x={}]of MM_F.c){const e=x.efecto&&x.efecto.split(' '),d=p&&mmDe(P,p);
    C.push({type:'copa',grupos:8,pasan:2,gruposIV:false,llavesIV:false,finalUnica:true,cruces:'posicion',orden:'puesto',cuando:'durante',formato:'todos',id,p:p||'INT',name:(TN[id]||n||(e?'Playoffs por el ascenso {}':'Copa {}')).replace('{}',d),...(e||id.startsWith('super')?{}:{tit:p?id.split('-')[0]:id}),fuentes:f.split('|').map(fue),...x,efecto:e?{arriba:e[0],abajo:e[1],plazas:+e[2]}:null,...(x.etapas?{etapas:x.etapas.map(eta)}:{})});}
  /* ---- los nombres ---- */
  const us=new Set(),lug=new Set(),ciu={},sig={},clas=[],cu={},np={};for(const t of T)np[t.p]=(np[t.p]||0)+1;
  // un lugar: primero el grupo (así los sueltos salen seguido) y después uno. Que no empiecen todos igual ("Loma Brava", "Loma Larga"...)
  const zon=L=>al(L[+pes(L.map((g,i)=>[i,Math.sqrt(g.length)]))]),raiz=(p,l)=>p+l.slice(0,4),mucho=(p,l)=>(cu[raiz(p,l)]||0)>=2+np[p]/16;
  const nom=(t,c)=>{ // c: la ciudad, si ya se sabe (el rival de siempre es del mismo lugar)
    const p=t.p;for(let i=0;i<900;i++){const z=mmZona(p,r);const l=c||zon(z.L);if(!c&&(lug.has(mmLim(l))||l.length>15||i<250&&mucho(p,l)))continue;const m=pes(z.M),w=m.includes('@')?al(z.W):'';if(m.includes('@')&&(!w||i<250&&us.has(p+w)))continue;
      const n=mmLat(m.replace('@',w).replace('{}',l).replace(/ de El /,' del ').replace(/^St\. St\./,'St.'));if(/spor$|gücü$/.test(n)&&/\s/.test(l))continue;const k=mmLim(n),q=p+k.replace(/\b(fc|sc|ec|if|bk|il|fk|spor|afc|cd|ud|sd|cf|ac|as|sv|fc|kf|kv|kfc|rfc|nk|hnk|club|1)\b/g,'').trim().replace(/(spor|gucu)$/,'');
      if(n.length>MM_LARGO||mmAncho(n)>125||us.has(k)||us.has(q)&&i<250||mmReal(n)||/\b(\w+) \1\b/.test(k)||m[0]==='@'&&!m.includes('{')&&us.has(mmLim(w)))continue;us.add(q);if(w)us.add(p+w);if(!c)cu[raiz(p,l)]=(cu[raiz(p,l)]||0)+1;
      us.add(k);if(m.includes('@')&&!m.includes('{'))us.add(mmLim(w));lug.add(mmLim(l));t.n=n;t.info={ciudad:mmLat(l),fund:ent(1888,p==='USA'||p==='AUS'||p==='CAN'||p==='IND'?2012:/^(JPN|KOR|CHN|THA|UZB)$/.test(p)?1990:1948)};(ciu[p]=ciu[p]||[]).push(l);t.l=l;return;}
    if(c){nom(t);t.info.ciudad=mmLat(c);return;}const l=zon(mmZona(p,r).L);t.n=mmLat(l)+' '+ent(2,9);us.add(mmLim(t.n));t.info={ciudad:mmLat(l)};};
  // la sigla: tres letras del lugar o de las palabras que importan, sin repetir en el país
  const sigla=t=>{const ya=sig[t.p]=sig[t.p]||new Set(),W=t.n.split(/[\s.'-]+/).map(w=>mmLim(w).replace(/ /g,'').toUpperCase()).filter(w=>w&&!/^(\d+|DE|DEL|LA|EL|LOS|LAS|DA|DO|DAS|DOS|E|I|AL|FC|SC|EC|CD|UD|SD|CF|AC|AS|US|SV|VFB|VFL|TSV|FK|SK|NK|HNK|IF|BK|IL|IFK|IK|FF|AO|KF|AE)$/.test(w)),M=W.length>1?W.filter(w=>!/^(DEPORTIVO|ATLETICO|SPORTIVO|UNION|UNIAO|DEPORTES|REAL|CLUB|JUVENTUD|TOWN|UNITED|CITY|ROVERS|SPORT|KV|KFC|RFC|SPVGG)$/.test(w)):W,A=M.length?M:W.length?W:['CLU'],z=A.join(''),C=[];
    if(A.length>2)C.push(A[0][0]+A[1][0]+A[2][0]);C.push(A[0].slice(0,3));if(A[1])C.push(A[0].slice(0,2)+A[1][0],A[0][0]+A[1].slice(0,2));if(W[0]!==A[0])C.push(W[0][0]+A[0].slice(0,2));for(let i=2;i<z.length;i++)C.push(z.slice(0,2)+z[i],z[0]+z.slice(i-1,i+1));for(let i=0;i<26;i++)C.push(z.slice(0,2)+String.fromCharCode(65+i));
    t.s=C.find(s=>s.length===3&&!ya.has(s)&&!MM_FEO.test(s))||z.slice(0,3);ya.add(t.s);};
  /* ---- los colores y la camiseta: parejas que se leen bien, sin que una liga salga toda igual ---- */
  const IC=MM_ICO.map(([x,c,s])=>[x,c.split(' '),s]),hex=c=>'#'+al(MM_TIN[c].split(' ')),ropa=(t,g,otro)=>{const n=g.length,ya=g.filter(x=>x.q),cu=f=>{let s=0;for(const x of ya)if(f(x))s++;return s;},ic=IC.filter(x=>x[0].test(t.p+' '+t.n)),ra=MM_RAY[t.p]||1,ES=MM_EST.map(([a,b])=>[a,'rgf'.includes(a)?b*ra:b]);let q,e;
    for(let i=0;i<60;i++){q=pes(MM_PAR);e=pes(ES);const f=i>45?2:1;
      if(ic.some(([,c,s])=>s.includes(e)&&c.includes(q)))continue;if(otro&&(otro.q===q||otro.q[0]===q[0]||otro.q[0]===q[1]&&otro.q[1]===q[0]))continue;
      if(cu(x=>x.q[0]===q[0])>=Math.ceil(n*.24)*f||cu(x=>x.q===q||x.q===q[1]+q[0])>=Math.ceil(n*.12)*f||cu(x=>x.q===q&&x.e===e)>=(e==='l'?Math.ceil(n/14):1)*f)continue;break;}
    t.q=q;t.e=e;t.c1=hex(q[0]);t.c2=hex(q[1]);let k=e;if('twijn'.includes(e))k+=':'+hex(al([...'bnyra'].filter(c=>!q.toLowerCase().includes(c)&&!(c==='n'&&/[AVRm]/.test(q))))).slice(1);t.k=k;};
  // el clásico de cada liga: dos de los de arriba, de la misma ciudad
  const der=/^(URU|ARG|PAR|CHI|COL|ECU|PER|BOL|VEN|MEX|CRC|GUA|HON|SLV|PAN|NCA|DOM)$/,par={};
  for(const id in LG){const g=LG[id].filter(t=>!t.filial).sort((a,b)=>b.lv-a.lv||(a.id<b.id?-1:1)),h=Math.max(4,Math.ceil(g.length/2)),i=r()<.6?0:ent(0,h-2);let j=ent(i+1,Math.min(g.length-1,i<1?5:h));while(g[j].p!==g[i].p)j=(j+1)%g.length===i?(j+2)%g.length:(j+1)%g.length;par[id]=[g[i],g[j]];}
  for(const id in LG){const g=LG[id],[a,b]=par[id];nom(a);nom(b,a.l);for(const t of mez(g.slice()))if(!t.n&&!t.filial)nom(t,ciu[t.p]&&ciu[t.p].length>6&&r()<.06?al(ciu[t.p].slice(2)):0);
    ropa(a,g);ropa(b,g,a);for(const t of g)if(!t.filial&&!t.q)ropa(t,g);const c=a.info.ciudad;clas.push([a.id,b.id,a.p==='BRA'?'Clássico de '+c:(der.test(a.p)?'Clásico de ':'Derbi de ')+c]);}
  for(const g of SN)for(const t of g){nom(t);ropa(t,g);}
  // los filiales: el nombre y los colores del club grande
  for(const id in LG)for(const t of LG[id])if(t.filial){const g=LG[id.slice(0,3)+1],m=al(g.filter(x=>!x.fi&&x.lv>=t.lv+6&&x.n.length<17))||g[0];m.fi=1;t.filial=m.id;t.n=m.n+(/^(ESP|POR|GRE)$/.test(t.p)?' B':' II');t.info={...m.info};for(const k of['c1','c2','k'])t[k]=m[k];}
  for(const t of T){sigla(t);for(const k of['q','e','fi','l'])delete t[k];}
  // el orden de la liga es el de la temporada pasada: manda el nivel, con sorpresas. De ahí salen los que entran a las copas del primer año
  for(const c of C)if(c.type==='liga')c.teams=LG[c.id].map(t=>[t.id,t.lv+gau()*2.5]).sort((a,b)=>b[1]-a[1]).map(x=>x[0]);
  /* ---- la historia ---- : los títulos de antes, el campeón vigente de cada copa y los puntos de las temporadas que cuentan para el promedio */
  const tt=(t,k)=>{const x=t.info.tit=t.info.tit||{};x[k]=(x[k]||0)+1;},lin=new Map(T.map(t=>[t.id,t])),primera=C.filter(c=>c.type==='liga'&&c.tier===1),gr={},campeones={},previas={};
  for(const t of T)gr[t.id]=.55*Math.max(-2,Math.min(2,gau())); // lo grande que fue, más allá de cómo está hoy
  const bol=(L,k)=>{const m=Math.max(...L.map(t=>t.lv)),a=[];let s=0;for(const t of L)a.push(s+=Math.exp((t.lv-m)/k+gr[t.id]));return()=>{const q=r()*s;return L[a.findIndex(x=>x>q)];};};
  for(const l of primera){const L=[...l.teams,...(LG[l.id.slice(0,3)+2]||[]).map(t=>t.id)].map(i=>lin.get(i)).filter(t=>!t.filial&&t.p===l.p),n=(MM_ED[l.p]||60)-1,g=bol(L,4);for(let i=0;i<n;i++)tt(g(),'liga');tt(lin.get(l.teams[0]),'liga');}
  for(const c of C)if(c.tit){const de=c.p==='INT'?mmCont(K,c.id):[c.p],L=(c.p==='INT'?T.filter(t=>!t.filial&&de.includes(t.p)):T.filter(t=>t.p===c.p&&!t.filial)),n=c.p==='INT'?MM_EI[c.id]||20:Math.round((MM_ED[c.p]||60)*(c.tit==='copa'?.6:.35)),z=/^(sud|eur|asi|afr)-2/.test(c.id)?6:c.id.endsWith('-3')?12:0,mx=z?Math.max(...L.map(x=>x.lv))-z:0,M=z?L.map(t=>({id:t.id,lv:-Math.abs(t.lv-mx),t})):L,g=bol(M,c.p==='INT'?2.6:5),cp=campeones[c.id]=[],ant=/^(sud|eur|afr)-s$/.test(c.id)?[c.id.slice(0,3)+'-1',c.id.slice(0,3)+'-2']:c.id.startsWith('mun')?['eur-1','sud-1']:0,
      B=ant&&mez(L.flatMap(t=>Array(ant.reduce((q,k)=>q+((t.info.tit||{})[k]||0),0)).fill(t))); // el duelo y las del mundo las ganan los que antes ganaron su copa, y no más veces que esa
    for(let i=ant?Math.min(n,B.length):n;i>0;i--){const x=ant?B[i-1]:lin.get(g().id);tt(x,c.tit);if(i<=(c.p==='INT'&&c.id!=='mun-1'?4:1))cp.push([c.id==='mun-1'?2025:2027-i,x.id]);}}
  for(const t of T){const q=t.info.tit;if(q)t.info.fund=Math.min(t.info.fund,Math.max(1888,2026-Math.round((q.liga||0)*1.8+(q.copa||0)*.6)-ent(4,20)));} // nadie gana más de lo que dan sus años
  for(const c of C)if(c.descenso&&c.descenso!=='anual'){const L=c.teams.map(i=>lin.get(i)),n=L.length,m=L.reduce((s,t)=>s+t.lv,0)/n,sd=Math.sqrt(L.reduce((s,t)=>s+(t.lv-m)**2,0)/n)||1,pj=MM_PJ[c.id]||2*n-2,up=c.baja?c.baja.up:0,o=previas[c.id]={};
    // los que subieron recién no tienen puntos de antes: son los últimos del orden de la temporada pasada
    const ppp=t=>Math.max(.55,Math.min(2.25,1.36+.27*(t.lv-m)/sd+gau()*.17)),nue=new Set(L.slice(n-up)),ant=mez(L.filter(t=>!nue.has(t)).slice(n>>1)).slice(0,up);
    for(let y=(c.promTemp||3)-1;y>0;y--){const A=L.filter(t=>!nue.has(t)&&!(y>1&&ant.includes(t)));let V=A.map(ppp);if(y===1)V.sort((a,b)=>b-a);o[2027-y]=Object.fromEntries(A.map((t,i)=>[t.id,[Math.round(V[i]*pj),pj]]));}}
  return{formato:'master-futbol-pack',version:1,nombre:'Mundo inventado',autor:'Master Fútbol',descripcion:'Todos los países y sus torneos, con clubes y jugadores inventados. En cada partida, los grandes son otros.',anio:2027,inventado:1,semilla:sem,paises:P,continentes:K,equipos:T,competiciones:C,clasicos:clas,campeones,previas};
}
/* ---- los jugadores ---- : cada país con sus nombres, y si sale el nombre completo de un futbolista que existe, se sortea otro */
const MM_JN={},MM_JC={},MM_XT={};for(const l of MM_J.split('\n')){const[k,a='',b='']=l.split('>'),[q,de]=k.split('=');for(const p of q.split(','))MM_JN[p]=[de?de.split('+'):[],a?a.split(','):[],b?b.split(','):[]];}
function mmListas(p){if(MM_JC[p])return MM_JC[p];const x=MM_JN[p];if(!x)return typeof mmJuego==='function'?mmJuego(p):null;const B=x[0].map(q=>mmListas(q)||[[],[]]);return MM_JC[p]=[1,2].map(i=>[...x[i],...B.flatMap(b=>b[i-1])]);}
// en Corea, China y Vietnam va primero el apellido, que es como lo lee el juego
function mmNombre(p,r){const x=mmListas(p)||mmListas('ARG'),d=/^(KOR|PRK|CHN|TPE|HKG|VIE)$/.test(p);let n='';for(let i=0;i<14;i++){const a=x[0][Math.floor(r()*x[0].length)],b=x[1][Math.floor(r()*x[1].length)];n=d?b+' '+a:a+' '+b;if(a!==b&&!mmReal(n))break;}return n;}
for(const l of MM_X.split('\n')){const[p,...D]=l.split('>');MM_XT[p]=D.map(d=>{const m=/^(\d+)(.*)$/.exec(d);let s=0;return[+m[1]/100,(m[2].match(/[A-Z]{3}\d+/g)||[]).map(x=>[x.slice(0,3),s+=+x.slice(3)]),0];});}
for(const l of MM_F.l){const p=l[0].slice(0,3).toUpperCase(),x=MM_XT[p]&&MM_XT[p][l[0].slice(3)-1],v=l[1].match(/\d\d/g).map(Number);if(x)x[2]=v.reduce((a,b)=>a+b,0)/v.length;}
/* Viste un plantel recién inventado (L, con el nivel, la edad y el techo ya puestos, que no se tocan): de dónde es cada uno, cómo se llama y lo que jugó.
   Los clubes más fuertes de cada país tienen más extranjeros: el porcentaje va del de primera al de segunda según el nivel. */
function mmPlantel(t,L,year){
  const r=mmRng([...t.id+t.n+'mm'].reduce((h,c)=>Math.imul(h,31)+c.charCodeAt(0)|0,7)),g=()=>Math.sqrt(-2*Math.log(1-r()))*Math.cos(6.2832*r()),X=MM_XT[t.p],a=X&&X[0],b=X&&X[1]||a,k=!X||a===b?0:Math.max(0,Math.min(1,(a[2]-t.lv)/Math.max(3,a[2]-b[2]))),pc=X?a[0]+(b[0]-a[0])*k:.05,de=X&&(k>.5?b:a)[1],T={P:1,D:4,M:3,A:3},n={},V=new Set();
  for(const j of L.slice().sort((x,y)=>y[5]-x[5])){const e=year-j[4],q=n[j[2]]=(n[j[2]]||0)+1,tit=q<=T[j[2]];
    if(de&&de.length&&r()<pc*(tit?1.15:.9)*(e<20?.35:1)*(j[2]==='P'?.7:1)){const z=r()*de[de.length-1][1];j[3]=de.find(x=>x[1]>z)[0];}
    for(let i=0;i<8;i++){j[0]=mmNombre(j[3],r);if(!V.has(j[0]))break;}V.add(j[0]);
    // partidos: desde que debutó, entre 15 y 22 por año los titulares y algo menos los demás. Los arqueros arrancan más tarde
    const an=Math.max(0,e-Math.max(16.5,(j[2]==='P'?20.6:j[2]==='A'?18.7:19.2)+(tit?0:1)-(j[5]>=75?.8:0)+g()*1.1)),pj=an*(j[2]==='P'?(tit?21:9):tit?(j[2]==='D'?23.5:26):19)*Math.min(1,.57+an*.02)*Math.exp(g()*.2-.02);
    // goles por partido, repartidos como en los planteles de verdad: el 9 que la mete, el volante que llega y el defensor que cabecea
    const go={P:0,D:.037,M:.078,A:.2}[j[2]]*(tit?1.1:.92)*Math.exp(g()*{P:0,D:.62,M:.68,A:.42}[j[2]])*(1+Math.max(-.2,Math.min(.2,(j[5]-t.lv)*.02)));
    j[7]=Math.round(pj);j[8]=Math.min(Math.round(j[7]*{P:0,D:.2,M:.36,A:.66}[j[2]]),Math.max(0,Math.round(j[7]*go+(r()-.5)*.8)));if(j[2]==='P'&&j[7]>120&&r()<.03)j[8]=1;}
  return L;
}
