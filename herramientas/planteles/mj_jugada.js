/* Mi jugador: la jugada. Todo lo que está en la cancha pasa por la misma cámara (cam), así las líneas, los pies y los trazos apoyan en el mismo piso.
   Metros: x = hacia el arco (la línea de fondo es 0, la cancha va en negativo), y = hacia la izquierda del ataque (lejos de la cámara), z = altura. */
(()=>{
const R=n=>Math.round(n*10)/10;
const cam=(C,T,F,cx,cy)=>{
  const res=(a,b)=>a.map((v,i)=>v-b[i]),pun=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],uni=a=>{const l=Math.hypot(...a);return a.map(v=>v/l);};
  const f=uni(res(T,C)),r=uni([f[1],-f[0],0]),u=[r[1]*f[2]-r[2]*f[1],r[2]*f[0]-r[0]*f[2],r[0]*f[1]-r[1]*f[0]];
  return(x,y,z=0)=>{const p=res([x,y,z],C),d=pun(p,f);return[cx+F*pun(p,r)/d,cy-F*pun(p,u)/d,F/d];};
};
// la cámara se corre para que el medio del arco caiga en el punto (ax,ay) de la pantalla
const mira=(C,T,F,ax,ay)=>{const q=cam(C,T,F,0,0)(0,0);return cam(C,T,F,ax-q[0],ay-q[1]);};
const CAM=()=>mira([-42,-52,33],[-12,0,0],1500,738,160),CAMG=()=>mira([-40,-50,33],[-8,0,0],1800,720,166);
const pol=(P,l)=>'M'+l.map(q=>{const[a,b]=P(...q);return R(a)+' '+R(b);}).join('L')+'Z';
const arco=(cx,cy,r,a,b,n=40)=>Array.from({length:n+1},(_,i)=>{const t=(a+(b-a)*i/n)*Math.PI/180;return[cx+r*Math.cos(t),cy+r*Math.sin(t)];});
// una cinta de w metros pintada en el piso, siguiendo los puntos l
const cinta=(P,l,w)=>{const A=[],B=[];l.forEach((p,i)=>{const a=l[Math.max(0,i-1)],b=l[Math.min(l.length-1,i+1)],h=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/h*w/2,ny=(b[0]-a[0])/h*w/2;A.push([p[0]+nx,p[1]+ny]);B.unshift([p[0]-nx,p[1]-ny]);});return pol(P,A.concat(B));};
/* --- la cancha y el borde --- */
function cancha(P){
  let h='';const LN=.13,L=(...l)=>cinta(P,l,LN);
  h+=`<rect x="-60" y="-60" width="980" height="520" fill="#101D3D"/>`;
  // tribunas: la del fondo (lejos) y la de atrás del arco, cada una sube hacia afuera
  const Z=i=>1.6+i*.62,D=i=>i*.95,fil=15;
  const lado=(q,a,b)=>{let s='';
    for(let i=0;i<fil;i++){const z=Z(i),o=D(i);s+=`<path d="${pol(P,[q(a,o,z),q(b,o,z),q(b,o+.95,z),q(a,o+.95,z)])}" fill="#1B2C58"/><path d="${pol(P,[q(a,o+.95,z),q(b,o+.95,z),q(b,o+.95,z+.62),q(a,o+.95,z+.62)])}" fill="#14234A"/>`;}
    // la hinchada: cabeza y hombros, apagada para que no compita con la cancha
    const col=['#34498A','#2B3E74','#40558F','#2B3E74','#34498A','#5A3352','#2C5560'],g={};let ca='';
    for(let i=0;i<fil;i++)for(let k=a+.6,n=0;k<b;k+=.8,n++){const v=(n*7+i*13+n*n*3)%17;if(v<3||n%18===17)continue;const[x,y,e]=P(...q(k+(v%3)*.1,D(i)+.5,Z(i)+.25));if(x<-10||x>855||y<-10||y>220)continue;const w=R(e*.29),t=R(e*.42),c=col[(n*5+i*3+v)%7];(g[c]??=[]).push(`M${R(x-w)} ${R(y+2)}v${R(-t)}q0 ${-w} ${w} ${-w}t${w} ${w}v${t}z`);const r=R(e*.17);ca+=`M${R(x-r)} ${R(y-t-w-r*.4)}a${r} ${r} 0 1 0 ${2*r} 0a${r} ${r} 0 1 0 ${-2*r} 0`;}
    for(const c in g)s+=`<path d="${g[c].join('')}" fill="${c}"/>`;s+=`<path d="${ca}" fill="#6B7BA8"/>`;
    // el murito de adelante, en dos tonos
    s+=`<path d="${pol(P,[q(a,-.1,0),q(b,-.1,0),q(b,-.1,.85),q(a,-.1,.85)])}" fill="#1C2F60"/><path d="${pol(P,[q(a,-.1,.85),q(b,-.1,.85),q(b,-.1,1.7),q(a,-.1,1.7)])}" fill="#294078"/><path d="${pol(P,[q(a,-.1,1.6),q(b,-.1,1.6),q(b,-.1,1.75),q(a,-.1,1.75)])}" fill="#4C7FC4"/>`;
    return s;};
  const FX=7,FY=38.5; // dónde empiezan los muros
  h+=lado((k,o,z)=>[k,FY+o,z],-55,FX+16)+lado((k,o,z)=>[FX+o,k,z],-48,FY);
  // pasto: afuera de las líneas más oscuro, adentro a franjas
  h+=`<path d="${pol(P,[[-55,-48],[FX,-48],[FX,FY],[-55,FY]])}" fill="#164F38"/>`;
  for(let i=0;i<10;i++)h+=`<path d="${pol(P,[[-5.5*i,-34],[-5.5*i,34],[-5.5*(i+1),34],[-5.5*(i+1),-34]])}" fill="${i%2?'#1F6B45':'#1B5F40'}"/>`;
  h+=`<path d="${L([-55,34],[0,34])}${L([0,34],[0,-34])}${L([-55,-34],[0,-34])}${L([0,20.16],[-16.5,20.16],[-16.5,20.1])}${L([-16.5,20.16],[-16.5,-20.16])}${L([-16.5,-20.16],[0,-20.16])}${L([0,9.16],[-5.5,9.16])}${L([-5.5,9.16],[-5.5,-9.16])}${L([-5.5,-9.16],[0,-9.16])}${cinta(P,arco(-11,0,9.15,127,233),LN)}${pol(P,arco(-11,0,.22,0,360,14))}" fill="#E4F1E8" opacity=".62"/>`;
  return h;
}
/* --- el arco: postes con volumen y la red cuadriculada --- */
const G={a:3.66,h:2.44,s:.9,f:2.1};
function red(P){ // lo de atrás: piso, red del fondo y de los costados
  const{a,h,s,f}=G,l=(p,q)=>{const[A,B]=P(...p),[C,D]=P(...q);return`M${R(A)} ${R(B)}L${R(C)} ${R(D)}`;};let d='';
  const nv=18,nh=7,at=t=>s+(f-s)*(1-t); // t: 0 piso, 1 arriba
  for(let i=0;i<=nv;i++){const y=-a+2*a*i/nv;d+=l([at(0),y,0],[at(1),y,h])+l([0,y,h],[s,y,h]);}
  for(let i=0;i<=nh;i++){const t=i/nh;d+=l([at(t),-a,h*t],[at(t),a,h*t]);for(const y of[-a,a])d+=l([0,y,h*t],[at(t),y,h*t]);}
  for(const y of[-a,a])for(let i=1;i<5;i++){const x=f*i/5,T=x<=s?1:1-(x-s)/(f-s);d+=l([x,y,0],[x,y,h*T]);}
  d+=l([s/2,-a,h],[s/2,a,h]);
  return`<path d="${pol(P,[[0,-a],[0,a],[f,a],[f,-a]])}" fill="#0C2E22" opacity=".45"/><path d="${pol(P,[[f,-a],[f,a],[s,a,h],[s,-a,h]])}${pol(P,[[0,a],[f,a],[s,a,h],[0,a,h]])}" fill="#0E1A36" opacity=".28"/><path d="${d}" stroke="#DCE5F2" stroke-opacity=".5" stroke-width=".8" fill="none"/><path d="${l([f,-a,0],[f,a,0])}${l([f,-a,0],[s,-a,h])}${l([f,a,0],[s,a,h])}${l([s,-a,h],[s,a,h])}${l([0,-a,h],[s,-a,h])}${l([0,a,h],[s,a,h])}${l([0,-a,0],[f,-a,0])}${l([0,a,0],[f,a,0])}" stroke="#A9B6CF" stroke-width="1.3" fill="none"/>`;
}
function palos(P){const{a,h}=G,[x1,y1,e]=P(0,a,0),[x2,y2]=P(0,a,h),[x3,y3]=P(0,-a,h),[x4,y4]=P(0,-a,0),w=e*.17;return`<path d="M${R(x1)} ${R(y1)}L${R(x2)} ${R(y2)}L${R(x3)} ${R(y3)}L${R(x4)} ${R(y4)}" stroke="#fff" stroke-width="${R(w)}" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M${R(x3+w*.28)} ${R(y3+2)}L${R(x4+w*.28)} ${R(y4)}" stroke="#B9C5DA" stroke-width="${R(w*.36)}" fill="none"/>`;}
/* --- los futbolistas: pies en 0,0 y 100 de alto. Cada pose dice dónde va la cadera (c), cuánto se inclina (a), los tobillos y las manos; las rodillas y los
   codos los calcula la cuenta de dos huesos, así brazos y piernas miden siempre lo mismo. n: el lado cercano, f: el lejano. Miran hacia la derecha.
   De frente, el lado cercano queda a la izquierda del dibujo; de espaldas, a la derecha --- */
const PO={
  lleva:{c:[0,-46.5],a:11,n:[11,-4],f:[-21,-13],mn:[-13,-57],mf:[21,-62]},
  corre:{c:[0,-47],a:12,n:[-23,-16],f:[15,-5],mn:[19,-69],mf:[-13,-57]},
  trota:{c:[0,-47.500],a:7,n:[8,-4],f:[-16,-11],mn:[-10,-58],mf:[21,-65]},
  parado:{c:[0,-47.500],a:2,n:[-9,-4],f:[9,-4],mn:[-17,-53],mf:[17,-54]},
  marca:{c:[-1,-41.500],a:15,n:[-15,-4],f:[13,-4],mn:[-11,-47],mf:[25,-54]},
  ataja:{c:[-1,-38.500],a:15,n:[-16,-4],f:[15,-4],mn:[-15,-42],mf:[30,-49],cn:-1},
  festeja:{c:[0,-47.500],a:-2,n:[-8,-4],f:[8,-15],mn:[-19,-111],mf:[17,-111],cn:1,cf:-1},
  lamenta:{c:[0,-47.500],a:3,n:[-8,-4],f:[8,-4],mn:[-6,-97],mf:[11,-96],cn:1,cf:-1,g:10},
  llega:{c:[0,-47],a:13,n:[-22,-15],f:[14,-5],mn:[27,-86],mf:[31,-79],cn:-1},
  estira:{c:[0,-47],a:5,n:[-12,-6],f:[7,-2],mn:[12,-109],mf:[19,-104],cn:1,cf:-1,g:8}};
const BR=()=>{const[a,b]=colores(S.teams[M.bos]);return{a,b,fr:1,sh:'#14263A',me:b,mv:a,bo:'#F2F4F8'};},NA={a:'#F4F6FA',b:'#2A4FA8',sh:'#2A4FA8',me:'#2A4FA8',mv:'#E2483F',bo:'#1B2230'},AR={a:'#E79A45',b:'#A8641C',sh:'#26324A',me:'#E79A45',mv:'#A8641C',bo:'#F2F4F8',gu:'#F2F4F8'};
let id=0;
const ROD=[23.500,21.500],COD=[15.500,14.500];
// la articulación del medio entre a y b, para huesos de largo l; q dice hacia qué lado dobla. Si b queda muy lejos, se acerca
const dobla=(a,b,l,q)=>{let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1;const mx=(l[0]+l[1])*.985;if(d>mx){dx*=mx/d;dy*=mx/d;d=mx;}const t=(l[0]*l[0]-l[1]*l[1]+d*d)/(2*d),h=Math.sqrt(Math.max(0,l[0]*l[0]-t*t))*q,u=[dx/d,dy/d];return[[a[0]+u[0]*t-u[1]*h*-1,a[1]+u[1]*t+u[0]*h*-1],[a[0]+dx,a[1]+dy]];};
// un músculo: dos redondeles de distinto tamaño unidos
const hz=(a,b,r,s)=>{const d=Math.hypot(b[0]-a[0],b[1]-a[1])||.01,t=Math.atan2(b[1]-a[1],b[0]-a[0]),f=Math.acos(Math.max(-1,Math.min(1,(r-s)/d))),p=(c,q,o)=>`${R(c[0]+q*Math.cos(o))} ${R(c[1]+q*Math.sin(o))}`;
  return`M${p(a,r,t+f)}L${p(b,s,t+f)}A${s} ${s} 0 ${s>r?1:0} 0 ${p(b,s,t-f)}L${p(a,r,t-f)}A${r} ${r} 0 ${r>=s?1:0} 0 ${p(a,r,t+f)}Z`;};
function fig(po,k,{piel='#D9A27C',som='#B98160',pelo='#2A1C16',atras=0,num='',cor=0,izq=0}={}){
  const p0=PO[po],p=atras?{...p0,n:p0.f,f:p0.n,mn:p0.mf,mf:p0.mn,cn:p0.cf,cf:p0.cn,...(p0.mf[1]>-75?{mn:[p0.c[0]+19+p0.a*.35,-51],cn:1}:{})}:p0,i='jgf'+(++id),an=p.a*Math.PI/180,L=(x,y)=>[p.c[0]+x*Math.cos(an)-y*Math.sin(an),p.c[1]+x*Math.sin(an)+y*Math.cos(an)],me=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t],n=atras?1:-1;
  const B=(a,b,w,c,o)=>[c,...(o?['#071022']:[])].map((q,j)=>`<path d="M${R(a[0])} ${R(a[1])}L${R(b[0])} ${R(b[1])}" stroke="${q}" stroke-width="${w}"${j?' opacity=".2"':''}/>`).join('');
  const O=d=>`<path d="${d}" fill="#071022" opacity=".18"/>`,F=(d,c,o)=>`<path d="${d}" fill="${c}"/>${o?O(d):''}`;
  const pierna=(t,l,o)=>{const c=L(l*4.200,-1),[r,q]=dobla(c,t,ROD,1),pl=o?som:piel,an2=Math.atan2(q[1]-r[1],q[0]-r[0])*180/Math.PI-90,lev=t[1]<-7,g=lev?Math.max(-10,Math.min(70,an2*.95)):Math.max(-6,Math.min(6,an2*.2)),ga=me(r,q,.36);
    return F(hz(c,r,6,4.300),pl)+F(hz(r,me(r,q,.3),4.100,3.900),pl)
      +F(hz(me(r,q,.24),ga,4.050,4.300)+hz(ga,q,4.300,2.700),k.me,o)+B(me(r,q,.13),me(r,q,.27),8.300,k.mv,o)
      +`<g transform="translate(${R(q[0])} ${R(q[1])}) rotate(${R(g)})"><path d="M-3.100 -2.600C-4.400 .5 -4.600 2.600 -4 4H9.200C10.400 1.800 7.600 .2 4.600 -.8C3.200 -1.400 3 -2 2.900 -2.800Z" fill="${k.bo}"/>${o?'<path d="M-3.100 -2.600C-4.400 .5 -4.600 2.600 -4 4H9.200C10.400 1.800 7.600 .2 4.600 -.8C3.200 -1.400 3 -2 2.900 -2.800Z" fill="#071022" opacity=".18"/>':''}</g>`
      +F(hz(c,me(c,r,.72),7,6.300),k.sh,0)+(o?O(hz(c,me(c,r,.72),7,6.300)):'');};
  const brazo=(t,l,o,q)=>{const h=L(l*(l===n?9.600:8.200),-26.200),[c,m]=dobla(h,t,COD,q),pl=o?som:piel,ma=me(c,m,1.120);
    if(k.gu)return F(hz(h,c,4.900,3.900)+hz(c,me(c,m,.92),3.900,3.200),k.a,o)+B(me(c,m,.8),me(c,m,.98),7.200,k.b,o)+F(hz(me(c,m,1),me(c,m,1.260),3.700,4.300)+hz(me(c,m,1.050),[me(c,m,1.200)[0]+(m[1]-c[1])*.24,me(c,m,1.200)[1]-(m[0]-c[0])*.24],1.700,1.700),k.gu,o);
    return F(hz(h,c,3.900,3.200)+hz(c,m,3.200,2.300),pl)+F(hz(m,ma,2.500,2.700),pl)+(o?'':`<path d="${hz([h[0]+1,h[1]+1.300],[me(h,c,.8)[0]+1,me(h,c,.8)[1]+1.300],4.900,4.900)}" fill="#071022" opacity=".16"/>`)+F(hz(h,me(h,c,.5),4.900,4.900),k.a,o)+B(me(h,c,.5),me(h,c,.74),9.800,k.a,o)+B(me(h,c,.74),me(h,c,.9),9.800,k.b,o);};
  const T='M-4.200 -31.600C-7 -31 -12.200 -30.600 -13 -25.500C-12.400 -20 -10.600 -15 -10 -9L-10 2.500C-5 5 5 5 9.600 2.500L9.600 -9C10.200 -15 11.600 -20 12 -25.500C11.400 -30.400 7 -31 4.200 -31.600Q0 -29 -4.200 -31.600Z';
  const cu=L(0,-30),ca=[cu[0]+Math.sin(an*.7)*11.800+1.200,cu[1]-Math.cos(an*.7)*11.800],gi=R(p.a*.45+(p.g||0));
  const cara=atras?`<ellipse cx="7" cy="1" rx="1.700" ry="2.500" fill="${som}"/><path d="M-7.400 1.500C-9 -7 -5 -10.800 0 -10.800C5.600 -10.800 8.700 -7 7.300 1C6.500 5 4 7.600 0 7.600C-3.800 7.600 -6.700 5.200 -7.400 1.500Z" fill="${piel}"/><path d="M-7.900 1.500C-9.800 -7.500 -5.300 -11.800 0 -11.800C6 -11.800 9.400 -7.500 7.900 .5C7 1.500 6.500 -.5 6 -1.500C5.600 2.500 4 5 0 5.200C-3.800 5 -6.600 4.600 -7.900 1.500Z" fill="${pelo}"/>`
    :`<path d="M-6.900 -1.500C-7 -8 -3.500 -10.300 1 -10.300C5.800 -10.300 7.700 -7 7.300 -1.500C7 3.800 4.600 8.300 1.700 8.300C-2.500 8.300 -6.500 4.500 -6.900 -1.500Z" fill="${piel}"/>${cor===1?`<path d="M-4.500 2.500C-2 5 4 5.400 6.900 2.400C6.400 6.400 4 8.700 1.700 8.700C-1.300 8.700 -3.700 6.300 -4.500 2.500Z" fill="${pelo}" opacity=".85"/>`:''}<path d="M-7.600 -.5C-9.600 -8 -5.200 -12.300 1 -12.100C7 -12 9.300 -8.200 7.700 -4.600C5 -6.800 1.500 -6 -2.600 -6.900C-3.600 -4.600 -4.600 -3.300 -5 -.8Z" fill="${pelo}"/><ellipse cx="-5.700" cy="-.2" rx="1.700" ry="2.400" fill="${som}"/><circle cx="1.700" cy="-1.200" r="1" fill="#1B1512"/><circle cx="5.500" cy="-1.300" r=".9" fill="#1B1512"/>${po==='festeja'||po==='llega'?'<path d="M.8 2.700Q3.600 3.900 6 2.400Q5.500 6 3.200 6Q1.300 5.800 .8 2.700Z" fill="#fff"/>':cor===1?'':`<path d="M2.200 4.200Q3.800 4.800 5.200 4" stroke="${som}" stroke-width="1" fill="none" stroke-linecap="round"/>`}`;
  const cabeza=`<path d="${hz(cu,[ca[0]-1,ca[1]+3],3.700,3.500)}" fill="${som}"/><g transform="translate(${R(ca[0])} ${R(ca[1])}) rotate(${gi})">${cara}</g>`;
  const cn=p.cn??-1,cf=p.cf??-1,arr=p.mn[1]<-80; // con los brazos arriba, la cabeza va adelante del brazo lejano y el cercano no tapa la cara
  return`<g>${brazo(p.mf,-n,1,cf)}${pierna(p.f,-n,1)}${pierna(p.n,n,0)}
<g transform="translate(${p.c[0]} ${p.c[1]}) rotate(${p.a})"><clipPath id="${i}"><path d="${T}"/></clipPath><path d="M-10 -1H9.600V4C6 8 -6 8 -10 4Z" fill="${k.sh}"/><path d="${T}" fill="${k.a}"/><g clip-path="url(#${i})">${k.fr?[-10.400,-4.800,.8,6.400].map(x=>`<rect x="${x}" y="-40" width="2.900" height="50" fill="${k.b}"/>`).join(''):''}<path d="M${-n*14} -40H${-n*7.500}C${-n*5.500} -20 ${-n*6.500} -8 ${-n*6} 8H${-n*14}Z" fill="#071022" opacity=".14"/></g><path d="M-4.200 -31.400Q0 -28.400 4.200 -31.400" stroke="${k.fr?k.a:k.b}" stroke-width="1.700" fill="none" stroke-linecap="round"/>${num?`<text class="jg-nu"${izq?' transform="scale(-1 1)"':''} x="0" y="${atras?-11:-8.500}" text-anchor="middle" font-size="${atras?18:14}" font-weight="800" fill="#fff" stroke="#0B1530" stroke-width="3.200" stroke-linejoin="round" paint-order="stroke">${num}</text>`:''}</g>
${arr&&po!=='lamenta'?brazo(p.mn,n,0,cn)+cabeza:cabeza+brazo(p.mn,n,0,cn)}</g>`;
}
const ALTO=2.5; // un poco más altos que en la realidad, para que se lean en el celular
// j: {x,y,po,k,izq,al,...}: al = salto en metros
function pone(P,j){const[x,y,e]=P(j.x,j.y),z=e*ALTO/100*(j.es||1);return`<ellipse cx="${R(x+e*(j.gi?1.15:.12))}" cy="${R(y)}" rx="${R(e*(j.gi?1.35:.74))}" ry="${R(e*.27)}" fill="#06140E" opacity=".38"/><g transform="translate(${R(x)} ${R(y-(j.al||0)*e)}) scale(${R((j.izq?-1:1)*z*100)/100} ${R(z*100)/100})${j.gi?` rotate(${j.gi})`:''}">${fig(j.po,j.k,j)}</g>`;}
const pelota=(P,x,y,z=0,s=1)=>{const[a,b,e]=P(x,y,z+.17),r=R(e*.23*s),[c,d]=P(x,y,0);return`<ellipse cx="${R(c+1)}" cy="${R(d)}" rx="${R(r*1.1)}" ry="${R(r*.45)}" fill="#06140E" opacity=".4"/><g transform="translate(${R(a)} ${R(b)}) scale(${R(r*10)/100})"><circle r="10" fill="#fff"/><path d="M0 -4.200L4 -1.300L2.500 3.400H-2.500L-4 -1.300Z M-3 -9.500L0 -7.500L3 -9.500Z M9.700 -2L7.300 .3L8.600 4.500Z M-9.700 -2L-7.300 .3L-8.600 4.500Z M-4.500 8.800L-3.800 6L-7 6.500Z M4.500 8.800L3.800 6L7 6.500Z" fill="#1B2230"/></g>`;};
const letrero=(x,y,t)=>`<text x="${R(x)}" y="${R(y)}" text-anchor="middle" font-size="13.500" font-weight="700" fill="#fff" stroke="#0B2A1E" stroke-width="3.200" stroke-linejoin="round" paint-order="stroke">${t}</text>`;
/* --- los trazos de la pizarra --- */
const curva=(ps,n=22)=>{const o=[];for(let i=0;i<ps.length-1;i++){const a=ps[Math.max(0,i-1)],b=ps[i],c=ps[i+1],d=ps[Math.min(ps.length-1,i+2)];for(let k=0;k<n;k++){const t=k/n;o.push([0,1].map(q=>.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t*t*t)));}}o.push(ps[ps.length-1]);return o;};
const bez=(a,b,c)=>[0,.14,.28,.42,.56,.7,.85,1].map(t=>[0,1].map(q=>(1-t)*(1-t)*a[q]+2*t*(1-t)*b[q]+t*t*c[q]));
const camino=ps=>{
  const l=curva(ps),lar=q=>q.reduce((s,p,i)=>i?s+Math.hypot(p[0]-q[i-1][0],p[1]-q[i-1][1]):0,0);
  // puntos parejos cada 10 cm; la cinta termina donde empieza la punta
  const T=lar(l),en=d=>{let s=0;for(let i=1;i<l.length;i++){const h=Math.hypot(l[i][0]-l[i-1][0],l[i][1]-l[i-1][1]);if(s+h>=d)return[0,1].map(q=>l[i-1][q]+(l[i][q]-l[i-1][q])*(d-s)/h);s+=h;}return l[l.length-1];};
  const tr=(a,b)=>{const o=[];for(let d=a;d<b;d+=.1)o.push(en(d));o.push(en(b));return o;};
  return{T,en,tr};
};
function trazo(P,ps,c,tipo){
  const W=.3,PU=1.15,{T,en,tr}=camino(ps);
  let D='';const fin=T-PU*.8;
  if(tipo==='pase'){const n=Math.round((fin+.55)/1.35),pa=(fin+.55)/n;for(let i=0;i<n;i++)D+=cinta(P,tr(i*pa,i*pa+pa-.55),W);}
  else if(tipo==='encara'){const q=tr(0,fin),o=q.map((p,i)=>{const d=i*.1,m=.4*Math.max(0,Math.min(1,d/.8,(fin-d)/1.2))*Math.sin(d/1.9*2*Math.PI);return[p[0]+m*.5,p[1]+m*.866];});D=cinta(P,o,W*.92);}
  else if(tipo==='barrida'){const q=tr(0,fin);for(const m of[-.27,.27])D+=cinta(P,q.map((p,i)=>{const a=q[Math.max(0,i-1)],b=q[Math.min(q.length-1,i+1)],h=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return[p[0]-(b[1]-a[1])/h*m,p[1]+(b[0]-a[0])/h*m];}),.2);}
  else if(tipo==='aire'){const n=Math.round(fin/.95);for(let i=0;i<n;i++)D+=pol(P,arco(...en(i*fin/n),.29,0,360,16));}
  else D=cinta(P,tr(0,fin),W*1.25);
  const f=en(T),g=en(T-.9),h=Math.hypot(f[0]-g[0],f[1]-g[1]),u=[(f[0]-g[0])/h,(f[1]-g[1])/h],b=[f[0]-u[0]*PU,f[1]-u[1]*PU],s=.62;
  const PT=pol(P,[f,[b[0]-u[1]*s,b[1]+u[0]*s],[b[0]+u[1]*s,b[1]-u[0]*s]]);
  const q=`<path d="${D}"/><path d="${PT}"/>`;return`<g transform="translate(0 1.600)" fill="#06140E" opacity=".35">${q}</g><g fill="${c}">${q}</g>`;
}
// los trazos que no terminan en punta: muro (cierra un pase), linea (tapar el arco parado) y pasos (salir achicando)
function marca(P,ps,c,tipo){
  const{T,en,tr}=camino(ps),u=d=>{const a=en(Math.max(0,d-.3)),b=en(Math.min(T,d+.3)),h=Math.hypot(b[0]-a[0],b[1]-a[1]);return[(b[0]-a[0])/h,(b[1]-a[1])/h];},tope=(d,r,w)=>{const p=en(d),v=u(d);return cinta(P,[[p[0]-v[1]*r,p[1]+v[0]*r],[p[0]+v[1]*r,p[1]-v[0]*r]],w);};
  let q='';const h=d=>q+=`<path d="${d}"/>`;
  if(tipo==='muro'){h(cinta(P,tr(0,T),.34));h(tope(T,1.15,.46));}
  else if(tipo==='linea'){h(cinta(P,tr(0,T),.34));h(tope(.05,.62,.34));h(tope(T-.05,.62,.34));}
  else{const n=Math.round(T/1.15);for(let i=0;i<=n;i++){const d=i*T/n,p=en(d),v=u(d),k=(a,b)=>[p[0]+v[0]*a-v[1]*b,p[1]+v[1]*a+v[0]*b];h(pol(P,[k(0,0),k(-.55,.62),k(-1,.62),k(-.45,0),k(-1,-.62),k(-.55,-.62)]));}}
  return`<g><g transform="translate(0 1.600)" fill="#06140E" opacity=".35">${q}</g><g fill="${c}">${q}</g></g>`;
}
// lo que busca el rival: blanco, fino y punteado
function amenaza(P,ps){
  const{T,en,tr}=camino(ps),n=Math.round(T/.62);let D='';for(let i=0;i<n-1;i++)D+=cinta(P,tr(i*T/n,i*T/n+.3),.12);
  const f=en(T),g=en(T-.6),h=Math.hypot(f[0]-g[0],f[1]-g[1]),v=[(f[0]-g[0])/h,(f[1]-g[1])/h],k=(a,b)=>[f[0]+v[0]*a-v[1]*b,f[1]+v[1]*a+v[0]*b];
  return`<path d="${D}${cinta(P,[k(-.62,.42),k(0,0)],.13)}${cinta(P,[k(-.62,-.42),k(0,0)],.13)}" fill="#fff" opacity=".72"/>`;
}
const C3={tiro:'#FF8A80',pase:'#F7D259',encara:'#7CCBF7'};
// en el botón, el mismo tipo de trazo y a dónde va: el arco, el compañero o el rival que dejás atrás
const IC={tiro:'<path d="M4 29L31 14" stroke-width="4"/><path d="M31 24V4H49V24" stroke="#F2F4F8" stroke-width="2.600"/><path d="M37 4V20M43 4V20M31 10H49M31 16H49" stroke="#F2F4F8" stroke-opacity=".4" stroke-width="1.200"/>',
  pase:'<path d="M4 28C10 16 20 10 33 11" stroke-width="3.800" stroke-dasharray="6 6.500"/><circle cx="43" cy="8" r="3.800" fill="#F2F4F8" stroke="none"/><path d="M36.500 23C36.500 11.500 49.500 11.500 49.500 23Z" fill="#F2F4F8" stroke="none"/>',
  encara:'<circle cx="26" cy="6" r="3.800" fill="#F2F4F8" stroke="none" opacity=".75"/><path d="M19.500 20C19.500 9.500 32.500 9.500 32.500 20Z" fill="#F2F4F8" stroke="none" opacity=".75"/><path d="M3 21C6 15 9 15 12 21S18 31 23 29S30 24 34 27S42 27 48 16" stroke-width="3.800"/>'};
// de defensa, de arquero y de volante
const mono=(x,y,o='',k=1)=>`<g transform="translate(${x} ${y}) scale(${k})" fill="#F2F4F8" stroke="none"${o}><circle cy="-11.500" r="3.600"/><path d="M-6 2.500C-6 -8.500 6 -8.500 6 2.500Z"/></g>`,bocha=(x,y)=>`<circle cx="${x}" cy="${y}" r="6" fill="#F2F4F8" stroke="none"/><path d="M${x} ${y-2.400}l2.300 1.700-.9 2.700h-2.800l-.9-2.700z" fill="#192950" stroke="none"/>`,palitos='<path d="M28 26V5H49V26" stroke="#F2F4F8" stroke-width="2.600"/><path d="M35 6V25M42 6V25M28 12H49M28 19H49" stroke="#F2F4F8" stroke-opacity=".3" stroke-width="1.200"/>';
Object.assign(IC,{
  trabar:`<path d="M4 27L30 15" stroke-width="4.200"/><path d="M24 9.500L33 13.500L29.500 22.500" stroke-width="3.600"/>${bocha(44,10)}`,
  tapar:'<path d="M20 4L50 30" stroke="#F2F4F8" stroke-width="2.200" stroke-dasharray="1 5"/><path d="M5 28L31 18" stroke-width="4.200"/><path d="M27 7.500L36 28" stroke-width="4.600"/>',
  barrida:'<path d="M3 18.500H27M3 27.500H27" stroke-width="3.200"/><rect x="36" y="7" width="13" height="19" rx="2" fill="#F7D259" stroke="none" transform="rotate(10 42 16)"/>',
  achicar:`<path d="M5 10L12 18L5 26M17 10L24 18L17 26M29 10L36 18L29 26" stroke-width="3.800"/>${bocha(46,18)}`,
  linea:`<g transform="translate(-12.500 -3)">${palitos}</g><path d="M11 30H41M11 26V33M41 26V33" stroke-width="3.400"/>`,
  palo:`${palitos}<path d="M4 29C9 15 16 11 24 12" stroke-width="3.800" stroke-dasharray="6 6.500"/>`,
  filtrar:`${mono(25,10.500,'',.72)}${mono(25,32,'',.72)}<path d="M3 17H49" stroke-width="3.800" stroke-dasharray="6 6.500"/>`,
  banda:`<path d="M47 3V31" stroke="#F2F4F8" stroke-width="2.600"/><path d="M4 28C10 14 18 8 26 7" stroke-width="4.600" stroke-dasharray=".1 7.200"/>${mono(37,25)}`,
  afuera:'<path d="M3 30C16 29 25 25 33 16" stroke-width="4"/><path d="M33 22V4H50V22" stroke="#F2F4F8" stroke-width="2.600"/><path d="M39 5V21M44.500 5V21M33 10H50M33 16H50" stroke="#F2F4F8" stroke-opacity=".3" stroke-width="1.200"/>'});
const boton=(k,t,q,d,c=C3[k])=>`<button class="btn" style="--c:${c}"><svg viewBox="0 0 52 34" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${IC[k]}</svg><span><b>${t}</b><small><em>${q}</em>, ${d}</small></span></button>`;
const YO={piel:'#E2AD86',som:'#C68B66',pelo:'#3B271D'};
const orden=l=>l.sort((a,b)=>b.y*1-a.y*1+(a.x-b.x)*-.5);
__mj.poses=()=>`<div class="ptd jg" style="background:#1F6B45"><svg viewBox="0 0 844 390" style="position:absolute;inset:0;width:100%;height:100%"><rect width="844" height="390" fill="#1F6B45"/>${Object.keys(PO).flatMap((k,i)=>[[k,i,0],[k,i,1]]).map(([k,i,q])=>`<g transform="translate(${45+i*84} ${175+q*195}) scale(1.35)">${fig(k,q?(k==='ataja'||k==='estira'?AR:BR()):(k==='ataja'?AR:NA),{num:q?9:'',atras:q&&k!=='ataja'&&k!=='estira'?1:0,cor:i%2})}</g>`).join('')}</svg></div>`;
__mj.jugada=()=>{
  const P=CAM(),B=BR(),yo={x:-22.1,y:.6,po:'lleva',k:B,num:19,atras:1,...YO},ra={x:-19.8,y:11.1,po:'corre',k:B,piel:'#8A5A3C',som:'#6F452C',pelo:'#17120F'};
  const J=[yo,ra,{x:-8.2,y:-10,po:'trota',k:B,pelo:'#8A5227',piel:'#F0C3A0',som:'#DDA47F'},
    {x:-17.3,y:-3.2,po:'marca',k:NA,izq:1,pelo:'#241A15',cor:1},{x:-13.3,y:10,po:'parado',k:NA,izq:1,piel:'#C48A62',som:'#A87049',pelo:'#120E0C'},{x:-6.7,y:-5.6,po:'trota',k:NA,izq:1,piel:'#F0C3A0',som:'#DDA47F',pelo:'#6B4425'},
    {x:-1.3,y:.5,po:'ataja',k:AR,izq:1}];
  const[yx,yy,ye]=P(yo.x,yo.y),[rx,ry,re]=P(ra.x,ra.y),bal=[yo.x+1.05,yo.y-.1];
  return`<div class="ptd jg"><svg class="jg-c" viewBox="0 0 844 390" preserveAspectRatio="xMidYMid slice" role="img" aria-label="La jugada vista desde arriba: tenés la pelota cerca del área, con Ramírez a la izquierda y un defensa adelante">${cancha(P)}${red(P)}${palos(P)}
${trazo(P,bez([bal[0]+.15,bal[1]+.75],[-13.4,8.6],[-.1,-2.2]),C3.tiro,'tiro')}${trazo(P,[[-22.9,2.3],[-23.5,4.8],[-22.6,8],[-20.35,10.6]],C3.pase,'pase')}${trazo(P,[[bal[0]+.3,bal[1]-.6],[-18.2,-5],[-14.8,-5.1],[-10.8,-3.3]],C3.encara,'encara')}
<ellipse cx="${R(yx)}" cy="${R(yy)}" rx="${R(ye*1.15)}" ry="${R(ye*.62)}" fill="#fff" fill-opacity=".12" stroke="#fff" stroke-width="2.400"/>${orden(J).map(j=>pone(P,j)+(j===yo?pelota(P,...bal):'')).join('')}${letrero(rx+3,ry-re*ALTO*1.02-7,'Ramírez')}${letrero(yx,yy+ye*.62+15,'Silvera')}</svg>
<header class="pt-cab"><span class="pz"><b>Tu jugada</b><i class="num">2 de 4</i></span></header>${mjMarca(M.bos,M.nac,'0 - 1',"63'")}
<div class="jg-op">${boton('tiro','Pegarle al arco','Difícil','tu remate es 62')}${boton('pase','Pase a Ramírez','Fácil','tu pase es 58')}${boton('encara','Encarar','Parejo','tu gambeta es 66')}</div></div>`;
};
/* --- según tu puesto: con la pelota el arco queda a la derecha; cuando te toca defender, a la izquierda --- */
const espejo=P=>(x,y,z=0)=>{const[a,b,e]=P(x,y,z);return[844-a,b,e];};
const AQ={a:'#8F7AD6',b:'#6E59B8',sh:'#1C2440',me:'#8F7AD6',mv:'#6E59B8',bo:'#F2F4F8',gu:'#F2F4F8'}; // el buzo de tu arquero: un color que no usa nadie más
const anillo=(P,j)=>{const[x,y,e]=P(j.x,j.y);return`<ellipse cx="${R(x)}" cy="${R(y)}" rx="${R(e*1.15)}" ry="${R(e*.62)}" fill="#fff" fill-opacity=".12" stroke="#fff" stroke-width="2.400"/>`;};
const abajo=(P,j,t)=>{const[x,y,e]=P(j.x,j.y);return letrero(x,y+e*.62+15,t);},arriba=(P,j,t,dx=0,dy=0)=>{const[x,y,e]=P(j.x,j.y);return letrero(x+dx,y-e*ALTO*1.02-7+dy,t);};
const escena=({P,desc,tr,J,yo,bal,let:L,nu,res,min,bot})=>`<div class="ptd jg"><svg class="jg-c" viewBox="0 0 844 390" preserveAspectRatio="xMidYMid slice" role="img" aria-label="${desc}">${cancha(P)}${red(P)}${palos(P)}${tr}${anillo(P,yo)}${orden(J).map(j=>pone(P,j)+(j.pel?pelota(P,...bal):'')).join('')}${L}</svg>
<header class="pt-cab"><span class="pz"><b>Tu jugada</b><i class="num">${nu}</i></span></header>${mjMarca(M.bos,M.nac,res,min)}<div class="jg-op an">${bot}</div></div>`;
const PC={p1:{piel:'#8A5A3C',som:'#6F452C',pelo:'#17120F'},p2:{piel:'#F0C3A0',som:'#DDA47F',pelo:'#8A5227'},p3:{piel:'#C48A62',som:'#A87049',pelo:'#120E0C'},p4:{piel:'#D9A27C',som:'#B98160',pelo:'#241A15',cor:1},p5:{piel:'#F0C3A0',som:'#DDA47F',pelo:'#6B4425'},p6:{piel:'#E2AD86',som:'#C68B66',pelo:'#2A1C16'}};
__mj.jugadadef=()=>{
  const P=espejo(CAM()),B=BR(),yo={x:-14.6,y:-3,po:'marca',k:B,num:4,...PC.p4},c={x:-23.5,y:4.4,po:'lleva',k:NA,izq:1,atras:1,num:9,pel:1,...PC.p3},s={x:-14.9,y:11.5,po:'corre',k:NA,izq:1,...PC.p2};
  return escena({P,yo,bal:[-22.6,3.4],desc:'Un delantero de Nacional viene con la pelota hacia tu arco y otro entra solo por el costado',nu:'1 de 3',res:'1 - 0',min:"78'",
    J:[yo,c,s,{x:-21.500,y:13.700,po:'corre',k:B,izq:1,...PC.p1},{x:-28.300,y:7.100,po:'corre',k:B,izq:1,...PC.p5},{x:-1.200,y:-.8,po:'ataja',k:AQ,...PC.p6}],
    tr:amenaza(P,[[-22.300,3.900],[-15.800,5],[-8.600,6]])+amenaza(P,[[-22.900,2.400],[-21.600,-1.100],[-19.400,-4.400],[-17.700,-5.500]])+marca(P,[[-14.700,-.7],[-15.200,2.600],[-15.800,4.600]],C3.pase,'muro')+trazo(P,[[-16.200,-2.100],[-18.900,.7],[-22,2.900]],C3.tiro,'tiro')+trazo(P,[[-16.700,-3.500],[-18.800,-3.200],[-21.200,-1.900]],C3.encara,'barrida'),
    let:abajo(P,yo,'Techera'),
    bot:boton('trabar','Salirle a trabar','Parejo','tu quite es 64',C3.tiro)+boton('tapar','Tapar el pase','Fácil','tu marca es 67',C3.pase)+boton('barrida','Tirarte al piso','Difícil','si fallás es amarilla',C3.encara)});
};
__mj.jugadaarq=()=>{
  const P=espejo(mira([-40,-50,33],[-8,0,0],1800,720,172)),B=BR(),yo={x:-6,y:1.200,po:'ataja',k:AQ,num:1,...PC.p6},c={x:-15.500,y:4.400,po:'lleva',k:NA,izq:1,atras:1,num:9,pel:1,...PC.p3},bal=[-14.500,3.300];
  return escena({P,yo,bal,desc:'Mano a mano: un delantero de Nacional quedó solo frente a vos',nu:'3 de 3',res:'2 - 1',min:"88'",
    J:[yo,c,{x:-19.500,y:5,po:'corre',k:B,izq:1,...PC.p4},{x:-13.200,y:11,po:'trota',k:NA,izq:1,...PC.p2},{x:-17.200,y:11.400,po:'corre',k:B,izq:1,...PC.p1}],
    tr:amenaza(P,[[-14,3.200],[-.2,3.200]])+amenaza(P,[[-14,2.700],[-.2,-3.200]])+marca(P,[[-8.500,1.750],[-12.300,2.650]],C3.tiro,'pasos')+marca(P,[[-1.300,-1.700],[-1.300,2.700]],C3.pase,'linea')+trazo(P,[[-6.300,-.6],[-5.400,-3.300],[-3.400,-4.700],[-.7,-3.700]],C3.encara,'pase'),
    let:arriba(P,yo,'Ferro',4,8),
    bot:boton('achicar','Salir a achicar','Parejo','tu salida es 66',C3.tiro)+boton('linea','Aguantar en la línea','Difícil','tus reflejos son 71',C3.pase)+boton('palo','Jugártela a un palo','Difícil','es a todo o nada',C3.encara)});
};
__mj.jugadavol=()=>{
  const P=mira([-46,-52,33],[-16,2,0],1320,741,185),B=BR(),yo={x:-30.800,y:6.900,po:'lleva',k:B,num:5,atras:1,pel:1,...PC.p3},bo={x:-8.300,y:7.200,po:'corre',k:B,...PC.p2},w={x:-18.200,y:18.200,po:'corre',k:B,...PC.p1};
  return escena({P,yo,bal:[-29.700,6.800],desc:'Tenés la pelota en tres cuartos de cancha, con Bonfiglio picando entre los centrales',nu:'1 de 4',res:'0 - 0',min:"34'",
    J:[yo,bo,w,{x:-14.900,y:11.800,po:'parado',k:NA,izq:1,...PC.p4},{x:-18.600,y:0,po:'marca',k:NA,izq:1,...PC.p5},{x:-5.200,y:2.200,po:'trota',k:NA,izq:1,...PC.p1},{x:-1.200,y:.4,po:'ataja',k:AR,izq:1}],
    tr:trazo(P,[[-29,7.300],[-18.700,7.500],[-9.300,6.700]],C3.pase,'pase')+trazo(P,bez([-29.300,5.700],[-19.500,-9],[-.2,-2.600]),C3.tiro,'tiro')+trazo(P,[[-31.200,10.400],[-29.400,14.700],[-25.300,17.900],[-19.900,17.200]],C3.encara,'aire'),
    let:abajo(P,yo,'Pereyra')+arriba(P,bo,'Bonfiglio',3),
    bot:boton('filtrar','Filtrarla para Bonfiglio','Difícil','tu pase es 70',C3.pase)+boton('banda','Abrirla a la banda','Fácil','tu pase es 70',C3.encara)+boton('afuera','Pegarle de afuera','Muy difícil','tu remate es 58',C3.tiro)});
};
__mj.jugadagol=()=>{
  const P=CAMG(),B=BR(),[a,b]=colores(S.teams[M.bos]);
  const J=[{x:-10.7,y:2,po:'festeja',k:B,al:.35,...YO},{x:-14.2,y:4.6,po:'llega',k:B,piel:'#8A5A3C',som:'#6F452C',pelo:'#17120F'},
    {x:-4.6,y:4.6,po:'lamenta',k:NA,izq:1,piel:'#C48A62',som:'#A87049',pelo:'#120E0C'},{x:-3.6,y:-1.2,po:'estira',k:AR,izq:1,gi:-78}];
  return`<div class="ptd jg"><svg class="jg-c" viewBox="0 0 844 390" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Gol: la pelota en la red y tu jugador festejando">${cancha(P)}${red(P)}${pelota(P,1.3,-1.3,.1)}${palos(P)}${orden(J).map(j=>pone(P,j)).join('')}</svg>
<header class="pt-cab"><span class="pz"><b>Tu jugada</b><i class="num">2 de 4</i></span></header>${mjMarca(M.bos,M.nac,'1 - 1',"63'")}
<div class="jg-fr" style="--c1:${a};--c2:${b}" role="status"><div class="jg-fo"><i class="jg-f1"></i><i class="jg-f2"></i></div><div class="jg-ca">${mjFig(M.cara,M.bos,0,{vb:'20 34 230 220',fondo:false})}</div><div class="jg-tx"><strong>¡Gol de Silvera!</strong><p><span class="num">Minuto 63</span>, encaraste y definiste</p></div></div>
<div class="jg-ga"><span>La hinchada <b>+6</b></span><span>El técnico <b>+4</b></span></div></div>`;
};
})()
