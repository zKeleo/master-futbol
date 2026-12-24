/* ---------- las camisetas ----------
   Cada club tiene su estilo y sus colores en KIT_T (salen de kits.txt, que arma arma_kits.py con la camiseta titular de cada uno). El estilo se define UNA vez,
   sobre la tela: u es el ángulo alrededor del cuerpo (0 el medio del pecho, positivo hacia la izquierda del jugador, 180 la espalda) y v la altura (0 el hombro,
   1 el borde de abajo). Cada pantalla solo dice dónde cae cada punto de la tela en su dibujo, así las franjas siguen siempre el cuerpo.
   Estilos: l lisa, r a rayas, g bastones anchos, f rayas finas, v franja vertical, w franja vertical con vivos, a aros, o aros finos, h franja horizontal,
   i franja horizontal con vivos, x banda cruzada desde el hombro derecho, z desde el izquierdo, m mitades, q cuartos, c cuadros, y la V, u hombros, s costados, k cruz, j doble franja, d diagonal, t rayas de tres colores */
const KIT_N={l:'Lisa',r:'A rayas',g:'Bastones anchos',f:'Rayas finas',v:'Franja vertical',w:'Franja vertical con vivos',a:'Aros',o:'Aros finos',h:'Franja horizontal',i:'Franja horizontal con vivos',x:'Banda cruzada',z:'Banda cruzada',n:'Banda cruzada doble',m:'Mitades',q:'Cuartos',c:'Cuadros',y:'La V',u:'Hombros',s:'Costados',k:'Cruz',t:'Rayas de tres colores',j:'Doble franja',d:'Diagonal'};
// los paños de cada estilo: [color (1 el segundo, 2 el tercero), u0, u1, arriba en u0, arriba en u1, abajo en u0, abajo en u1]. d: cada cuántos grados va una raya
const kitR=(c,a,b,t=0,z=1)=>[c,a,b,t,t,z,z],kitV=(c,w)=>[kitR(c,-w,w),kitR(c,-180,w-180),kitR(c,180-w,180)],kitVs=(d,w)=>{const o=[];for(let u=0;u<181+w;u+=d)for(const s of u?[1,-1]:[1])o.push(kitR(1,Math.max(-180,s*u-w),Math.min(180,s*u+w)));return o;},kitH=(c,t,z)=>kitR(c,-180,180,t,z);
const kitX=s=>[[1,-82,82,.02,.6,.27,.85],[1,-180,-98,.31,.02,.56,.27],[1,98,180,.6,.31,.85,.56]].map(([c,a,b,t,T,z,Z])=>s>0?[c,a,b,t,T,z,Z]:[c,-b,-a,T,t,Z,z]);
const KIT_P={l:()=>[],r:d=>kitVs(d,d/4),g:d=>kitVs(d*2,d/2),f:d=>kitVs(d*.62,d*.075),v:()=>kitV(1,24),w:()=>[...kitV(2,30),...kitV(1,21)],a:d=>[.08,.28,.48,.68,.88].map(t=>kitH(1,t,t+.1)),o:d=>Array.from({length:9},(_,i)=>kitH(1,.07+i*.105,.11+i*.105)),h:()=>[kitH(1,.33,.57)],i:()=>[kitH(2,.29,.61),kitH(1,.34,.56)],
  t:d=>{const o=[],w=d*.42;let i=0;for(let u=0;u<181;u+=d,i++)for(const s of u?[1,-1]:[1])o.push(kitR(i%2?2:1,Math.max(-180,s*u-w),Math.min(180,s*u+w)));return o;},j:()=>[kitH(1,.3,.41),kitH(2,.45,.56)],d:()=>[[1,-90,90,.12,.86,1,1],[1,-180,-90,.49,.12,1,1],[1,90,180,.86,.49,1,1]],x:()=>kitX(1),z:()=>kitX(-1),n:()=>{const k=[.13,.125];return[...kitX(-1).map(([c,a,b,t,T,z,Z])=>[1,a,b,t,T,t+k[0],T+k[0]]),...kitX(-1).map(([c,a,b,t,T,z,Z])=>[2,a,b,t+k[0],T+k[0],z,Z])];},m:()=>[kitR(1,0,180)],q:()=>[kitR(1,0,180,0,.5),kitR(1,-180,0,.5,1)],c:d=>{const o=[],w=d*.62;for(let i=0;i<6;i++)for(let u=-180+(i%2?w:0);u<179;u+=2*w)o.push(kitR(1,u,Math.min(180,u+w),i/6,(i+1)/6));return o;},
  y:()=>[[1,-72,0,.05,.4,.19,.56],[1,0,72,.4,.05,.56,.19]],u:()=>[kitH(1,-.05,.2)],s:()=>[kitR(1,-122,-60),kitR(1,60,122)],k:()=>[kitR(1,-13,13),kitH(1,.3,.44)]};
const KIT_C={},kitPan=(e,d=24)=>KIT_C[e+d]??=(KIT_P[e]||KIT_P.l)(d);
/* la camiseta de un equipo: {e estilo, a, b, c colores, m color de las mangas (null: las que pida el estilo), sh pantalón, so medias} */
const KIT_T=new Map();`/*KITS*/`.split('\n').forEach(l=>{const[p,r]=l.split('>');if(r)for(const x of r.split('|')){const[n,e,a,b,c,m,sh,so]=x.split(':');KIT_T.set(p+n,[e,a,b,c,m,sh,so]);}});
const SEL_KIT={ARG:'r',PAR:'r',PER:'x',CRO:'c'},KIT_M=new Map();
function kitT(t){
  const[a,b]=colores(t),k=[t.p,t.n,a,b,t.ck||0,t.sel||0].join();let o=KIT_M.get(k);if(o)return o;const f=!t.sel&&KIT_T.get(t.p+t.n),x=v=>v?'#'+v:null;
  if(f&&!t.ck){o={e:f[0],a:x(f[1])||a,b:x(f[2])||b,c:x(f[3]),m:x(f[4]),sh:x(f[5]),so:x(f[6])};}else o={e:t.sel?SEL_KIT[t.p]||'l':f?f[0]:FRANJAS.has(t.n)?'r':'l',a,b};
  const osc=figLum(o.a)<figLum(o.b)?o.a:o.b;o.sh??=o.e==='l'?b:osc;o.so??=o.a;o.c??=o.e==='j'?o.b:figLum(o.b)>.5?'#16244A':'#F2F4F8';KIT_M.set(k,o);return o;
}
const kitCol=(k,c)=>c===2?k.c:c?k.b:k.a,KIT_ARQ={e:'l',a:'#2E9E6B',b:'#14402F',c:'#14402F'};
// cada manga (0 la derecha del jugador, 1 la izquierda): color, y si lleva rayas a lo largo (r) o aros (h)
function kitMan(k,i){if(k.m)return{c:k.m};const e=k.e;return'rgft'.includes(e)?{c:k.a,r:k.b,n:e==='g'?1:e==='f'?0:2}:'ao'.includes(e)?{c:k.a,h:k.b,n:e==='o'?0:1}:e==='c'?{c:k.a,h:k.b,n:1}:e==='m'?{c:i?k.b:k.a}:e==='q'?{c:i?k.b:k.a}:e==='u'?{c:k.b}:{c:k.a};}
// el vivo del cuello y los puños: el color que se despegue de la tela
const kitViv=(k,base)=>{const d=c=>{const n=i=>[0,2,4].map(j=>parseInt(figHex(c).slice(i+j,i+j+2),16));const x=n(0),y=[0,2,4].map(j=>parseInt(figHex(base).slice(j,j+2),16));return Math.hypot(...x.map((v,q)=>v-y[q]));};return d(k.b)>60?k.b:k.c&&d(k.c)>60?k.c:k.b;};
const figHex=c=>{const m=String(c).match(/^#?([0-9a-f]{3}|[0-9a-f]{6})$/i);if(m){const h=m[1];return h.length===3?[...h].map(x=>x+x).join(''):h;}const r=String(c).match(/[\d.]+/g)||[128,128,128];if(/^hsl/.test(c)){const[H,S,L]=r.map(Number),A=S/100*Math.min(L/100,1-L/100),f=n=>{const q=(n+H/30)%12;return Math.round(255*(L/100-A*Math.max(-1,Math.min(q-3,9-q,1)))).toString(16).padStart(2,'0');};return f(0)+f(8)+f(4);}return r.slice(0,3).map(v=>Math.round(+v).toString(16).padStart(2,'0')).join('');};
/* el dibujo de los paños en svg. f(u,v) => [x,y] del punto de la tela; A y B, el pedazo de tela que se ve */
function kitSvg(k,f,A=-90,B=90,d=24,vs=1){
  let o='';for(const c of[2,1]){let q='';for(const[z,a,b,t,T,y,Y]of kitPan(k.e,d)){if(z!==c||b<=A||a>=B)continue;const u0=a===-180&&A<-180?A:Math.max(a,A),u1=b===180&&B>180?B:Math.min(b,B),n=Math.max(1,Math.ceil((u1-u0)/12)),g=u=>(u-a)/(b-a),R=[],S=[],p=(u,v)=>f(u,v).map(x=>x.toFixed(1)).join(' ');
      for(let i=0;i<=n;i++){const u=u0+(u1-u0)*i/n,h=g(u);R.push(p(u,t+(T-t)*h));S.unshift(p(u,y+(Y-y)*h));}
      const m=(u,s)=>{const h=g(u),v0=t+(T-t)*h,v1=y+(Y-y)*h,l=[];for(let i=1;i<vs;i++)l.push(p(u,s>0?v0+(v1-v0)*i/vs:v1-(v1-v0)*i/vs));return l;};q+='M'+[...R,...m(u1,1),...S,...m(u0,-1)].join('L')+'Z';}
    if(q)o+=`<path d="${q}" fill="${kitCol(k,c)}"/>`;}
  return o;
}
// una manga: A y B son sus dos bordes, del hombro al puño (listas de puntos); m es su forma, que la recorta
function kitManga(k,i,m,A,B,id,e=0){
  const s=kitMan(k,i),R=s.r?(s.n===1||e<0?[[.3,.72]]:s.n===0?[[.18,.24],[.47,.53],[.76,.82]]:[[.02,.2],[.4,.6],[.8,.98]]):[],pt=(L,t)=>{const n=L.length-1,q=Math.min(n-1e-6,t*n),j=Math.floor(q);return[0,1].map(x=>L[j][x]+(L[j+1][x]-L[j][x])*(q-j));},H=s.h?(s.n?[[.18,.36],[.54,.72],[.9,1.1]]:[[.15,.21],[.35,.41],[.55,.61],[.75,.81]]):[];
  return`<path d="${m}" fill="${s.c}"/>${R.length||H.length?`<clipPath id="${id}"><path d="${m}"/></clipPath><path clip-path="url(#${id})" d="${R.map(([q,w])=>figTira(A,B,q,w)).join('')}${H.map(([q,w])=>{const w1=Math.min(1,w);const ex=t=>{const a=pt(A,t),b=pt(B,t),d=Math.hypot(b[0]-a[0],b[1]-a[1])||1,x=(b[0]-a[0])/d*e,y=(b[1]-a[1])/d*e;return[[a[0]-x,a[1]-y],[b[0]+x,b[1]+y]];},[p1,p2]=ex(q),[p4,p3]=ex(w1);return'M'+[p1,p2,p3,p4].map(p=>p.map(x=>x.toFixed(1)).join(' ')).join('L')+'Z';}).join('')}" fill="${s.r||s.h}"/>`:''}`;
}
/* la camiseta de frente de los personajes (300x480) */
const KIT_FR=(u,v)=>{const y=(v<=.03?158:178)+v*335,w=y<285?109-(Math.max(205,y)-205)*.25:89;return[150+w*Math.sin(Math.max(-90,Math.min(90,u))*Math.PI/180)/.97,y+9*Math.cos(u*Math.PI/180)];};
const KIT_FM=[['M41 203L46 222L53 252L60 280L64 310L64 343L-4 338V300L14 270L18 235L27 212Z',[[30,196],[17,262],[2,334]],[[50,200],[60,272],[66,340]]]],kitEsp=L=>L.map(([x,y])=>[300-x,y]);
KIT_FM.push(['M259 203L254 222L247 252L240 280L236 310L236 343L304 338V300L286 270L282 235L273 212Z',kitEsp(KIT_FM[0][1]),kitEsp(KIT_FM[0][2])]);
function kitFrente(k){const id='kf'+(++figN),v=kitViv(k,k.a),m0=kitMan(k,0),pu=kitViv({...k,b:k.m&&k.m!==k.a?k.a:k.b},m0.c);
  return`${kitSvg(k,KIT_FR,-90,90,24,4)}${KIT_FM.map(([m,A,B],i)=>kitManga(k,i,m,A,B,id+i)).join('')}<path d="M101 172C111 199 130 212 150 212S189 199 199 172L189 160C182 187 169 199 150 199S118 187 111 160Z" fill="${v}"/>${m0.r?'':`<path d="M4 311L68 321V342L0 334ZM296 311L232 321V342L300 334Z" fill="${pu}"/>`}`;}
/* la camiseta chica: de la cancha, las listas y las fichas */
const KIT_CD='M17 6 L6 13 L11 25 L16 22.5 V46 H44 V22.5 L49 25 L54 13 L43 6 C40 10.5 35.5 12.5 30 12.5 S20 10.5 17 6Z',KIT_CF=(u,v)=>[30+u/90*15,5+v*41],KIT_CM=[['M17 6L6 13L11 25L16 22.5V14Z',[[8,8],[8.5,18],[11.500,25.500]],[[17,6],[16,14],[16.500,23]]],['M43 6L54 13L49 25L44 22.5V14Z',[[52,8],[51.500,18],[48.500,25.500]],[[43,6],[44,14],[43.500,23]]]];
let kitN=0;
function kitCam(k,{w=44,num='',cls='cam',letra='',vb='3 4 54 45',borde=1}={}){
  const id='cam'+(++kitN),cl=figLum(k.a)>.62,v=kitViv(k,k.a),m0=kitMan(k,0),m1=kitMan(k,1),pu=m=>kitViv({...k,b:k.m&&k.m!==k.a?k.a:m.c===k.b?k.a:k.b},m.c);
  return`<svg class="${cls}"${w?` width="${w}" height="${Math.round(w*.84)}"`:''} viewBox="${vb}" aria-hidden="true"><defs><clipPath id="${id}"><path d="${KIT_CD}"/></clipPath></defs><path d="${KIT_CD}" fill="${k.a}"/><g clip-path="url(#${id})">${kitSvg(k,KIT_CF,-96,96,62)}${KIT_CM.map(([m,A,B],i)=>kitManga(k,i,m,A,B,id+'m'+i,-.01)).join('')}${m0.r||m0.h?'':`<path d="M9.300 21.200L16 17.900V23.500L10.500 26.500Z" fill="${pu(m0)}"/><path d="M50.700 21.200L44 17.900V23.500L49.500 26.500Z" fill="${pu(m1)}"/>`}<path d="M17 6C20 10.500 24.500 12.500 30 12.500S40 10.500 43 6L45 7.500C41 13 36 15 30 15S19 13 15 7.500Z" fill="${v}"/></g>${borde?`<path d="${KIT_CD}" fill="none" stroke="#F2F4F8" stroke-width="1.6" stroke-linejoin="round"/>`:''}${num!==''?`<text x="30" y="38" text-anchor="middle"${letra}${cl?' style="stroke:#fff;stroke-width:4.5"':''} fill="${cl?'#0B1530':'#fff'}" stroke="${cl?'#fff':'#0B1530'}" stroke-width="5" stroke-linejoin="round" paint-order="stroke">${num}</text>`:''}</svg>`;
}
