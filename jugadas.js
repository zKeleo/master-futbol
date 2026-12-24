/* Mi jugador: las jugadas (se baja solo al usar este modo). Lo arma herramientas/planteles/arma_jugadas.py; no editar a mano.
   Movimientos: "The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217."
   Jugadas basadas en SkillCorner Open Data (github.com/SkillCorner/opendata). Licencia:
The MIT License

Copyright (c) 2020 SkillCorner. https://skillcorner.com

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.
*/
/* la cancha, el arco y los trazos */
(()=>{
const R=n=>Math.round(n*10)/10;
const cam=(C,T,F,cx,cy)=>{
  const res=(a,b)=>a.map((v,i)=>v-b[i]),pun=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],uni=a=>{const l=Math.hypot(...a);return a.map(v=>v/l);};
  const f=uni(res(T,C)),r=uni([f[1],-f[0],0]),u=[r[1]*f[2]-r[2]*f[1],r[2]*f[0]-r[0]*f[2],r[0]*f[1]-r[1]*f[0]];
  return(x,y,z=0)=>{const p=res([x,y,z],C),d=pun(p,f);return[cx+F*pun(p,r)/d,cy-F*pun(p,u)/d,F/d];};
};
// la cámara se corre para que el medio del arco caiga en el punto (ax,ay) de la pantalla
const mira=(C,T,F,ax,ay)=>{const q=cam(C,T,F,0,0)(0,0);return cam(C,T,F,ax-q[0],ay-q[1]);};
const pol=(P,l)=>'M'+l.map(q=>{const[a,b]=P(...q);return R(a)+' '+R(b);}).join('L')+'Z';
const arco=(cx,cy,r,a,b,n=40)=>Array.from({length:n+1},(_,i)=>{const t=(a+(b-a)*i/n)*Math.PI/180;return[cx+r*Math.cos(t),cy+r*Math.sin(t)];});
// una cinta de w metros pintada en el piso, siguiendo los puntos l
const cinta=(P,l,w)=>{const A=[],B=[];l.forEach((p,i)=>{const a=l[Math.max(0,i-1)],b=l[Math.min(l.length-1,i+1)],h=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/h*w/2,ny=(b[0]-a[0])/h*w/2;A.push([p[0]+nx,p[1]+ny]);B.unshift([p[0]-nx,p[1]-ny]);});return pol(P,A.concat(B));};
/* --- la cancha y el borde --- */
function cancha(P,HM=390){
  let h='';const LN=.13,L=(...l)=>cinta(P,l,LN);
  h+=`<rect x="-60" y="-60" width="980" height="${HM+130}" fill="#101D3D"/>`;
  // tribunas: la del fondo (lejos) y la de atrás del arco, cada una sube hacia afuera
  const Z=i=>1.6+i*.62,D=i=>i*.95,fil=21;
  const lado=(q,a,b)=>{let s='';
    for(let i=0;i<fil;i++){const z=Z(i),o=D(i);s+=`<path d="${pol(P,[q(a,o,z),q(b,o,z),q(b,o+.95,z),q(a,o+.95,z)])}" fill="#1B2C58"/><path d="${pol(P,[q(a,o+.95,z),q(b,o+.95,z),q(b,o+.95,z+.62),q(a,o+.95,z+.62)])}" fill="#14234A"/>`;}
    // la hinchada: cabeza y hombros, apagada para que no compita con la cancha
    const col=['#34498A','#2B3E74','#40558F','#2B3E74','#34498A','#5A3352','#2C5560'],g={};let ca='';
    for(let i=0;i<fil;i++)for(let k=a+.6,n=0;k<b;k+=.8,n++){const v=(n*7+i*13+n*n*3)%17;if(v<3||n%18===17)continue;const[x,y,e]=P(...q(k+(v%3)*.1,D(i)+.5,Z(i)+.25));if(x<-10||x>855||y<-10||y>300)continue;const w=R(e*.29),t=R(e*.42),c=col[(n*5+i*3+v)%7];(g[c]??=[]).push(`M${R(x-w)} ${R(y+2)}v${R(-t)}q0 ${-w} ${w} ${-w}t${w} ${w}v${t}z`);const r=R(e*.17);ca+=`M${R(x-r)} ${R(y-t-w-r*.4)}a${r} ${r} 0 1 0 ${2*r} 0a${r} ${r} 0 1 0 ${-2*r} 0`;}
    for(const c in g)s+=`<path d="${g[c].join('')}" fill="${c}"/>`;s+=`<path d="${ca}" fill="#6B7BA8"/>`;
    // el murito de adelante, en dos tonos
    s+=`<path d="${pol(P,[q(a,-.1,0),q(b,-.1,0),q(b,-.1,.85),q(a,-.1,.85)])}" fill="#1C2F60"/><path d="${pol(P,[q(a,-.1,.85),q(b,-.1,.85),q(b,-.1,1.7),q(a,-.1,1.7)])}" fill="#294078"/><path d="${pol(P,[q(a,-.1,1.6),q(b,-.1,1.6),q(b,-.1,1.75),q(a,-.1,1.75)])}" fill="#4C7FC4"/>`;
    return s;};
  const FX=7,FY=38.5; // dónde empiezan los muros
  h+=lado((k,o,z)=>[k,FY+o,z],-82,FX+16)+lado((k,o,z)=>[FX+o,k,z],-48,FY);
  // pasto: afuera de las líneas más oscuro, adentro a franjas
  h+=`<path d="${pol(P,[[-82,-48],[FX,-48],[FX,FY],[-82,FY]])}" fill="#164F38"/>`;
  for(let i=0;i<15;i++)h+=`<path d="${pol(P,[[-5.5*i,-34],[-5.5*i,34],[-5.5*(i+1),34],[-5.5*(i+1),-34]])}" fill="${i%2?'#1F6B45':'#1B5F40'}"/>`;
  h+=`<path d="${L([-82,34],[0,34])}${L([0,34],[0,-34])}${L([-82,-34],[0,-34])}${L([-52.5,-34],[-52.5,34])}${cinta(P,arco(-52.5,0,9.15,0,360),LN)}${L([0,20.16],[-16.5,20.16],[-16.5,20.1])}${L([-16.5,20.16],[-16.5,-20.16])}${L([-16.5,-20.16],[0,-20.16])}${L([0,9.16],[-5.5,9.16])}${L([-5.5,9.16],[-5.5,-9.16])}${L([-5.5,-9.16],[0,-9.16])}${cinta(P,arco(-11,0,9.15,127,233),LN)}${pol(P,arco(-11,0,.22,0,360,14))}" fill="#E4F1E8" opacity=".62"/>`;
  return h;
}
/* --- el arco: postes con volumen y la red cuadriculada --- */
const G={a:3.66,h:2.44,s:.9,f:2.1};
function red(P,hu){ // lo de atrás: piso, red del fondo y de los costados
  const{a,h,s,f}=G,in3=([x,y,z])=>{const k=hu?hu.a*Math.exp(-((y-hu.y)**2+(z-hu.z)**2)/.9)*Math.min(1,x/.9):0;return P(x+k,y,z+k*.15);},l=(p,q)=>{const n=hu?8:1;let d='';for(let i=0;i<=n;i++){const[A,B]=in3(p.map((v,k)=>v+(q[k]-v)*i/n));d+=(i?'L':'M')+R(A)+' '+R(B);}return d;};let d='';
  const nv=18,nh=7,at=t=>s+(f-s)*(1-t); // t: 0 piso, 1 arriba
  for(let i=0;i<=nv;i++){const y=-a+2*a*i/nv;d+=l([at(0),y,0],[at(1),y,h])+l([0,y,h],[s,y,h]);}
  for(let i=0;i<=nh;i++){const t=i/nh;d+=l([at(t),-a,h*t],[at(t),a,h*t]);for(const y of[-a,a])d+=l([0,y,h*t],[at(t),y,h*t]);}
  for(const y of[-a,a])for(let i=1;i<5;i++){const x=f*i/5,T=x<=s?1:1-(x-s)/(f-s);d+=l([x,y,0],[x,y,h*T]);}
  d+=l([s/2,-a,h],[s/2,a,h]);
  return`<path d="${pol(P,[[0,-a],[0,a],[f,a],[f,-a]])}" fill="#0C2E22" opacity=".45"/><path d="${pol(P,[[f,-a],[f,a],[s,a,h],[s,-a,h]])}${pol(P,[[0,a],[f,a],[s,a,h],[0,a,h]])}" fill="#0E1A36" opacity=".28"/><path d="${d}" stroke="#DCE5F2" stroke-opacity=".5" stroke-width=".8" fill="none"/><path d="${l([f,-a,0],[f,a,0])}${l([f,-a,0],[s,-a,h])}${l([f,a,0],[s,a,h])}${l([s,-a,h],[s,a,h])}${l([0,-a,h],[s,-a,h])}${l([0,a,h],[s,a,h])}${l([0,-a,0],[f,-a,0])}${l([0,a,0],[f,a,0])}" stroke="#A9B6CF" stroke-width="1.3" fill="none"/>`;
}
function palos(P){const{a,h}=G,[x1,y1,e]=P(0,a,0),[x2,y2]=P(0,a,h),[x3,y3]=P(0,-a,h),[x4,y4]=P(0,-a,0),w=e*.17;return`<path d="M${R(x1)} ${R(y1)}L${R(x2)} ${R(y2)}L${R(x3)} ${R(y3)}L${R(x4)} ${R(y4)}" stroke="#fff" stroke-width="${R(w)}" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M${R(x3+w*.28)} ${R(y3+2)}L${R(x4+w*.28)} ${R(y4)}" stroke="#B9C5DA" stroke-width="${R(w*.36)}" fill="none"/>`;}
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
Object.assign(IC,{picar:'<path d="M4 29C10 6 26 2 41 17" stroke-width="3.800" stroke-dasharray="6 6.500"/><path d="M31 26V6H49V26" stroke="#F2F4F8" stroke-width="2.600"/><path d="M37 6V24M43 6V24M31 12H49M31 18H49" stroke="#F2F4F8" stroke-opacity=".35" stroke-width="1.200"/>',
  trabar:`<path d="M4 27L30 15" stroke-width="4.200"/><path d="M24 9.500L33 13.500L29.500 22.500" stroke-width="3.600"/>${bocha(44,10)}`,
  tapar:'<path d="M20 4L50 30" stroke="#F2F4F8" stroke-width="2.200" stroke-dasharray="1 5"/><path d="M5 28L31 18" stroke-width="4.200"/><path d="M27 7.500L36 28" stroke-width="4.600"/>',
  barrida:'<path d="M3 18.500H27M3 27.500H27" stroke-width="3.200"/><rect x="36" y="7" width="13" height="19" rx="2" fill="#F7D259" stroke="none" transform="rotate(10 42 16)"/>',
  achicar:`<path d="M5 10L12 18L5 26M17 10L24 18L17 26M29 10L36 18L29 26" stroke-width="3.800"/>${bocha(46,18)}`,
  linea:`<g transform="translate(-12.500 -3)">${palitos}</g><path d="M11 30H41M11 26V33M41 26V33" stroke-width="3.400"/>`,
  palo:`${palitos}<path d="M4 29C9 15 16 11 24 12" stroke-width="3.800" stroke-dasharray="6 6.500"/>`,
  filtrar:`${mono(25,10.500,'',.72)}${mono(25,32,'',.72)}<path d="M3 17H49" stroke-width="3.800" stroke-dasharray="6 6.500"/>`,
  banda:`<path d="M47 3V31" stroke="#F2F4F8" stroke-width="2.600"/><path d="M4 28C10 14 18 8 26 7" stroke-width="4.600" stroke-dasharray=".1 7.200"/>${mono(37,25)}`,
  afuera:'<path d="M3 30C16 29 25 25 33 16" stroke-width="4"/><path d="M33 22V4H50V22" stroke="#F2F4F8" stroke-width="2.600"/><path d="M39 5V21M44.500 5V21M33 10H50M33 16H50" stroke="#F2F4F8" stroke-opacity=".3" stroke-width="1.200"/>'});

window.mjCampo={mira,cancha,red,palos,trazo,marca,amenaza,bez,IC,C3};
})();
/* Mi jugador: los futbolistas en 3D. Cada uno es un esqueleto parado en la cancha, mirando hacia un punto, y lo dibuja la misma cámara que las líneas (P).
   Así la perspectiva decide qué brazo queda adelante, si se ve la cara o la espalda y cuánto se acorta cada cosa.
   Medidas en el cuerpo: [adelante, izquierda, arriba], con 100 de alto. Las poses salen de medir fotos reales; codos y rodillas los calcula 'dobla'. */
(()=>{
const R=n=>Math.round(n*10)/10,ALTO=2.5,S=ALTO/100,rad=Math.PI/180;
const mas=(a,b,t=1)=>[a[0]+b[0]*t,a[1]+b[1]*t,a[2]+b[2]*t],men=(a,b)=>mas(a,b,-1),pun=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],lar=a=>Math.hypot(...a)||1e-6,uni=a=>{const l=lar(a);return a.map(v=>v/l);},me=(a,b,t)=>mas(a,men(b,a),t);
/* c: alto de la cadera, a: inclinación del tronco, g: giro de los hombros (+ hacia la izquierda), pd/pi: tobillo derecho e izquierdo, xd/xi: cuánto apunta el pie hacia abajo,
   md/mi: manos, ro: cuánto se abren las rodillas, ar: codos hacia afuera y arriba (brazos en alto), cu: alto de la cadera si está acostado, cab: cuánto baja la mirada */
const PO={
  corre:{c:49,a:17,g:-20,pd:[11,-3.500,9],xd:28,pi:[-36,3.500,21],xi:70,mi:[27,6,67],md:[-19,-17,60]},
  lleva:{c:46.500,a:20,g:-18,pd:[13,-4,8],xd:18,pi:[-31,4,12],xi:62,mi:[25,12,60],md:[-17,-21,60],cab:16},
  trota:{c:49.500,a:8,g:-12,pd:[7,-3.500,5],xd:6,pi:[-21,3.500,20],xi:58,mi:[17,8,65],md:[-13,-15,57]},
  marca:{c:44.500,a:24,g:14,pd:[13,-10,4],xd:0,pi:[-6,11,4.500],xi:8,mi:[2,31,52],md:[24,-28,52],ro:.5,cab:6},
  parado:{c:48.500,a:3,g:0,pd:[1,-7,4],xd:0,pi:[-1,7,4],xi:0,mi:[5,15,48],md:[5,-15,48],ro:.2},
  ataja:{c:39,a:25,g:0,pd:[3,-18,4],xd:0,pi:[3,18,4],xi:0,mi:[20,29,42],md:[20,-29,42],ro:.8,cab:0},
  festeja:{c:49,a:-4,g:0,pd:[1,-6,4],xd:0,pi:[-13,5,18],xi:50,mi:[4,23,105],md:[4,-23,105],ar:1,son:1},
  lamenta:{c:48.500,a:-3,g:0,pd:[1,-7,4],xd:0,pi:[-1,7,4],xi:0,mi:[2,6,96],md:[2,-6,96],ar:1,cab:-10,mal:1},
  llega:{c:49,a:12,g:0,pd:[11,-3.500,8],xd:24,pi:[-33,3.500,20],xi:68,mi:[25,15,75],md:[25,-15,75],son:1},
  agarra:{c:48,a:10,g:0,pd:[1,-7,4],xd:0,pi:[-1,7,4],xi:0,mi:[17,4,63],md:[17,-4,63],cab:12},
  estira:{c:48,a:3,g:0,pi:[-3,4,4],xi:55,pd:[-9,-5,17],xd:45,mi:[9,3,106],md:[8,-5,104],ar:.4,cu:9,ro:.1}};
for(const[n,o]of[['corre2','corre'],['trota2','trota'],['marca2','marca']]){const p=PO[o],q=([a,b,c])=>[a,-b,c];PO[n]={...p,g:-p.g,pd:q(p.pi),pi:q(p.pd),xd:p.xi,xi:p.xd,md:q(p.mi),mi:q(p.md)};}
const dobla=(a,b,l1,l2,polo)=>{let v=men(b,a),d=lar(v);const mx=(l1+l2)*.99;if(d>mx){v=v.map(x=>x*mx/d);d=mx;}const u=uni(v),t=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-t*t)),w=uni(mas(polo,u,-pun(polo,u)));return[mas(mas(a,u,t),w,h),mas(a,v)];};
const cas=l=>{const p=l.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]),x=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]),m=q=>{const h=[];for(const c of q){while(h.length>1&&x(h[h.length-2],h[h.length-1],c)<=0)h.pop();h.push(c);}h.pop();return h;};return m(p).concat(m(p.reverse()));};
const pol=l=>l.length<3?'':'M'+l.map(q=>R(q[0])+' '+R(q[1])).join('L')+'Z';
// el contorno pasa suave por los puntos
const sua=l=>{if(l.length<4)return pol(l);const m=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2],f=q=>R(q[0])+' '+R(q[1]);let d='M'+f(m(l[l.length-1],l[0]));l.forEach((q,i)=>{d+='Q'+f(q)+' '+f(m(q,l[(i+1)%l.length]));});return d+'Z';};
// la cabeza: con más puntos de cerca que de lejos
const esf=(a,b)=>{const l=[];for(let i=0;i<=a;i++)for(let k=0;k<(i%a?b:1);k++){const t=i/a*Math.PI,f=k/b*2*Math.PI;l.push([Math.sin(t)*Math.cos(f),Math.sin(t)*Math.sin(f),Math.cos(t)]);}return l;},ESG=esf(12,20),ESC=esf(8,13);let ES=ESG;
const BT=[[-1.500,8.600,6],[8,7.900,5.500],[18,9.700,6.200],[25.500,10.800,5.300],[29.500,7,4.300],[31.500,3.900,3.600]]; // el tronco: [alto, medio ancho, medio fondo]
let id=0;
/* La pose que se dibuja es una lista de direcciones, una por hueso (así se mezclan bien y se pueden usar movimientos grabados de personas):
   v: [cadera der→izq, hombros der→izq, espalda, muslo, pierna y pie derechos, los tres izquierdos, brazo y antebrazo derechos, los dos izquierdos], r: dónde está la cadera.
   aV pasa una pose de PO (escrita a mano) a esa lista. */
const cru=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],memo=new Map();
function aV(p){
  if(typeof p==='string'){if(!memo.has(p))memo.set(p,aV(PO[p]));return memo.get(p);}if(p.v)return p;
  const c0=[0,0,p.c],T=(f,l,u)=>{const t=p.g*rad*Math.max(0,Math.min(1,u/25)),a=p.a*rad,f1=f*Math.cos(t)-l*Math.sin(t),l1=f*Math.sin(t)+l*Math.cos(t);return[f1*Math.cos(a)+u*Math.sin(a),l1,p.c+u*Math.cos(a)-f1*Math.sin(a)];};
  const di=(a,b)=>uni(men(b,a)),v=[[0,1,0],di(T(0,-1,26),T(0,1,26)),di(T(0,0,0),T(0,0,26))];
  for(const[t,l,x]of[[p.pd,-1,p.xd],[p.pi,1,p.xi]]){const c=mas(c0,[0,l*4.700,-1.500]),[r,q]=dobla(c,t,23,22,[1,l*(p.ro||.06),0]),g=x*rad,yo=l*(.08+.27*Math.min(1,(p.ro||0)/.1));v.push(di(c,r),di(r,q),[Math.cos(g)*Math.cos(yo),Math.cos(g)*Math.sin(yo),-Math.sin(g)]);}
  for(const[t,l]of[[p.md,-1],[p.mi,1]]){const h=T(0,l*10.300,26),ar=Math.min(1,p.ar||0),[c,m]=dobla(h,t,15.500,14.500,[-.75+.6*ar,l*(.75+.25*ar),-.35+.45*(p.ar||0)]);v.push(di(h,c),di(c,m));}
  let z=p.c;if(p.cu!=null){const a=(p.rl??80)*rad;z=p.cu;v.forEach((d,i)=>{v[i]=[d[0],d[1]*Math.cos(a)+d[2]*Math.sin(a),d[2]*Math.cos(a)-d[1]*Math.sin(a)];});}
  return{v,r:[0,0,z],cab:p.cab,son:p.son,mal:p.mal,ro:p.ro};
}
function fig(P,j){
  const k=j.k,p=aV(j.po),V=p.v,aco=Math.max(0,Math.min(1,(.75-V[2][2])/.6)),{piel='#D9A27C',som='#B98160',pelo='#2A1C16',cor=0,num=''}=j,al=j.al||0;
  const ya=j.m?Math.atan2(j.m[1]-j.y,j.m[0]-j.x):(j.ya||0)*rad,cy=Math.cos(ya),sy=Math.sin(ya);
  const W=([f,l,u])=>[j.x+S*(f*cy-l*sy),j.y+S*(f*sy+l*cy),S*u+al];
  const Q=a=>P(...W(a)); // del cuerpo a la pantalla: x, y, y cuántos píxeles mide un metro ahí (más grande, más cerca)
  const c0=p.r,e0=Q(mas(c0,[0,0,15])),gr=uni([[8,0,0],[0,8,0],[0,0,8]].map(v=>Q(mas(mas(c0,[0,0,15]),v))[2]-e0[2])),ve=n=>pun(n,gr); // ve>0: esa cara mira a la cámara
  const es=q=>q[2]*S;ES=e0[2]<30?ESC:ESG;const cu=e0[2]<30?10:18;
  const ej=u=>{const t=Math.max(0,Math.min(1,u/25));let L=me(V[0],V[1],t);L=uni(mas(L,V[2],-pun(L,V[2])));return[cru(L,V[2]),L];},T=(f,l,u)=>{const[F,L]=ej(u);return mas(mas(mas(c0,F,f),L,l),V[2],u);};
  const dT=(f,l,u)=>men(T(f*10,l*10,20+u*10),T(0,0,20)).map(v=>v/10);
  const pieza=(d,c,e,o)=>({e,h:`<path d="${d}" fill="${c}"/>${o?`<path d="${d}" fill="#071022" opacity="${o}"/>`:''}`});
  // músculo entre dos puntos, y tubo de tela con las bocas redondas según se miren
  const mus=(a,b,r,s)=>{const A=Q(a),B=Q(b);r*=es(A);s*=es(B);const d=Math.hypot(B[0]-A[0],B[1]-A[1]);if(d<=Math.abs(r-s)+.05){const[C,q]=r>s?[A,r]:[B,s];return`M${R(C[0]-q)} ${R(C[1])}a${R(q)} ${R(q)} 0 1 0 ${R(2*q)} 0a${R(q)} ${R(q)} 0 1 0 ${R(-2*q)} 0Z`;}
    const t=Math.atan2(B[1]-A[1],B[0]-A[0]),f=Math.acos((r-s)/d),z=(C,q,o)=>`${R(C[0]+q*Math.cos(o))} ${R(C[1]+q*Math.sin(o))}`,rr=R(r),ss=R(s);return`M${z(A,r,t+f)}L${z(B,s,t+f)}A${ss} ${ss} 0 ${s>r?1:0} 0 ${z(B,s,t-f)}L${z(A,r,t-f)}A${rr} ${rr} 0 ${r>=s?1:0} 0 ${z(A,r,t+f)}Z`;};
  const tubo=(a,b,r,s)=>{const A=Q(a),B=Q(b),l3=lar(men(b,a))*es(A),dx=B[0]-A[0],dy=B[1]-A[1],d=Math.hypot(dx,dy)||.01,m=Math.sqrt(Math.max(0,1-Math.min(1,d/l3)**2)),an=R(Math.atan2(dy,dx)/rad),n=[-dy/d,dx/d];r*=es(A);s*=es(B);const z=(C,q)=>`${R(C[0]+n[0]*q)} ${R(C[1]+n[1]*q)}`;
    return`M${z(A,r)}L${z(B,s)}A${R(Math.max(.1,s*m))} ${R(s)} ${an} 0 0 ${z(B,-s)}L${z(A,-r)}A${R(Math.max(.1,r*m))} ${R(r)} ${an} 0 0 ${z(A,r)}Z`;};
  const bola=(a,r)=>{const A=Q(a);r*=es(A);return Array.from({length:12},(_,i)=>[A[0]+r*Math.cos(i*Math.PI/6),A[1]+r*Math.sin(i*Math.PI/6)]);};
  const junta=(...l)=>sua(cas([].concat(...l.map(([a,r])=>bola(a,r))))),E=(...l)=>l.reduce((s,a)=>s+Q(a)[2],0)/l.length;
  const po=l=>l.sort((a,b)=>a.e-b.e).map(q=>q.h).join('');
  /* piernas */
  const pierna=(l,i)=>{const c=mas(mas(c0,V[0],l*4.700),[0,0,-1.500]),r=mas(c,V[i],23),q=mas(r,V[i+1],22),fd=V[i+2],b=Math.abs(fd[2])>.85?mas([0,0,-1],V[i+1],2):[0,0,-1],dn=uni(mas(b,fd,-pun(b,fd))),pt=(a,b)=>mas(mas(q,fd,a),dn,b);return{c,r,q,pt,e:E(c,r,q)};};
  const dib=(L,o)=>{const{c,r,q,pt}=L,pl=o?som:piel,k2=me(r,q,.21);return po([
    pieza(tubo(c,me(c,r,.66),7,6.700),k.sh,E(c,me(c,r,.66)),o?.24:0),pieza(mus(me(c,r,.45),r,5.300,4),pl,E(me(c,r,.6),r)),
    {e:E(r,q),h:pieza(mus(r,me(r,q,.34),3.950,4.100),pl,0).h+pieza(tubo(k2,me(r,q,.4),4.250,4.450),k.mv,0,o?.2:0).h+pieza(tubo(me(r,q,.31),me(r,q,.42),4.350,4.500)+mus(me(r,q,.42),q,4.450,2.600),k.me,0,o?.2:0).h},
    pieza(junta([pt(-2.400,1.700),2.300],[pt(.4,-.8),2.700],[pt(4.800,2.200),2.150],[pt(8.600,2.500),1.700]),k.bo,E(q,pt(8,2))+(ve([1,0,0])>0?.01:-.01),o?.16:0)]);};
  const pd=pierna(-1,3),pi=pierna(1,6),cos=ve(V[0]),deC=Math.abs(cos)>.2&&aco<.3,[l1,l2]=(deC?cos>0:pd.e<pi.e)?[pd,pi]:[pi,pd];
  /* tronco */
  const an=(u,a)=>{let i=0;while(i<BT.length-2&&u>BT[i+1][0])i++;const[A,B]=[BT[i],BT[i+1]],t=(u-A[0])/(B[0]-A[0]),w=A[1]+(B[1]-A[1])*t,f=A[2]+(B[2]-A[2])*t;return T(f*Math.cos(a),w*Math.sin(a),u);};
  const con=(us,c=1)=>cas([].concat(...us.map(u=>Array.from({length:cu},(_,i)=>Q(an(u,i*2*Math.PI/cu)))))),CO=sua(con([-1.500,8,18,25.500,29.500,31.500])),ci='jg3'+(++id);
  let tr=`<path d="${sua(con([-1.500]).concat([]).length?cas([].concat(...[-6,2].map(u=>Array.from({length:16},(_,i)=>{const a=i*Math.PI/8;return Q(mas(c0,[6*Math.cos(a),8.500*Math.sin(a),u]));})))):[])}" fill="${k.sh}"/><path d="${CO}" fill="${k.a}"/><clipPath id="${ci}"><path d="${CO}"/></clipPath><g clip-path="url(#${ci})">`;
  if(k.fr)for(let i=0;i<10;i++){const a=(i+.5)*Math.PI/5,no=dT(Math.cos(a),Math.sin(a)*.7,0);if(ve(uni(no))<-.12)continue;const us=[-3,8,18,25.500,30],d=.17;tr+=`<path d="${pol(us.map(u=>Q(an(u,a-d))).concat(us.slice().reverse().map(u=>Q(an(u,a+d)))))}" fill="${k.b}"/>`;}
  // la sombra del costado que queda más lejos de la luz (la luz viene de la izquierda de la pantalla)
  {const v=con([-1.500,18,25.500]),x0=Math.min(...v.map(q=>q[0])),x1=Math.max(...v.map(q=>q[0])),A=Q(T(0,0,31)),B=Q(T(0,0,0)),w=(x1-x0);tr+=`<path d="M${R(A[0]+w*.2)} ${R(A[1]-9)}L${R(B[0]+w*.16)} ${R(B[1]+9)}H${R(x1+20)}V${R(A[1]-9)}Z" fill="#071022" opacity=".13"/>`;}
  // el número, pintado sobre la espalda o el pecho: se deforma con ellos
  if(num){for(const s of[-1,1]){const no=uni(dT(s,0,0));if(ve(no)<.42)continue;const u=s<0?16:18,O=Q(T(s*6,0,u)),X=Q(T(s*6,1,u)),Y=Q(T(s*6,0,u-1));let x=[X[0]-O[0],X[1]-O[1]];const y=[Y[0]-O[0],Y[1]-O[1]];if(x[0]*y[1]-x[1]*y[0]<0)x=[-x[0],-x[1]];tr+=`<g transform="matrix(${[...x,...y].map(v=>Math.round(v*1000)/1000).join(' ')} ${R(O[0])} ${R(O[1])})"><text class="jg-nu" y="6" text-anchor="middle" font-size="${s<0?17:13}" font-weight="800" fill="#fff" stroke="#0B1530" stroke-width="2.800" stroke-linejoin="round" paint-order="stroke">${num}</text></g>`;}}
  tr+='</g>';
  const ne=T(0,0,30.500),eT=E(T(0,0,16));
  tr+=`<path d="${sua(cas(Array.from({length:14},(_,i)=>Q(T(4*Math.cos(i*Math.PI/7)+.3,4.200*Math.sin(i*Math.PI/7),31)))))}" fill="${k.fr?k.a:k.b}"/>`;
  /* brazos */
  const brazo=(l,i)=>{const h=T(0,l*10.300,26),c=mas(h,V[i],15.500),m=mas(c,V[i+1],14.500);return{l,h,c,m,al:m[2]>h[2]+6&&aco<.3,e:E(h,c,m)};};
  const A=[brazo(-1,9),brazo(1,11)],osc=(deC?cos>0:A[0].e<A[1].e)?-1:1;
  const dibB=({l,h,c,m})=>{const o=l===osc&&(deC||Math.abs(A[0].e-A[1].e)>.12),pl=o?som:piel,u=uni(men(m,c)),z=o?.2:0;
    if(k.gu){const g=mas(m,u,3.500);return po([pieza(mus(h,c,5,3.900),k.a,E(h,c),z),{e:E(c,m,g),h:pieza(mus(c,m,3.900,3),k.a,0,z).h+pieza(tubo(me(c,m,.84),m,3.350,3.300),k.b,0,z).h+pieza(junta([m,2.900],[g,4],[mas(g,u,3.400),3.300],[mas(g,[.6,-l*1,.5],3.300),1.700]),k.gu,0,o?.14:0).h}]);}
    return po([{e:E(h,c),h:pieza(mus(me(h,c,.5),c,3.500,3),pl,0).h+pieza(tubo(me(h,c,.55),me(h,c,.8),4.950,5.050),k.b,0,z).h+pieza(mus(h,me(h,c,.25),4.900,4.900)+tubo(h,me(h,c,.69),4.900,5.050),k.a,0,z).h},pieza(mus(c,m,3,2.100)+mus(m,mas(m,u,2.200),2.300,2.600),pl,E(c,m))]);};
  /* cabeza: el pelo es toda la bola y la cara es la parte de adelante; se ve lo que mira a la cámara */
  const hy=j.mi?Math.max(-1.200,Math.min(1.200,((Math.atan2(j.mi[1]-j.y,j.mi[0]-j.x)-ya+3*Math.PI)%(2*Math.PI))-Math.PI)):0,hp=(p.cab||0)*rad+(-.2*aco);
  const Hf=[Math.cos(hy)*Math.cos(hp),Math.sin(hy)*Math.cos(hp),-Math.sin(hp)],Hl=[-Math.sin(hy),Math.cos(hy),0],Hu=[Math.cos(hy)*Math.sin(hp),Math.sin(hy)*Math.sin(hp),Math.cos(hp)];
  const hc=mas(mas(T(0,0,31.500),dT(0,0,1),3.800),mas([0,0,3.600],Hf,1.600/1)),D=([a,b,c])=>mas(mas(mas([0,0,0],Hf,a),Hl,b),Hu,c),H=(n,s=1)=>mas(hc,D([n[0]*7.400*s,n[1]*6.700*s,n[2]*8.800*s]));
  const zona=(eje,g,s)=>{const x=uni(eje),c=Math.cos(g*rad),l=[];for(const n of ES)if(pun(n,x)>=c-.02&&ve(uni(D(n)))>-.06)l.push(Q(H(n,s)));return l.length>2?sua(cas(l)):'';};
  const piel2=(f,s=1)=>{const l=[];for(const n of ES)if(f(n)&&ve(uni(D(n)))>-.08)l.push(Q(H(n,s)));return l.length>2?sua(cas(l)):'';};
  const mira=n=>ve(uni(D(n))),disco=(n,r,c,q=1)=>{const v=mira(n);if(v<.12)return'';const C=Q(H(n)),r2=r*es(C),h=Q(H([n[0],n[1]+.08*Math.sign(n[1]||1),n[2]])),a=Math.atan2(h[1]-C[1],h[0]-C[0])/rad;return`<ellipse cx="${R(C[0])}" cy="${R(C[1])}" rx="${R(Math.max(.3,r2*Math.max(.4,q<1?mira([1,0,0]):v)))}" ry="${R(r2*q)}" fill="${c}"/>`;};
  const oreja=l=>{if(mira([0,l,0])<-.1)return'';const C=Q(H([-.05,l*.98,-.08]));return`<ellipse cx="${R(C[0])}" cy="${R(C[1])}" rx="${R(1.500*es(C))}" ry="${R(2.200*es(C))}" fill="${som}"/>`;};
  const pelos=sua(cas(ES.filter(n=>n[2]>-.55).map(n=>Q(H([n[0],n[1],n[2]],1.090))))),nuca=sua(cas(ES.filter(n=>n[2]<.1).map(n=>Q(H(n,.96)))));
  const nariz=mira([1,0,-.1])>-.35?`<path d="${mus(H([.88,0,.02]),H([1.030,0,-.16]),1.100,1.250)}" fill="${piel}"/>`:'';
  const cabeza=`<path d="${mus(T(0,0,29),mas(hc,[0,0,-4]),3.700,3.500)}" fill="${som}"/><path d="${nuca}" fill="${som}"/><path d="${pelos}" fill="${pelo}"/><path d="${piel2(n=>n[2]<.02&&n[0]>-.5)}" fill="${piel}"/><path d="${piel2(n=>n[0]>.12&&n[2]<.56)}" fill="${piel}"/>${nariz}${cor===1?`<path d="${zona([.8,0,-.62],46,1.020)}" fill="${pelo}" opacity=".85"/>`:''}${oreja(1)}${oreja(-1)}${disco([.93,.36,.03],1.050,'#1B1512',1.150)}${disco([.93,-.36,.03],1.050,'#1B1512',1.150)}${p.son?disco([.82,0,-.56],2.100,'#fff',.5):cor===1?'':disco([.82,0,-.56],1.700,som,.28)}`;
  const arr=[{e:eT,h:tr},{e:Math.max(eT+.001,E(hc)),h:cabeza},...A.map(a=>{const d=(ve(uni(men(a.m,T(0,0,24))))+ve(uni(men(a.c,T(0,0,24)))))/2;const eH=E(hc),del=(a.al?E(a.c,a.m):E(a.h,a.c))>eH,ad=a.al?d>0:d>-.08;return{e:!ad?eT-1:del?1e6+d:Math.max(eT+.001,eH)-1e-6,h:dibB(a)};})];
  // con los brazos en alto, la cabeza queda entre los dos
  return`<g>${dib(l1,1)}${dib(l2,0)}${po(arr)}</g>`;
}
// los gajos de la pelota salen de un icosaedro: un pentágono en cada punta y las costuras en el medio de cada arista
const R2=n=>Math.round(n*100)/100,pol2=l=>'M'+l.map(q=>R2(q[0])+' '+R2(q[1])).join('L')+'Z',FI=(1+Math.sqrt(5))/2;
const giro0=([x,y,z])=>{const a=.42,b=.62,c=.2,y1=y*Math.cos(a)-z*Math.sin(a),z1=y*Math.sin(a)+z*Math.cos(a),x2=x*Math.cos(b)+z1*Math.sin(b),z2=-x*Math.sin(b)+z1*Math.cos(b);return[x2*Math.cos(c)-y1*Math.sin(c),x2*Math.sin(c)+y1*Math.cos(c),z2];};
const IC=[];for(const a of[-1,1])for(const b of[-FI,FI])IC.push([0,a,b],[a,b,0],[b,0,a]);const IV=IC.map(v=>uni(giro0(v))),GA=[],CO=[];
IV.forEach((v,i)=>{const ne=IV.filter((w,k)=>k!==i&&pun(v,w)>.4),e1=uni(men(ne[0],mas([0,0,0],v,pun(ne[0],v)))),e2=[v[1]*e1[2]-v[2]*e1[1],v[2]*e1[0]-v[0]*e1[2],v[0]*e1[1]-v[1]*e1[0]],an=w=>Math.atan2(pun(w,e2),pun(w,e1)),pv=ne.sort((a,b)=>an(a)-an(b)).map(w=>uni(me(v,w,.35))),l=[];pv.forEach((q,k)=>{const w=pv[(k+1)%5];for(let t=0;t<4;t++)l.push(uni(me(q,w,t/4)));});GA.push(l);IV.forEach((w,k)=>{if(k>i&&pun(v,w)>.4)CO.push([uni(me(v,w,.35)),uni(me(v,w,.65))]);});});
window.mj3d={GAJ:{GA,CO},fig,PO,ALTO,aV,S,uni,
  /* la pelota: 12 gajos negros y 20 blancos, como una de verdad. g: cuánto rodó (radianes), d: hacia qué lado de la pantalla rueda */
  pelota(P,x,y,z=0,s=1,g=0,d=0,sombra=1){
    const[a,b,e]=P(x,y,z+.17),r=e*.23*s,[c,q]=P(x,y,0),cg=Math.cos(g),sg=Math.sin(g),cd=Math.cos(d),sd=Math.sin(d);
    const pt=v=>[v[0]*r,v[1]*r];let gi;if(Array.isArray(g)){ // g es cómo está girada en la cancha: se pasa a los ejes de la pantalla
      const h=.200,q0=P(x,y,z+.17),dq=[[h,0,0],[0,h,0],[0,0,h]].map(v=>P(x+v[0],y+v[1],z+.17+v[2])),X=uni(dq.map(v=>v[0]-q0[0])),Y0=dq.map(v=>v[1]-q0[1]),Y=uni(mas(Y0,X,-pun(Y0,X))),n0=[X[1]*Y[2]-X[2]*Y[1],X[2]*Y[0]-X[0]*Y[2],X[0]*Y[1]-X[1]*Y[0]],Z=pun(n0,dq.map(v=>v[2]-q0[2]))<0?n0.map(v=>-v):n0;
      gi=v=>{const m=[0,1,2].map(i=>v[0]*g[0][i]+v[1]*g[1][i]+v[2]*g[2][i]);return[pun(m,X),pun(m,Y),pun(m,Z)];};}
    else gi=([X,Y,Z])=>{const u=X*cd+Y*sd,w=-X*sd+Y*cd,u2=u*cg+Z*sg,z2=-u*sg+Z*cg;return[u2*cd-w*sd,u2*sd+w*cd,z2];};
    let gj='',co='';
    for(const G of GA){const l=G.map(gi);if(Math.max(...l.map(v=>v[2]))<.02)continue;const m=l.map(v=>{if(v[2]>=0)return pt(v);const h=Math.hypot(v[0],v[1])||1;return pt([v[0]/h,v[1]/h]);});gj+=pol2(m);}
    for(const[A,B]of CO){const u=gi(A),v=gi(B);if(u[2]<.05||v[2]<.05)continue;const m=gi(uni(me(A,B,.5))),k=pt(m),U=pt(u),V=pt(v);co+=`M${R2(U[0])} ${R2(U[1])}Q${R2(2*k[0]-(U[0]+V[0])/2)} ${R2(2*k[1]-(U[1]+V[1])/2)} ${R2(V[0])} ${R2(V[1])}`;}
    const n=R2(r),w=R2(r*.62);
    return`${sombra?`<ellipse cx="${R(c+r*.2)}" cy="${R(q+r*.1)}" rx="${R(r*1.05)}" ry="${R(r*.42)}" fill="#06140E" opacity="${R2(.42/(1+z*.35))}"/>`:''}<g transform="translate(${R2(a)} ${R2(b)})"><circle r="${n}" fill="#fff"/><path d="${co}" stroke="#8D99AE" stroke-width="${R2(r*.075)}" fill="none" stroke-linecap="round"/><path d="${gj}" fill="#18202F" stroke="#18202F" stroke-width="${R2(r*.05)}" stroke-linejoin="round"/><path d="M${R2(n*.5)} ${R2(-n*.866)}A${n} ${n} 0 1 1 ${R2(-n*.866)} ${R2(n*.5)}A${R2(r*1.25)} ${R2(r*1.25)} 0 0 0 ${R2(n*.5)} ${R2(-n*.866)}Z" fill="#0B1838" opacity=".2"/><circle r="${n}" fill="none" stroke="#0B1530" stroke-opacity=".45" stroke-width="${R2(Math.max(.35,r*.07))}"/></g>`;},
  pone(P,j){const p=aV(j.po),d=p.v[2],aco=Math.max(0,Math.min(1,(.75-d[2])/.6)),ya=j.m?Math.atan2(j.m[1]-j.y,j.m[0]-j.x):(j.ya||0)*rad,f=(p.r[0]+d[0]*12)*S,l=(p.r[1]+d[1]*12)*S,[x,y,e]=P(j.x+f*Math.cos(ya)-l*Math.sin(ya),j.y+f*Math.sin(ya)+l*Math.cos(ya)),u=1-Math.min(.35,(j.al||0)*.3);return`<ellipse cx="${R(x+e*.1)}" cy="${R(y)}" rx="${R(e*u*(.72+.530*aco+(p.ro>.7?.130:0)))}" ry="${R(e*u*(.27+.130*aco))}" fill="#06140E" opacity=".38"/>${fig(P,j)}`;}};
})()
;
/* Movimientos de personas reales, grabados con sensores (base de captura de Carnegie Mellon, mocap.cs.cmu.edu, creada con fondos NSF EIA-0196217; uso libre, también comercial).
   Lo arma herramientas/planteles/mocap/saca.py: 13 direcciones de hueso por cuadro y la posición de la cadera. */
window.mjCap={"pica":{"n":24,"v":"/HwZH3v5Cv1/VgajCAKBdgIvt/mYhvLgyCiWggLwIAaFwhaTa7/o/X0ZH3v+Cvx/TQabDQaCdgIuw/2Rgu3+qR+ohQjjMAeLtRicYsbH/n0XG3wCCvt/RAaVAguBewIf0waJhuUYmBu8igzSQQuTrBekT9Go/34TFH0GCvp+PAmQ7A2DfgUS5xSFjdsojhDLlA6+UhOhpRiqMt2R/34NC34JDPp+MA2L1g6JfwML/yaHk9Esi/7OpA6pYx22nxqyE+iF/38FA34LDvt+Hg+Fxg+QfwECGy+Nkc0ik+/AuA+YcCXRlxy+/e2C/38D+X4MDvx+Bw6Cuw+WfgX0OCqWitQOpOisyw+OdynwkB7N8u6D/n8D7n0NDv1+7Q2DtQ6beBTcThughuDv0eiN1w6IdysMih3a8O2D/X8D43sLDP5+1AuJsQudah3AXA+pjunNK++K4AiFcDAjhxvm8+yD+38C23kJCgB/wAqTqQikXBarYQivoe+tYPit5QCEaDgwhBfv9+2D+n8A13gHCQJ/tQmanAiyTwmdYgSvvvOUdfvO5faEYkIwgxL2++2C+n/91ngFCQR/sQedkAjFN/yOXQGq4vaFfvzu4O2GYUoiggz4AO2C9n751ngBCQZ/tAiahgne+eqDVQOh/fOCf/8I0+qLZE7+gwPsEeyE8n7513j8CQh+vAaVgg37xNOaSQOYDO+DfQMUxuqRX0fTh/rbI+uI73772Xn4Cgl+ygCNhRIYr8utPQGRCOuDfggPu+yXTTWqjvLJN+mQ7H393Xr0Cwt+3fWGjBssoNS6NP+M9eaEfgwHsu6dLh6Nmuu3S+ad630C5HvxDQt+9+SEkiU1muC7LPyJ3eSJfg8Cqu2lDAiCquWmXuGx7X0J6nzwDwt+F9iJkSotpeGuHfmEy+SQfg/8nuiz9P6CveKZbt3L8H0N833vDwp+ONyUiCQXxNSZB/iBveWXfgzxlOPF6v6DzuGPd9vo8n0PAH7tDwh+U+yigxTyDcmO7veDtOideQTajODW6gOD2OWKedkC830RDH3tDQd+YfqvjgbIUtmn1PeJr+2ga/67h+Lm8AeC3O6HddMU9n0SFXzvCwV+ZgO0qf6kc+3NvPeVrPKhVQOihOjw+QmC3PqGccwb+X0TGnzzCgJ/ZAayzf2Mfvj3r/eeovWsOByRgvH2BAiB2AeIbsQW+30WHXv2Cv9/Xger8f6CfP8cr/eekvTC/zGLgfn3EQaCzxGMbb8F","r":"BQAKANkBCAAKANoBCQAKANYBCQAJANABBQAGAMwBAQABANAB/f8BANQB/P8BAN4B/v8AAOoBAgAAAPEBBAD+//QBBwD7/+4BBwD4/+gBCAD1/+oBCAD2/+sBBQD3/+cB/f/5/+IB9v/7/+IB8f/9/+MB7////+kB8f8BAPQB+P8CAP8B/f8EAPkBAAAHANcB","D":161.84,"T":0.633,"sg":1},"corre":{"n":24,"v":"AX4OG3wABP1/QAeTCv+BfPcZxPaRkv/AveGZpQanQ9+a9SWHYLMeA38LG3wCA/1/OAmOCwSCfPcY0faKhgHbne+zqQSjSuGe6SWJZrUNBn8FGnwDA/1/MguM/AqBfvwP4vuFgf73jvbKsQCdVuSm3iWLa7z4CX8AFn0CA/9/Lw+L5QyEf/sH9gaBgvcLifXWvPuVZOu10iOPbcbkCn75FH0CBQB/KBGJ0A2Lf/cADxGDhO8Si+vTyvWNcfTIxR+UbNLRCH72EH4CBgB/GhKFwg2SfvT4KBaKg+sJleHD2fGIef7buhuaatvECH70CX8CBgF/BxKCuA2YfffrPRSTg+7yrNip5O2GfQntsxieaOK9C37zAX8BBQF/8hCDswyceAHWSw6aifTX68yO6uqFfRT8rRSiaOi7CH7z+38AAwF/3A2HsQqdaA24Ugafl/u5PNaY7ueFex8EqA6lafC6BH7z93/+AQF/xAiQswibRhyaVAChrwCeY+K37+OGeCkGpQioafe6AX7z9H78AAF/uAaYrwWeBjaNUf2fzwOLdeLX7eCHdTEEowOqa/27AH7x8n76AAN/vAiVn/+u0ziXTPya7wSCe+X0692Iczb9pP+obgDA/X7w8n75AAR/xAuQkPrFtSahRPyVAwKBfewI5tyJcjbwqP6kcQDG/H7y8374/wV/0QuLh/jcng6wPfyRB/6BffEO4NuLcTDfsP6edf3P+n719X72/wZ/4AiFgvvyk/q/OPqO+vmBffAM2tyMbibNugCWevfd+X/6+H71/wZ/9QGCgQEBj+7JNPiM4/aFfvEK09+OaRm8ygSNfe3x/X//+n71Agd/D/uCgQYCj+7JK/WJ0PeLfvIFyeORYQqv3QeGfOQH/X8D/n71BAZ/KPaIggn5mu22HPSFw/aRfvP+wemUWfyl8AmCd9wa+38FA371BQV/PfaRhQjjsumfCfSCuvWXffLvuu6YUvOg+wuCcdQn+X8GC373BgR/SvqZjgXHAuOE9PWCtPSbd+zXs/OcTe2dAg6Caswv+H8HEn35BgN/Uf6eoQGrU/Ch4PeFs/acZuq4rfigSemaBRODY8Q0+38HF337BQJ/UgKfvP+UcPrFzPmNtfiaTPGbqP2lROWYBhmEXr01/n8IGXz9BAF/TwSc3f2Gff7pvPqVs/qbM+2NpAGoQeKXBB+FW7Yx/34MGnz+BP9/SAWX+f2Bf/wHu/iWpPyo/9qHowWpQd+Y/iOGXLMq","r":"AwAJAPIBBQAIAO8BBgAGAOgBBAABAOAB///9/90B+f/8/90B9v/7/+IB9v/6//AB+f/9//0BAAD+/wsCBAD+/wwCBwD8//YBCQD7/+wBCQD7/+YBCwD8/94BCwD//9gBAgAAANcB+/8BANgB9/8CAOAB9v8DAO4B+P8CAP4B/P8CAA0CAAAEABcCAgAHAPoB","D":139.67,"T":0.733,"sg":1},"trota":{"n":24,"v":"/n8JHXwG+fx/QBCU8gGCdgIv3fSGlve6PR+VnAuyP/uS8iaIXawU/n8IG3wH+fx/OhCQ9gOBdAA15viEjvXKHzyUoQytSfyY5ieKX6wH/n8HGHwJ+vt/NBCN8ASCdwAt8/yCh/Pb+keXqAmlVQCi2SeNYrD1AX8EFX0K+/x/MhKN4QSFfAQaBAKBhPHq3kSatgOZZAWyzSiTY7fgCX/7FH0K/f1/MBSM0QWKfgYMFwiDgvH11D6bzPmMcg3JwSmaYMLIEX73FH0LAP5/KRSKxAeQfwYGKwiJgvT05kSY5/CFehfmtSihWdGyFH35E30KAf5/HBSGuweVfwb/PAOQhProFEWY/uqDeyACqyaqUOCjE336D34JAf1/CxODtgaZfgjySfqYigLSRDGhDeeEdigboySxSeqbE377Cn4IAPx/+hGCsgaceQvaTvOdlwi5ZRa2FeaGbi4sniG2RfKWEn78Bn8G/vx/7A+Drweeag27Te+dqwqidwvUF+WGZzQ1mxy4Q/iUEn77BH8G/f1/4gyFrQigVQqiSe6ZxQaQfgr3FeOGZDg3mRa5Q/2UE336BH8G/P5/3wuGpQeoR/uXQe+U3gKGfQMWC+OFaTksmg62SACYFH34BH8G+v9/4QqFmwWzMNyQOe6Q6/+DeQEo/uKFbzgbngiwUQKeFH33BH8E+gB/6QmDkQPCAsyMNO6O6/yDeAEp8OKGdDQGpQSoXAGoEX75Bn8C+gB/9waBiQHT19KRMO2M4fqFe/we4eOJdS3srwSeaP24DH7/B38A/AB/CgOBhAHjyNKYLeuL0/iKfvcR0OOObyTPvweTdfXPB38GB3/+/wB/IACFggLtz8WbKemKxfiQfvQKwOWVYhiz1Q6Je+jsBH8ICH/+AAB/NgCNgwHr67eaH+qHu/eWfvEEs+ieUA6e7BSEedsIAn8HDX7+AQF/RwSXhv7cHruaEOuEtfeafu/8qeumQQeT/BmEcc8dAH8FE37/AQF/UQufj/nGT9ml/+yDsfidfO3rou+sNwKNBRyEaMUqAH8EGXwB/wF/VBCin/WubPG/7u2Er/ifc+jPnfWxMf+LCB+FYb0uAH8DHXwE/QF/UxKhtfaaevnf4e+GrfigYOSymvy0MP2KByGGXbYsAH8EHnsF+wB/TRKdzfqMf/wA2vGIqfikUOehmQO2MvuLAyOGXLEn/38HHnsF+v5/RxGY5P6EfAAd2fKIoPitSv2Zmgi1N/qO/CWHW60f","r":"BgACAP8BCAABAPkBCQABAO4BCAAAAOMBAwD8/9oB/v/6/9cB/P/8/9kB+////+EB/f8BAPABAQADAAMCBgAEABYCBwACABECCQABAPYBCAD//+0BBgD//+MBAQABANoB+/8EANEB9f8DAM8B8/8BANYB8v///+MB9f////UB+v/+/wgC///+/xcCAgAAABgC","D":108.072,"T":0.75,"sg":1},"camina":{"n":24,"v":"9n4JCH8F8/5+RwmXBQSBfAsXwveSwveScw/M1PuJ+vCCMRKMcebM938ECn4G8v9+QwmU9giCfhAHx/uPsfWdViCo2f2H9e6DKRKJbuXH9X79CH8G8gF+OAqP6wuDfRQD4QWFne6zKjaV3vyG9+yDIRKHaOe78374BH8G8gJ+KguJ5gyEfRUC+gqClum+HUaa4fuF/+yDGRCEXeys9H75/n8G8gJ+HQyF4g2FfRYAEAuDmOm7Mkej5viEC++DEQ2DTvSc+H/5+X8E8wN+EgyD3Q2HfRT+JAuHoeuvTj6x7vSDGvKEBg2CPfyR/H/3938D9AN+CQ2C1w+JfhH9NAiNsu2eZDfI9e+DLPmJ+gyCKgSIAH/19n8D9QR+/g2C0xCKfhD4PwWSzvKMdC/q/OqDPgGR7QyDFQqDBH7z9n8D9wR/8Q2D0BCLfRDyQgKU9PiCeCcQBOaETAib4AuGABCCCX7x9n8C9wV/4g2Fzw+MfBDqRP6VF/2DcxcxC+OFWA2l1gqJ6xOEDH3w9n8C9wV/0g2Kzw2LeRHdR/yXJf6HbQxBEOGGXxGuzwqL3BKIDH3v9H4A9wZ/yAyPyQyOcxHMRvyWHfyEdQ0wEuGGYBOwygmN1RCKDH70837/9wd+xQqQvQuUZQy0Rf2VEPqCfQ4SD+KFXxCtygeN0w6KCn76837+9wZ/1AeJqQykR/6XQf6TA/aBfgoGCeWEWgunzQaM1w2JCn8C9H799wR/6wKDmhC2/tmHNfuN/PSCfwkFBemDUwig1AWJ4Q+GCX8G9n/+9wJ/Af6BlRS/8ryWJvqH+PSCfwkFAeyDSgSZ3waG8BKDB38F+X//9gF/FP6DlxW8GribGPiE9fSCfwoF/O6CQQGT7AaDBBKCAn8E/H8B9QB+Jf+HnxOwSsarDfaC8PSDfgwE9e+DOQCO+giBHA6F/H8E/n8C9P9+MwCMrw+fadjGB/aC5vOEfg0C7e+EMv+LCQuCNQaN+H8G/38D9f9+PAKQyQqOeubo//aB3/KGfg4B4++FLP+JFw6ESv2Z9X4JAH8E9f5/QAWS6gKDffQR7/WD3/OGfg7/3PCHJP2GJBGHWvSn834KAX8E9f5+RAmVCP2BcwE23vSG3fSGfg781vKJG/qELhKLZe61834MA38E9f1+SQqZFf2DawtE1fSJ1fSJfg700fSLEviCNBKObOrB9X4MBn8F9P1+SAqYEQCCcgs3y/WNy/WNfAvl0PiKBfSCNRKOcOfJ","r":"AAAJAPABBwADAPUBCwD7/+wBCwD2//UBCQD1//oBBQD0//0BAQDy//sB/v/x//wB+//w//wB+v/x//oB/P/x//oBAADy//UBBAD3//QBCAD7//MBCQADAOkBBgAIAPIBAgAKAPYB//8MAPgB+/8PAPYB9/8QAPMB9P8RAPEB9P8RAO8B9v8RAPEB+f8OAPUB","D":82.479,"T":1.083,"sg":1},"lado":{"n":20,"v":"E335DH76QgNtQLmtxE2vNKmzYjbEyNWXdQnQ0amwYK0KyVu7Y0DQE331DX77QwRsQrivuzunNJvHYTG9ydCYdfbQzK2vXqsHyFu7Yz/QE33xD379RARrQrWxtyKeOZLjXiy3yNKYewTgx7GuXKkDxlm6ZD3OE3zwEX7/RQRqQLKzuQaXPpECXCqzxtuWfBz3w7SuWqf/w1e6YzvLFHzxE34CRwFpPa22wu6TPZUeXS22xeSTeSb/wLetXKj9v1W7YD3HFnz0Fn0FSP5pO6i6zdyROpw0XjO7xO6ReSf6wLqsXqr8vlS7W0DDGXz4GnwHR/ppOqO/2NSQNJ9AXDu/w/mReSf3w7qpYa79vlO7Uka9HXz8HXsIRfVqOqDF3teNLJo+WEHAwgaReCj0ybmmZLH/vVK6SE25IXsAHnsIQu9rPJ3L4OGJJo8tVUbBwRSTdi7x07ejZ7YDuk+6QFK2JnkFH3sIPultPZvQ4PGGI4gWUEq/wySWcjb03rOharoItUu5PVS3KXgJH3sHOeRuPJrS4AKFIYYGSk27xzSbbz756LGgbb8NsUa5PlS4K3cNHnsFNeJwOZnR4RWHHoUAQ0+2zkShakb576+gbsMQr0O5QFO4LHYQHHwDMuJxN5rL4ieLHIT9PU+y11CmZkv6866gb8URsEO5RFG6KncSGX0BMOVyNp7D4zeRG4T5PE+w3VSnZkwC86yib8YSska4Sk69JXgRFH0AMelzNqS740SZHobvQkyy3k6iZksL76mlbsQTt0m3UEzCIHoPEH7+NO5zN6u04U+iJYzdS0e22UGaZUwL6qeobMETvE62VkrHHHsNDX79N/RyObCv3VeqMpvGVEO80yySZksC5aararwTwVK3W0fLGXwIDH77OvlxOrSt2VuwQbG0Wz/BzRONaEj14KWuZ7gSxVa4XkXOFn0DDH76Pf1vPLer1Fy0RsCsXzzGyfiOaz/m26WvZLQQx1m6YEPPFH39DH76QABuPrirzVi0PrmrYjrHyOKScinZ1qewYrANyVu7YkHQ","r":"9//u/6YB9v/t/5wB9v/s/5MB9f/v/4cB9v/4/38B+f///34B/P8GAHgB/v8MAHIBAAARAHMBBAATAG0BCQAUAGoBDAASAGwBDgAPAG0BDgAKAHEBCwAFAHsBBwAAAIcBAwD8/5MBAAD3/50B/P/0/6QB+f/x/6YB","D":72.477,"T":0.467,"sg":-1.0},"quieto":{"n":25,"v":"834K8H4J4Pp79/SC5fOFedgE+guC2QuIczUK/f6BM/eMAf+BLwiK730J6n0K4Ph79vWC5fSFedkE+wyC2QyIczYJ/f+BM/qMAQGBLguK7H0J5nwL4fZ79fWC5vSEedoF/A2C2guHcjcI/ACBMv2LAAKBLQ6K7n0J5nwL4/h77/KD7vKDeNgFAAyC2gqHczYH+f+BMfyL/QGBLA6K9H4J6n0I5/t88PCD8PCDeNYGAQmB2QiHdDMJ9/uBLvmK+/+BKAuI+38J834I5f188e6D8e6Dd9UFAAaB2AeIdTEL+fyBM/iM/gGBLQeJAH8L+38J5f188++D7+6Dd9QE/QaB2AeIdTEL+f2BMPSL/wKBLgWK/38K/X8K4/188/CD7fCDeNUE+weB1wmIdTAN+v6BLvKK/wKBLgWK+n8K+X4K4ft79/OC5vKEeNcE+QqC2AuIdDMM/P+BM/aMAAGBLwaK9H4L834K3/l7+vWC4PSGedkD9wyC2g2IczUM/f+BM/eMAAGBLwmK8X4I8H0N4vd7+faC4/WFedoD/xCC1wuIcTkD/P+BM/mM/QGBLw2L938E9H4O5vp89/GC6fCEeNcECQ6C0gSKcjf/+f6BMPaL+QWBKxCKAH8F934H6P998umE8umEdtEDCwWCz/6LdTIA9vqCLvOL+gKBKwmJ/38I9H4H5v588eaF8eaFdc8FCgGBzvqLdTH++fuBNPaM/gGBLAeJ+X8H7n4H5/598euE8OuEdtECCQeB0P+KdDP/+fmBNPiM/AGBLAiJ8X4G6X0J6/x9/fKC5vGFeNYCCQ6C1AWJcjj+9vmCMfqL+AGBKgmJ7H0H5nwM6/l9//eB4/WFedgCBRGC2QuIcToB9fuCMPyK9gSBKQyI6n0I5XsQ6vZ9AvmB4veFedkCBBSD3A6HcDwB9v2BMP6K9wWBLA6K6HwJ5XsS6fR8AvqB4/eFedoDBBSD3Q6HcD0C9wCBMACK9geCKxCK7n0I6nwR6PV8AfaB5vWEedgDBhGC2wqHcToC9/+BMPyK9gaCKwyJ+H8H8n4N5Pp8/vKC6PGEeNYDBw2C1gaIczcC+P6BMfiL+wSBLgmKAH8I+n8I4/989u2D7+2Ed9MCBgiB0wOJdDMD+fuBMfKM+wCBLQOJBH8K/X8G4wB88uiE8uiEdc8CBQKB0v+KdTEC+fuBMvGM/QCBLgKJ/38L938G4/589emE7+mEddABBgOB0v+KdTIB+PuBMfSM/ACBLAaJ8n4M7H0H5vx8BO+C4O+Gd9QACAuC1AOJczYA+PmBMfeL+f+BKQmI","r":"AAAAAPEBAQD9//EB/v/8//EB+v8CAPEB9f8NAPAB9/8TAPEB+v8SAPEB/v8LAPIBAgACAPEBBQD6//ABAQD1//IB+v8KAPEB+P8pAPAB/P81AOwB/P8iAPEB+f8IAPMB9//2//QB9P/t//MB8f/r//MB7v/3//MB8/8HAPIB+P8YAPIB+f8qAPAB+v8pAPAB+v8SAPAB","T":4.0,"imp":0,"fps":6},"pega1":{"n":46,"v":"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","r":"tfzM/+sByfzM/+cB3vzK/+IB9vzI/94BEv3F/9YBMP3C/84BUP3A/8gBcf2+/74Bkv28/7YBtP25/7YB1/23/7kB//21/8EBLP61/84BYP62/94BmP65/+EB0f68/8QBCv/A/6wBRP/G/6EBe//O/5YBq//a/4wB0f/r/4UB8f/5/4MBDQAGAIIBJgAUAIQBPAAiAIsBUAAvAJIBZAA+AJsBeQBOAKYBjgBfALABogBzALoBtACFAMIBxwCZAMYB2gCuAMYB6QDAAMQB9ADQAMEB/gDfAL0BBgHtAL0BDgH6AMIBFAEHAcsBGAEVAdMBHQEiAdcBIQEwAdoBJgE+AdwBKgFMAd0BLgFaAd4BMgFqAd0B","T":1.5,"imp":0.72,"fps":30},"pega2":{"n":45,"v":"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","r":"rvxaANsBxfxXANsB3fxTANsB9/xNANoBE/1GANoBMf0/ANoBUP04ANgBbv0wANcBjP0pANgBqf0jANgBx/0eANgB6v0YANsBE/4QAOQBQP4GAO8Bdv77//MBrP7x/9wB4v7p/8IBGf/k/7kBUP/h/68Bhf/g/6IBtf/m/5kB2f/w/5UB9P/6/5gBCwADAJ4BHgAMAKgBKgAQALMBNgAVAMQBQAAdANcBSQAoAOwBUgAuAP0BWgA2AAYCZAA+AAgCbgBFAAUCeABOAAACggBWAPgBjABdAOwBlgBkAN8BnQBrANUBpQBxAM0BrAB2AMgBsAB7AMcBtAB/AMgBuACCAMoBvACFAMsBwACHAMwB","T":1.467,"imp":0.75,"fps":30},"pega3":{"n":46,"v":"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","r":"L/w+ANsBRPw5ANUBXvwyANABe/wpAMgBnfwgAL8BwfwXALYB5fwPAK4BCP0HAKsBK/0AAK8BT/36/7UBdP30/70Bn/3u/8sB0P3o/94BBv7j//EBQP7f//UBev7c/9kBtP7a/8MB7/7Z/7oBKf/Z/60BYf/Z/54Bk//f/44Bvf/p/4AB4f/2/3sB//8AAHYBGAAJAHIBMQASAHUBRwAdAHsBWwAoAH8BbAAxAIIBfgA+AIoBkABOAJIBoQBgAJkBsQBxAJoBvQCBAKABxwCRAKoBzwCeAK8B1gCpALIB2wCzALcB3wC9AL4B4gDGAMUB5QDQAMwB5wDaANEB6ADkANUB6gDvANkB7AD6AN0B7QAFAd8B","T":1.5,"imp":0.77,"fps":30},"salto":{"n":31,"v":"BHzmBH4OHgF8LhCLnwmveNb/YAetmvi0bSnO3+GJVier3BaIYM6+BXzk/n4LHgN7GBGEmAq4dtL0bQO/vfqUfBv47uKGWD27yRmQYNW4B3zm+H4IGwV8/RGCkwm/ctLecQHG5viEfQwV++aEVk/OuRubYd22BX3r734FFgZ95w+EjwfGZea3cAHEAvKCfAAcBOyDT13erx6jZOO3AH3p530AEAh+4w6FigjRIQuGbQK/BuuDfQMVDPGDSGftrySlaOS8+nzk43v8Dgt+9A2Chgvfxu+RagO69OaEfgoPFvWDRGv5vSydb97M833r4nv6Dw19GQqEhQrj3MGYZwG24OaIfg8LIfmGQmwD3TSSc8/o7n755nz4Eg19RQqWiwPQKLOjX/+s0eaNfRMILfWKRGoNCjmParwK7H377X31Fw98ZRG1pfeoYsjFU/+gxuWSfRgHPeuTSmQYNjmcWa0k63329X71HBF7cxrR1u2Ke+HzP/2SweiUfBsCTNuhUlwfVzSzSqUw6Hvu/H/4HxJ6eB/jCO6DfPYYJPSHwe6TexvzVsq0XFEiaDLLRqIw53roA3/9IhF5eiDvKPSIeAMpCOuDw/WRexXqWbnHaUEecDPhUKYo5XrnBn8BJA15ex/3PPqQdQgx8uaFwPWTeCHmV6zadSwYcjf1ZLYc33nsBn8GJQh5ex78SvyZcwg23eiIuOmaShmcUKDofBMWbz4DddUW2njyBH8KIQN6fB38U/2gcgc4y+aQruGkGtuKRpfxffUWZ0kKffgX2Xn9An4MHf98fBr6WP6kcQU5veSYody02dOQPJD2dtcYW1gNehYb2HgGAH4OGft8fBn0V/+kcwM2t+eblNTOsN+jL4r4ar8cSGcPci8d1XcF/n4PFfp9ehvoUv+fdgQwtfCajc3vmeG8H4X6XK0aMHUQZkcc0XYD/H4PEfl+dh3aSv6ZeAMotPuakMYOjODYD4L6TZ0WFnwOUV4a0HUF+X4PDfd+cRzMQP2TewAgsQOcmb8khuHv/4H3PZIQ/H8IOHAX0nYL934QC/R+ahq/NvuNffwYrgmfpLk0hOP+8YPyLooJ4XsAG3sS1HYR9X0RCfJ+YhezLPiJffURqw+jsLI8hOUJ5IbsIIUCyHL4/H4L0nQV8X0RB/B+WBSnIPaGe+gUqRanuqo+hOcK2IvkE4L7s2Tw4XsC0HMW7HwQBO9+ThCdEvaDd9sZphyrwaM6g+z/0JDcBYL0olPpynP70nQV6XwPBO9+RwyXA/uBeuDxpR+twp81g/fuypbU+4Lulj/htmby2ngT53wNBfF+QwuV7waCevHhqCKrv6AzhgbexZzM9oTmjyzZpVXn43sN5nwKCvZ+RA2V1w2IfeoAsSSjtqc2ixHRxaLD8ofcjhvPnETa7H3/5XwKEvt+RxKYxRCReuERxyiWqbc5lBrCy6i19IzOkw3AnTfH7nzt4XsMGQF9RBaXuBKZd9QJ6SiKmM41piWu1bGmA5S9ngKwqS+w53rl3HkMGwV8OReRrxSgc8oCFB+Gh+gf0DmZ5ruZHKStqfqjxCyZ4njl1ncLHAd8KRmLpxKnc8oAOBOQgfz7G0ea+8iON76jsvad7C6L","r":"AAAAAKsBNQD9/64BcAD7/68BsAD8/7IB8AD5/6oBKgH2/5EBXQH3/4gBigH6/5IBtQH5/6EB3wH3/7oBDQL2/+MBPQL5/wkCbQL+/ykCnwIFAFsC1AIKAHoCCwMRAI4CQgMUAJ0CegMUAI8CswMTAHIC6wMVAG0CIgQZAGUCWQQcAFcCkAQgAEUCyAQiAC8C/QQjABsCLgUgAPsBWAUcAM8BewUUALEBmgULAKUBvgUHAKYB5AUFAKcB","T":1.0,"imp":0,"fps":30},"pen1":{"n":95,"v":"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","r":"KPshAOYBLvsiAOYBNfsjAOUBPvskAOUBR/slAOQBUvsnAOUBXvsoAOQBavsrAOABePsuANsBh/szANYBl/s5ANQBp/s+ANUBuPtEANkByftKAN0B2vtPAN0B6/tUANwB/PtYAN4BDfxbAN8BHvxeAN8BMPxfAN8BQfxgAN0BU/xhANoBZvxhANoBevxgANoBjvxeANoBo/xcANoBufxZANsB0fxVANsB6vxQANsBBf1KANoBIv1DANoBQf07ANkBX/00ANcBff0tANgBmv0mANgBuP0hANgB2P0bANkB/v0UAN8BKf4LAOkBWv4BAPQBkf72/+sBx/7s/80B/v7m/70BNf/i/7UBa//g/6gBn//i/50Byf/r/5YB5//1/5YBAAD//5sBFgAIAKMBJQAOAK0BMAASALsBOwAZAM0BRQAiAOIBTgArAPUBVgAyAAMCXwA6AAgCaQBBAAYCcwBJAAMCfQBSAP0BhwBaAPIBkQBhAOUBmQBoANoBoQBuANEBqQB0AMoBrgB5AMcBsgB9AMgBtgCBAMkBugCEAMoBvgCGAMsBwgCIAMwBxwCKAM0BywCMAM0BzQCOAM4B0ACQAM8B1QCSANEB2QCVANMB3QCXANQB4ACaANQB4wCcANMB5gCeANMB6ACgANMB6QCiANMB6wCjANMB7gClANMB8gCoANMB9ACqANUB9wCsANcB+gCvANoB/gCyANwBAwG1AN8BCAG6AOEBDQG+AOMBFAHDAOQBGgHJAOMB","T":3.133,"imp":1.6,"fps":30},"pen2":{"n":88,"v":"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","r":"H/s9AO8BJvs4AOwBLfsyAOsBNfsrAOsBPPskAOwBRPseAO4BTPsZAPABVfsUAPEBX/sRAPQBavsOAPUBdvsMAPYBgvsLAPMBj/sJAPEBnvsGAPABrvsEAO0BwfsCAOkB1PsAAOcB6fv//+0B/vv9//IBEvz7/+4BJfz6/+oBN/z5/+kBSPz4/+kBWvz3/+gBbPz2/+cBgPz1/+UBlfzz/+MBq/zw/+EBxPzt/94B3/zp/9cB/vzl/84BH/3h/8kBP/3c/8IBYP3Y/8MBgf3U/8cBo/3R/9EBzP3O/+EB+v3L//YBLv7K/wYCY/7J//8Bl/7I/+cBzv7J/9wBBv/L/9IBO//N/8MBbv/Q/7QBnP/Y/6YBwf/l/5gB4v/z/5ABAAAAAIsBGgANAIkBMQAaAIwBRQAlAJABWAAzAJYBawBCAJ0BfQBTAKUBkABmAK8BogB6ALgBswCPAL4BwgCkAMIB0AC4AMUB3QDKAMUB5wDYAMYB8QDlAMYB+wDvAMYBBAH3AMcBDQH+AMkBFgEFAcsBIAELAc4BKQERAdEBMgEWAdMBOwEaAdQBRQEdAdYBTwEgAdcBWQEjAdgBZAElAdgBbwEoAdoBewEsAdwBhwEwAd8BlQE0AeABowE3AeABsgE6Ad0BwwE9AdgB1gFAAdcB6AFEAdoB+gFIAd4BDAJNAd8BHQJSAdwBLQJXAdwB","T":2.917,"imp":1.6,"fps":30},"pen3":{"n":81,"v":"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","r":"avuF/98Bb/uF/98BdfuF/98Be/uG/98BgvuH/98BivuJ/+ABkfuK/+EBmfuM/+IBovuQ/+MBrPuT/+QBufuY/+QBw/ud/+AB0vui/94B4/uo/98B8vut/+ABAvyy/+MBEvy3/+YBIPy8/+gBLvy//+oBO/zC/+wBSfzE/+4BVvzG//ABZPzI//EBdPzJ//ABh/zK//ABmfzL/+4Bq/zM/+wBv/zM/+kB0/zL/+UB6vzJ/+ABBP3H/9oBIf3E/9IBQP3B/8sBYf2//8MBgv29/7kBo/26/7YBxf24/7cB6v22/7wBFP61/8cBRf61/9YBfP63/+MBtf66/9UB7v6+/7YBJ//D/6YBYP/K/5sBlP/T/5EBv//i/4gB4f/y/4MB//8AAIIBGgANAIIBMQAbAIcBRgAoAI4BWgA2AJYBbwBGAKEBhABWAKsBmABpALUBqwB8AL4BvgCPAMQB0QCkAMYB4gC4AMUB7wDHAMMB+QDYAL4BAgHmALwBCgHzAL8BEQEBAccBFgEOAc8BGgEbAdYBHwEpAdkBIwE3AdsBKAFFAd0BLAFTAd4BMAFiAd0BMwFyAd0BNgGDAd8BOAGUAeEBOgGjAeIBOwGwAeQBPAG8AeUBPgHIAeUBPwHSAeUBQQHbAeQB","T":2.683,"imp":1.6,"fps":30},"pen4":{"n":89,"v":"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","r":"lPtVAOABoPtUAOEBrPtTAOIBuPtSAOMBxftRAOUB1PtPAOkB5ftLAOsB9vtIAOkBCfxFAOUBHPxCAOEBL/w+ANsBRPw5ANUBXvwyANABe/wpAMgBnfwgAL8BwfwXALYB5fwPAK4BCP0HAKsBK/0AAK8BT/36/7UBdP30/70Bn/3u/8sB0P3o/94BBv7j//EBQP7f//UBev7c/9kBtP7a/8MB7/7Z/7oBKf/Z/60BYf/Z/54Bk//f/44Bvf/p/4AB4f/2/3sB//8AAHYBGAAJAHIBMQASAHUBRwAdAHsBWwAoAH8BbAAxAIIBfgA+AIoBkABOAJIBoQBgAJkBsQBxAJoBvQCBAKABxwCRAKoBzwCeAK8B1gCpALIB2wCzALcB3wC9AL4B4gDGAMUB5QDQAMwB5wDaANEB6ADkANUB6gDvANkB7AD6AN0B7QAFAd8B7QAQAd8B7QAbAd8B7AAlAeAB7AAuAeEB7AA1AeEB7AA9AeIB7ABEAeIB7ABKAeIB7ABQAeEB7ABVAeEB7ABaAeEB7QBeAeAB7gBhAeAB7wBkAeAB8ABmAeAB8gBnAd8B9ABnAd8B9wBmAd8B+gBlAd4B/ABjAd4BAAFhAd0BBAFdAd0BCAFaAdwBDQFWAdwBEgFRAdsBGAFMAdsBHwFIAdoBJgFCAdoBLgE9AdsBNQE4AdwBPQE0Ad0BRAEwAd8BSwEtAeAB","T":2.933,"imp":1.09,"fps":30},"cabezazo":{"n":41,"v":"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","r":"qP4GANgBqf4GANMBq/4GAM0Br/4GAMcBtf4GAMIBuv4HALwBwP4IALcBxv4IALEBzv4JAKsB1/4KAKUB4/4KAJ8B8P4IAJ0BAf8FAKABFv8DAKsBMv8CAL4BVv8CANsBf/8CAP8Bpv8AACQCxf8AAEMC3v8AAF0C9f8AAHICCwAAAIECHwAAAIgCMwAAAIgCSAD//4ECXgD//3QCcwD//2MCigAAAE4CowAAADQCvwABABUC3AABAO4B9AADAMsBCAEEALQBFwECAKEBIQEBAJUBKAH//48BLQH9/44BMQH7/5ABNAH4/5QBNwH3/5sBOgH1/6IB","T":1.333,"imp":0.68,"fps":30},"barrida":{"n":19,"v":"/n/7937z8AZ+B/6B6/mDfvQIIgeG3A2HedkE7vSDJwOH/wKBKveI/H/79n7z8gZ+Ev6C9PiCffoUKweJ5w6EeNgM7vSDJgOH/wKBKfeI+n/59n709QV+Hf6EAviBfPoZOAiO9Q2Ced0S7vODJwSH/wKBKfeI+X/49X729QR+Kv2IEPeCe/ggRAmVAguCeeUc7fGDKQWI/wSBK/iJ+X/49n748gN+OPyOHvWFePopTwqdDwmCduwr7e6ELwaK/waBMPmL+X/59n757QN+RvmWKvOJd/0uWgqnHAaEc/E07uyENwiO/QuCO/iQ+X/59n765QF8UvafNPGNef4nYgmwJgWHc+8z7+uEQAeS+RKDSvSa+3/49n772gF5W/OoPu+SfPwdaQi5MAaKcucy8OuESgOZ9xqEV/Gl/n/493/7zgJ1YfGwSe2ae/gdbgfBOQmPbuE38+qEUf2f+R+FYPGvAX/5+3/7wQJvZ+63VeukdvQscgbIQwqUZ95C++mDVfWj/SOGZvS2BH/7/n/7twJobOvAYOmwaO9HdgXRTQybWt1SA+eEWO6mBCSGavq7BX/9AX/9rgJhcejLaee+UO5heQXbVg2kSeBjCuSEWeepCiWHbQG/B3/+A3/+pwNbdOTUcuTPMutzfAXmXxCtOuRuEOKGWuKsEieIbgbBBn8ABH//ogNVd+Hhd+HgGOh6fgbxaRO6LuJzFN+HWt2tHCiLbQzBA38CBX//nQJQed3xed3w/eh9fwj+cRbKJt91F92IW9uwJimObBLAAX8EBn8AmgJMedoDedoD6Oh6fgkPdxncHN94FtmJZNi9LymRbRbDAn8FCH/+lgNGd9kTd9kT3et4egshexvtEed7ENSKd9ntMSqTehXiAn8FCn76jgU4dtcYdtcY2vV5dgwtex34CPF+I8aUeeIXQCycfQcWAX8DCX73hgchdtYSd9YR6ON5dQ4vfBv9Avl/RrqweOkhZCi9eQYn","r":"//8AAPMB/P8BAPAB9v8BAPEB8v8BAPAB8/8CAOsB9v8DAOIB/f8FANUBBgAFAMQBEgAEAKsBHQAEAIoBJgAEAGQBLgAEADoBNAAEAAwBOQAFANkAPgAGAKEAQgAHAGEARQAGACAASAAGAP7/RgAHAAgA","T":0.617,"imp":0,"fps":30},"sienta":{"n":47,"v":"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","r":"AAABAE4ABQAJAEkACQAOAEgADQARAEwAEAAUAFIAFAAYAFMAFwAdAE4AFwAgAEUAFgAfAEEAFgAeAEgAGwAeAEgAIQAgAEcAJwAjAEUALwAoAEIANgAwAEUAPQA5AFEARQBAAGIATgBHAHIAVwBQAH4AYQBZAIwAawBiAJQAdABqAJsAegBvAJwAgABzAJIAhAB6AIwAigCDAIoAjgCMAIsAjgCSAIwAjACUAI0AhwCUAKEAgwCTAMIAggCRAN8AgQCSAPkAfwCTABIBfgCVACoBfgCYAEIBfwCcAFsBfwCgAHQBfwCjAIsBfwCmAKQBfgCpALkBewCrAMoBdwCsANgBcACtAOUBaQCuAOsBYgCuAOUBWwCtANwB","T":2.3,"imp":0,"fps":20},"cae":{"n":24,"v":"FnwQGXgiHeJ4Vu6lqCOsbNHQXQip9zqPfesI0gWKXfOqzjiaZuK7IngZH3YjId11XNuxsTqwY8HPVgmjDUSVfOUI3QCGXu+t1DuZYNa5MXEeKnMiItdzYMrB0U6naLvrUgqgAkybeuAL7PyDXueu3TyWWMe4OG0iNW4jIs5wX8DKAFGeZLQTTwyd5U+heN4Z+vmBW96u6TqRT7u4OmooO2kpIMVsXsDIJUmfU6YhTQ2cyE2red4OA/aBVtat9DqQSba4OGgvPWM0ILxnYMXFKEifR5sdVg+ksUe6dODYB/KCUdCr/z+SRbK3N2gwPlw+ILRhY8PNElCfQZUWZgy2p0LCZPOzDO+DTc6oCEqZQ7C4OWcwQlVDIq1aYbvV+lekQpQLcgLJrka+bwjDE+uEScymDFekQa+3PWQwSFBEKKdRXrbU6F2tP5ICd/TUy1OvfPjmFumFRsqlDV+tPq+1Q2AxTUtDL6JHVrHO3WO5OI74dOnR+Vypet0FFeqFRMujD2CuNq2xTFkyVEZBNJw7SqvG2WrGKInrbOjBIV6xcskJF+yFQM6fEluqKKiuV08wXT88NJcwN6O+3XHSDIfcYu2xLGS/a7wAGvKFPNOaFFKhGaGvYkUqZjU2M5IlJp+333bd7IvSWvCoHW/Karr+Gf+EPNiYF0eZBpq0aEAkcCoqMY0YGqOu3njozpXSVPGiDHbUaLj2Cg6CP9WaGjmS8pW9azwfeCMXLYkKD6uj23nzuaHSSfSZA3vhY7bk9R2FQdKdISqN3ZPIcjUVfBoHJYf9BLeY2nkAq7HNOPqO/37xXLnO5C2NPtGcJx+LypfReCoHfg38G4Xz9MeP4XsKmcfQIAOFAX8CUsC21j6aNtGXJxyKuZ7Zex/0fgDxDoPs29mN8n0QieHiAA+CC30QG8WTzU+qK9KSJCOLqanheRTde/LkAIPove6WBX4Pgvb63iCKGXoYtP+ayFy8G9WMIjCPm7btbwvDdObT8oToowGqFH0JgwQXxDCbJnYZnCS7xmXMB9uHIUWbkMT+XgWradvD5YXujxDIHHwEjgw4sz6wL3QUkC7ax2rX8eSFIV+yitEISgCZWtKz24f3hRfqIHv9oRFTqUfEMHUOii/8x2zc3O6IHnLQiNgNL/yKQ9Gf1In+hBsLJXn1txNmplDWLHcMiiwSyW/kyPaOG3vtitMOFP6DJNmN0YoDjB0pKXbrzhNzplbpJHoHji4i0nbzsv6cEH4GkcML","r":"AQAAAK0BPAAFAKYBeQANAJYBtwAUAIkB9QAXAH0BLgEWAHMBZQETAFsBmAEPADsBxQEJACsB7gEDACoBGgL8/zYBSgL0/z8BewLr/z0BqgLe/z0B2ALN/0EBBwO5/0YBOQOj/0gBbwOJ/0EBpgNr/ygB2wNL//4ADQQu/8wAOgQW/5sAXQT9/nUAfATk/lcA","T":0.767,"imp":0,"fps":30},"arriba":{"n":48,"v":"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","r":"AAABAEYAAQABAEoAAQABAEsA/v/+/0oA/P/8/0wA+v/5/1IA9//4/1wA9P/2/2oA8P/1/3sA6f/y/44A3v/v/6MA0P/t/7kAvv/r/9AAq//n/+MAl//f//IAgf/U//4Aa//N/wcBV//M/w0BP//P/xMBJ//W/xUBEf/h/xoB/v7m/xsB6f7o/xsB0/7q/xsBuv7s/xsBo/7u/woBjP70//sAef77/wIBa/7//xoBXf4BACcBS/7+/xoBPP71//4AMP7v/+oAKP7k/+gAIv7W//4AJf7K/ygBK/6+/0wBMf63/2oBOf61/4YBQv63/5wBSP7D/60BVf7V/7sBZP72/7wBdv4fALsBhf5GALgBkf5hALcBnf5vALcBqf5wALkB","T":2.35,"imp":0,"fps":20},"frena":{"n":52,"v":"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","r":"AAAAANIBVwADALoBqgAJALQB+QAPALQBSQETALoBnAEUAMEB8AERAL0BQgIMALgBkQIFALoB3QICAMEBIgMEAMUBYgMLALQBnQMTAJ4B1QMbAI8BDQQfAI8BSAQeAJMBgwQeAJIBugQfAI8B6QQhAIwBEQUlAIABNgUqAGcBXQUvAFcBgwUyAFsBqgU0AGABzgU1AF0B7AU3AFYBBwY5AFQBHQY6AFcBLgY8AF0BPAY+AGYBRwZBAHIBTwZEAIABVwZIAI0BXQZMAJoBYwZQAKUBagZUAK8BcgZYALgBewZdAMEBhQZiAMYBkQZmAMsBngZpAM4BqwZrANMBuQZsANcBxwZtANsB1gZtAOAB5AZsAOMB8QZrAOYB/gZpAOcBCQdoAOgBEwdnAOkBHQdnAOkBJgdmAOkB","T":1.7,"imp":0,"fps":30}};
;
/* Mi jugador: el movimiento. Los futbolistas 3D (mj3d) se mueven con grabaciones de personas reales (mj_captura.js), pasadas a su cuerpo.
   Una jugada es: actores con un recorrido [[t,x,y],...] y gestos (pega, vuela, salta, festeja, lamenta), y la pelota por tramos (la lleva alguien, o va por el piso o por el aire).
   El paso sale de los metros que avanza cada uno, así los pies no patinan. */
(()=>{
const{PO,aV,S,uni}=mj3d,rad=Math.PI/180,TAU=2*Math.PI,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),su=v=>{v=cl(v);return v*v*(3-2*v);},mz=(a,b,t)=>a+(b-a)*t,dan=a=>((a+3*Math.PI)%TAU+TAU)%TAU-Math.PI,fr=x=>x-Math.floor(x);
/* --- las grabaciones --- */
const bin=t=>{const b=atob(t),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u.buffer;};
const CAP={};for(const[k,c]of Object.entries(window.mjCap)){const v=new Int8Array(bin(c.v)),r=new Int16Array(bin(c.r));CAP[k]={...c,F:Array.from({length:c.n},(_,i)=>({v:Array.from({length:13},(_,h)=>[0,1,2].map(q=>v[i*39+h*3+q]/127)),r:[0,1,2].map(q=>r[i*3+q]/10)}))};}
const mzV=(A,B,t)=>t<=0?A:t>=1?B:{v:A.v.map((a,i)=>uni(a.map((x,q)=>mz(x,B.v[i][q],t)))),r:A.r.map((x,q)=>mz(x,B.r[q],t)),cab:mz(A.cab||0,B.cab||0,t),ro:mz(A.ro||0,B.ro||0,t),son:(t<.5?A:B).son,mal:(t<.5?A:B).mal,sue:(t<.5?A:B).sue};
const OT=[0,1,2,6,7,8,3,4,5,11,12,9,10],esp=p=>({...p,v:OT.map((q,i)=>{const[a,b,c]=p.v[q];return i<2?[-a,b,-c]:[a,-b,c];}),r:[p.r[0],-p.r[1],p.r[2]]});
const cua=(k,x,vuelta)=>{const F=CAP[k].F,n=F.length;if(vuelta)x=fr(x)*n;else x=cl(x,0,n-1);const i=Math.floor(x);return mzV(F[i%n],F[vuelta?(i+1)%n:Math.min(n-1,i+1)],x-i);};
/* --- correr: camina, trota, corre y pica, según la velocidad --- */
const PASO=[['camina',1.900],['trota',3.600],['corre',4.800],['pica',6.600]].map(([k,v])=>({k,v,D:CAP[k].D*S})),DL=CAP.lado.D*S;
const entre=v=>{let i=0;while(i<PASO.length-2&&v>PASO[i+1].v)i++;return[PASO[i],PASO[i+1],su((v-PASO[i].v)/(PASO[i+1].v-PASO[i].v))];},largo=v=>{const[a,b,t]=entre(v);return mz(a.D,b.D,t)*(v<1.900?mz(.6,1,cl(v/1.900)):1);};
const paso=(v,f)=>{const[a,b,t]=entre(v);return mzV(cua(a.k,f,1),cua(b.k,f,1),t);};
const quieto=t=>cua('quieto',(t%8<4?t%4:4-t%4)*6);
/* cuánto baja la suela más baja desde la cadera: para apoyar en el piso las poses armadas a mano */
const baja=v=>{let m=0;for(const[a,p,f]of[[3,4,5],[6,7,8]]){const t=-1.500+v[a][2]*23+v[p][2]*22,z=v[f][2],d=-Math.sqrt(Math.max(0,1-z*z));m=Math.min(m,t+d*3.500,t+z*8.600+d*2.500-1.700);}return m;};
const piso=p=>({...p,r:[p.r[0],p.r[1],-baja(p.v)]});
/* --- la volada del golero: de esto no hay grabación, son cinco poses sacadas de fotos. Hacia la izquierda del golero; la otra es en espejo --- */
const VU=(()=>{const P=(a,l)=>{const A=a*rad,U=[0,Math.sin(A),Math.cos(A)],L=[0,Math.cos(A),-Math.sin(A)];return{v:[L,L,U,...l].map(uni),r:[0,0,0]};};
  return[[-.260,aV('ataja')],
    [-.100,piso({...P(24,[[.35,-.62,-.70],[-.35,-.18,-.92],[.9,-.3,0],[.72,.42,-.55],[-.42,.1,-.90],[.9,.4,0],[.55,.1,-.82],[.85,.35,.1],[.45,.75,-.45],[.7,.65,.25]]),cab:4})],
    [.060,piso({...P(48,[[.05,-.72,-.69],[-.05,-.70,-.71],[.7,-.3,-.6],[.85,.25,-.42],[-.25,.05,-.96],[.85,.35,-.2],[.5,.6,.1],[.4,.85,.35],[.35,.85,.35],[.25,.9,.45]]),cab:0})],
    [.260,{...P(82,[[-.05,-.93,-.28],[-.22,-.95,-.18],[.3,-.9,-.1],[.62,-.74,-.2],[-.35,-.92,-.1],[.45,-.85,-.1],[.28,.88,.38],[.1,.95,.22],[.22,.96,.12],[.05,.99,.1]]),r:[0,0,34]}],
    [.480,{...P(93,[[.12,-.98,-.02],[-.3,-.95,0],[.4,-.88,0],[.45,-.89,-.02],[-.45,-.89,0],[.4,-.9,0],[.35,.9,.22],[.2,.97,.02],[.3,.95,.05],[.1,.99,0]]),r:[0,0,9.500]}],
    [.900,{...P(90,[[.30,-.94,.02],[-.45,-.88,0],[.4,-.9,0],[.5,-.86,-.02],[-.55,-.83,0],[.4,-.9,0],[.55,.78,.15],[.3,.94,-.05],[.45,.88,0],[.2,.97,0]]),r:[0,0,8.500]}]];})();
const vuela=(d,s)=>{let i=0;while(i<VU.length-2&&d>VU[i+1][0])i++;const[a,A]=VU[i],[b,B]=VU[i+1];const p=mzV(A,B,i===2?Math.sin(cl((d-a)/(b-a))*Math.PI/2):su((d-a)/(b-a)));return s>0?p:esp(p);};
const vlat=d=>d<-.08?0:d<.050?4.200*su((d+.080)/.130):d<.440?4.200:4.200*Math.exp(-(d-.440)*7); // metros por segundo hacia el costado
/* --- la barrida (d=0: cuando llega a la pelota) y la caída (d=0: cuando lo tocan), y cómo se levantan. Todo grabado --- */
const sin0=p=>({...p,r:[0,0,p.r[2]],sue:1});
const barre=d=>d<.900?sin0(cua('barrida',cl((d+.420)*30*1.050,0,18))):mzV(sin0(cua('barrida',18)),sin0(cua('sienta',(d-.900)*20*1.750)),su((d-.900)/.300));
const caePo=d=>d<1.350?sin0(cua('cae',d*30)):mzV(sin0(cua('cae',23)),sin0(cua('arriba',(d-1.350)*20*1.500)),su((d-1.350)/.350));
const BAR=2.200,CAE=2.900;
/* --- los brazos de una pose sobre las piernas de otra --- */
const brazos=(p,q,w)=>{if(w<=0)return p;const Q=aV(q),v=p.v.map((a,i)=>i<9?a:uni(a.map((x,k)=>mz(x,Q.v[i][k],w))));return{...p,v,son:w>.5?Q.son:p.son,mal:w>.5?Q.mal:p.mal,cab:mz(p.cab||0,Q.cab||0,w)};};
const punta=(p,l)=>{const v=p.v,i=l<0?3:6,L=v[0];return[0,1,2].map(q=>p.r[q]+L[q]*l*4.700+v[i][q]*23+v[i+1][q]*22+v[i+2][q]*7+(q===2?-1.500:0));};

const HZ=60,DP=.2;
/* de una patada: en qué cuadro va, su peso, y su pose. z: {k:'pega',t,a:[x,y],toma:1..3,zur:1} */
const pat=z=>{const k=z.pen?'pen'+z.pen:z.cab?'cabezazo':'pega'+(z.toma||1),c=CAP[k],vel=z.vel||(z.cab?1.050:1.150);return{c,vel,t0:z.t-c.imp/vel,t1:z.t+(c.T-c.imp)/vel,k};};
const pPat=(z,t)=>{const q=pat(z),p=cua(q.k,(t-q.t0)*q.vel*q.c.fps);return z.zur?esp(p):p;},wPat=(z,t)=>{const q=pat(z);return(z.pen?1:su((t-q.t0)/DP))*(1-su((t-q.t1+.400)/.400));};
const lejos=(A,B)=>{let s=0;for(let i=2;i<13;i++)for(let q=0;q<3;q++)s+=(A.v[i][q]-B.v[i][q])**2*(i<9?2:1);return s;};
const fase=(v,p)=>{let m=1e9,f=0;for(let i=0;i<48;i++){const d=lejos(paso(v,i/48),p);if(d<m){m=d;f=i/48;}}return f;};
/* prepara una jugada: recorre el tiempo una vez y guarda dónde está cada uno, hacia dónde mira y en qué parte del paso va */
// inclinar el cuerpo entero desde los pies: ro hacia el costado izquierdo, ca hacia adelante (radianes)
const inclina=(p,ro,ca)=>{if(Math.abs(ro)+Math.abs(ca)<.004)return p;const a=Math.cos(ro),b=Math.sin(ro),c=Math.cos(ca),d=Math.sin(ca),g=([f,l,u])=>{const l2=l*a+u*b,u2=u*a-l*b;return[f*c+u2*d,l2,u2*c-f*d];};return{...p,v:p.v.map(g),r:g(p.r)};};
const mano=(p,l)=>{const v=p.v,i=l<0?9:11,U=v[2],H=uni(v[1]),k=H[0]*U[0]+H[1]*U[1]+H[2]*U[2],L=uni(H.map((x,q)=>x-U[q]*k));return[0,1,2].map(q=>p.r[q]+U[q]*26+L[q]*l*10.300+v[i][q]*15.500+v[i+1][q]*(14.500+4));};
const frente=p=>[0,1,2].map(q=>p.r[q]+p.v[2][q]*46+(q===0?7:0));
/* el pie o las manos van a buscar la pelota: a.toca=[{t,que:'pie'|'manos',p:[x,y,z],an,de}] */
function alcanza(p,q,a,t){for(const z of a.toca||[]){const d=t-z.t,w=d<0?su(1+d/(z.an||.180)):z.queda?1:su(1-d/(z.de||.200));if(w<=0)continue;const c=Math.cos(q.ya),s=Math.sin(q.ya),X=(z.p[0]-q.x)/S,Y=(z.p[1]-q.y)/S,m=[X*c+Y*s,Y*c-X*s,(z.p[2]+.200)/S];const v=p.v.slice();
    if(z.que==='pie'){const e=l=>{const u=punta(p,l);return Math.hypot(u[0]-m[0],u[1]-m[1]);},l=z.l??=e(-1)<=e(1)?-1:1,i=l<0?3:6,h=[0,1,2].map(k=>p.r[k]+v[0][k]*l*4.700-(k===2?1.500:0)),an=h.map((x,k)=>x+v[i][k]*23+v[i+1][k]*22),dh=Math.hypot(m[0]-h[0],m[1]-h[1])||1,ob=[m[0]-(m[0]-h[0])/dh*12,m[1]-(m[1]-h[1])/dh*12,Math.max(6,m[2]-2)],g=an.map((x,k)=>x+(ob[k]-x)*w);const o=dob([0,0,0],g.map((x,k)=>x-h[k]),23,22,[1,l*.150,.2]);v[i]=o[0];v[i+1]=o[1];}
    else for(const l of[-1,1]){const i=l<0?9:11,U=v[2],k0=v[1][0]*U[0]+v[1][1]*U[1]+v[1][2]*U[2],L=uni(v[1].map((x,k)=>x-U[k]*k0)),h=[0,1,2].map(k=>p.r[k]+U[k]*26+L[k]*l*10.300),an=h.map((x,k)=>x+v[i][k]*15.500+v[i+1][k]*14.500),ob=[m[0]-3,m[1]+l*4.500*Math.abs(L[1]),m[2]+l*4.500*L[2]],g=an.map((x,k)=>x+(ob[k]-x)*w);const o=dob([0,0,0],g.map((x,k)=>x-h[k]),15.500,14.500,[-.4,l*.6,-.5]);v[i]=o[0];v[i+1]=o[1];}
    p={...p,v};}return p;}
/* hacia dónde va mirando alguien. f(n) da [ángulo que querría, cuánta certeza]: con poca certeza (pasitos, acomodarse) casi no manda, así nadie gira detrás de
   cada paso que da. Siempre se da vuelta por el lado corto, y como se sabe toda la jugada, el giro se reparte antes y después en vez de llegar tarde */
function rumbo(N,f,y0,s=8){
  const D=new Float64Array(N),C=new Float64Array(N),o=new Array(N);let y=y0;for(let n=0;n<N;n++){const[a,c]=f(n,y);D[n]=y+dan(a-y);C[n]=c;y+=(D[n]-y)*Math.min(.300,.140*c);o[n]=y;}
  const r=s*3,K=[];for(let i=-r;i<=r;i++)K.push(Math.exp(-i*i/(2*s*s)));
  let Y=o.map((b,n)=>{let a=0,w=0;for(let i=-r;i<=r;i++){const m=n+i;if(m<0||m>=N)continue;const k=K[i+r];a+=k*(C[m]*D[m]+.040*o[m]);w+=k*(C[m]+.040);}return a/w;});
  // nadie gira más rápido que una persona (unos 500 grados por segundo): si hace falta, empieza a girar antes
  for(let vu=0;vu<12;vu++){const m=new Float32Array(N);let algo=0;for(let n=1;n<N;n++)if(Math.abs(Y[n]-Y[n-1])>.150){algo=1;for(let i=-12;i<=11;i++)if(n+i>=0&&n+i<N)m[n+i]=Math.max(m[n+i],1-Math.abs(i+.500)/12.500);}
    if(!algo)break;Y=Y.map((y,n)=>{if(!m[n])return y;let a=0,w=0;for(let i=-9;i<=9;i++){const k=Math.exp(-i*i/32);a+=k*Y[cl(n+i,0,N-1)];w+=k;}return y+(a/w-y)*m[n];});}
  return Y;
}
function arma(j){
  const N=Math.ceil(j.dura*HZ)+1;
  const pos=(r,t)=>{if(t<=r[0][0])return r[0].slice(1,3);for(let i=0;i<r.length-1;i++)if(t<=r[i+1][0]){const a=r[Math.max(0,i-1)],b=r[i],c=r[i+1],d=r[Math.min(r.length-1,i+2)],h=c[0]-b[0],u=(t-b[0])/h,u2=u*u,u3=u2*u;return[1,2].map(k=>{const va=i===0?(c[k]-b[k])/h:(c[k]-a[k])/(c[0]-a[0]),vb=i+2>=r.length?0:(d[k]-b[k])/(d[0]-b[0]);return(2*u3-3*u2+1)*b[k]+(u3-2*u2+u)*h*va+(-2*u3+3*u2)*c[k]+(u3-u2)*h*vb;});}return r[r.length-1].slice(1,3);};
  const A=j.actores.map(a=>{
    const T=[],G=a.gestos||[],PG=G.filter(z=>z.k==='pega'),VG=G.find(z=>z.k==='vuela'),TG=G.find(z=>z.k==='tira');let[x,y]=pos(a.r,0),e=[0,0];
    for(let n=0;n<N;n++){const t=n/HZ,p0=pos(a.r,t),p1=pos(a.r,t+1/HZ);let vx=(p1[0]-p0[0])*HZ,vy=(p1[1]-p0[1])*HZ;
      T.push({x,y});
      for(const z of PG){const q=pat(z),w=wPat(z,t);if(z.yk==null&&t>=q.t0-.250)z.yk=Math.atan2(z.a[1]-y,z.a[0]-x);if(w>0){const i=(t-q.t0)*q.vel*q.c.fps,g=k=>{const r=cua(q.k,k).r;return[r[0],r[1]*(z.zur?-1:1)];},b0=g(i),b1=g(i+.500),k=S*q.vel*q.c.fps*2,f=(b1[0]-b0[0])*k,l=(b1[1]-b0[1])*k,c=Math.cos(z.yk),s=Math.sin(z.yk);vx=mz(vx,f*c-l*s,w);vy=mz(vy,f*s+l*c,w);}}
      const SG=G.find(z=>(z.k==='barre'||z.k==='cae')&&t>z.t-(z.k==='barre'?.420:0)&&t<z.t+(z.k==='barre'?BAR:CAE));
      if(TG&&t>TG.t+TG.v.de-.02){const d=t-TG.t,k=(TG.v.X(d+1/HZ)-TG.v.X(d))*HZ;vx=0;vy=-TG.s*k;}
      else if(SG){const d=t-SG.t;if(SG.yk==null){const v=Math.hypot(vx,vy);SG.yk=SG.a?Math.atan2(SG.a[1]-y,SG.a[0]-x):v>.500?Math.atan2(vy,vx):0;SG.v0=SG.k==='barre'?Math.max(4.500,Math.min(6.800,v)):Math.min(6,v);}const w=SG.k==='barre'?SG.v0*(1-su((d+.150)/.950)):SG.v0*(1-su(d/.850));vx=Math.cos(SG.yk)*w;vy=Math.sin(SG.yk)*w;}
      else if(VG&&t>VG.t-.300&&t<VG.t+1.600){const d=t-VG.t,w=su((d+.300)/.200),v=vlat(d)*(VG.fz||1),h=(VG.ya??Math.PI)+VG.s*Math.PI/2;vx=mz(vx,Math.cos(h)*v,w);vy=mz(vy,Math.sin(h)*v,w);}
      else if(PG.some(z=>z.pen)){if(t>PG[0].t){const w=wPat(PG[0],t);vx*=w;vy*=w;}}
      else{const en=PG.some(z=>wPat(z,t)>.500);if(!en){const u=PG.reduce((m,z)=>t>z.t?Math.min(m,mz(.500,1.600,su((t-z.t-.600)/1.200))):m,1.600),ex=(p0[0]-x)*2.200,ey=(p0[1]-y)*2.200,e=Math.hypot(ex,ey),k=e>u?u/e:1;vx+=ex*k;vy+=ey*k;}}
      T[n].vx=vx;T[n].vy=vy;x+=vx/HZ;y+=vy/HZ;}
    T[N-1].vx=T[N-2].vx;T[N-1].vy=T[N-2].vy;let v=Math.hypot(T[0].vx,T[0].vy);for(const q of T){const w=Math.hypot(q.vx,q.vy);v+=(w-v)*.160;q.v=v;}
    { // cuánto acelera, suavizado: para inclinarse en las curvas y al arrancar o frenar
      const s=[];for(let n=0;n<N;n++){const i=Math.max(0,n-7),k=Math.min(N-1,n+7),h=(k-i)/HZ||1;s.push([(T[k].vx-T[i].vx)/h,(T[k].vy-T[i].vy)/h]);}let ax=0,ay=0;{const v=n=>Math.hypot(T[n].vx,T[n].vy),o=n=>Math.atan2(T[n].vy,T[n].vx);let i=0;while(i<N-1&&v(i)<1)i++;rumbo(N,n=>[o(n),su((v(n)-.700)/1.300)],v(i)<1?a.ya0??0:o(i),9).forEach((h,n)=>T[n].hb=h);}T.forEach((q,n)=>{ax+=(s[n][0]-ax)*.150;ay+=(s[n][1]-ay)*.150;q.ax=ax;q.ay=ay;});}
    return{...a,T};});
  /* la pelota */
  const B=[];const pie=(i,z)=>{const q=A[i].T[Math.min(N-1,Math.round(z.t*HZ))],p=pPat(z,z.t),u=z.cab?frente(p):punta(p,z.zur?1:-1),c=Math.cos(z.yk),s=Math.sin(z.yk),f=u[0]*S+.200,l=u[1]*S;return[q.x+f*c-l*s,q.y+f*s+l*c,Math.max(0,u[2]*S-(z.cab?.200:.250))];};
  /* el paso de cada uno: se acomoda para llegar bien parado a la patada */
  for(const a of A){const PG=(a.gestos||[]).filter(z=>z.k==='pega'),D=[0];for(let n=1;n<N;n++)D.push(D[n-1]+a.T[n].v/HZ/largo(a.T[n].v));let c=a.f0||0;
    if(PG[0]){const q=pat(PG[0]),n=cl(Math.round(q.t0*HZ),0,N-1);c=fase(Math.max(1.500,a.T[n].v),pPat(PG[0],q.t0+.080))-D[n]-.02;}
    a.T.forEach((q,n)=>{const t=n/HZ;for(const z of PG)if(!z.ok&&wPat(z,t)>.980&&t>z.t){z.ok=1;const p=pat(z),m=cl(Math.round((p.t1-.200)*HZ),0,N-1);z.sal=[n,fase(Math.max(1.500,a.T[m].v),pPat(z,p.t1-.200))-D[m]];}const z=PG.filter(z=>z.sal&&n>=z.sal[0]).pop();q.f=D[n]+(z?z.sal[1]:c);});let l=0;for(const q of a.T){q.fl=l;l+=q.v/HZ/DL;}}
  const Z=s=>s.pie==null?null:A[s.pie].gestos.find(z=>z.k==='pega'&&Math.abs(z.t-s.t0)<.020);
  // el que le pega de primera se acomoda para estar justo donde llega la pelota
  j.pelota.forEach((s,i)=>{const b=j.pelota[i-1];if(s.pie==null)return;const z=Z(s);if(b&&b.lleva==null&&b.a){const m=pie(s.pie,z);let ex=b.a[0]-m[0],ey=b.a[1]-m[1];const d=Math.hypot(ex,ey),k=z.pen?1:Math.min(1,1.800/(d||1));ex*=k;ey*=k;A[s.pie].T.forEach((q,n)=>{const t=n/HZ-s.t0,w=z.pen?1:t<0?su(1+t/1.100):su(1-t/1.300);q.x+=ex*w;q.y+=ey*w;});}s.de=pie(s.pie,z);});
  // último control: nadie atraviesa a nadie; se corre el que no está con la pelota (lo de antes de congelarse no se toca)
  if(j.aparta!=null){const n0=Math.round(j.aparta*HZ),cal=(i,t)=>{if(A[i].arq)return 3;for(const s of j.pelota){if(s.lleva===i&&t>s.t0-.200&&t<s.t1+.100)return 2;if(s.pie===i&&t>s.t0-1&&t<s.t0+.250)return 2;}for(const z of A[i].gestos||[])if((z.k==='barre'||z.k==='cae')&&t>z.t-.400&&t<z.t+2.500)return 2;return 0;},ju=(a,b,t)=>[a,b].every(i=>A[i].gestos?.some(z=>z.k==='barre'||z.k==='cae')||j.pelota.some(s=>s.lleva===i&&Math.abs(t-s.t1)<1));
    for(let vu=0;vu<14;vu++){let m=null;for(let n=n0+14;n<N;n+=5)for(let a=0;a<A.length;a++)for(let b=a+1;b<A.length;b++){const p=A[a].T[n],q=A[b].T[n],dx=q.x-p.x,dy=q.y-p.y;if(Math.abs(dx)>.900||Math.abs(dy)>.900)continue;const t=n/HZ,mi=ju(a,b,t)?.600:.850,d=Math.hypot(dx,dy);if(d<mi-.060&&(!m||mi-d>m.f)){const ca=cal(a,t),cb=cal(b,t);if(ca===cb&&ca)continue;m={f:mi-d,a,b,n,d,dx,dy,ca,cb};}}
      if(!m)break;const{a,b,n}=m,p=A[a].T[n],q=A[b].T[n],wx=q.vx-p.vx,wy=q.vy-p.vy,vw=Math.hypot(wx,wy);let u=m.d>.150?[m.dx/m.d,m.dy/m.d]:null;if(!u||vw>1.500){const k=vw>.300?[-wy/vw,wx/vw]:[0,1],s=m.dx*k[0]+m.dy*k[1]>=0?1:-1;u=[k[0]*s,k[1]*s];}
      const an=vw>1.500?.420:.800,mu=(i,s)=>A[i].T.forEach((z,k)=>{const e=(k-n)/HZ/an,g=Math.exp(-e*e)*cl((k-n0)/HZ/.450);if(g>.005){z.x+=u[0]*s*m.f*1.080*g;z.y+=u[1]*s*m.f*1.080*g;}});if(m.ca>m.cb)mu(b,1);else if(m.cb>m.ca)mu(a,-1);else{mu(a,-.500);mu(b,.500);}}}
  // llevándola: cada toque la adelanta un poco y el que corre la alcanza; nunca se para ni vuelve
  const lle=(i,n)=>{n=cl(n,0,N-1);const q=A[i].T[n],h=q.hb,k=fr(q.f+.080),to=.850+.300*largo(q.v)*cl(q.v/3)*k*(1-k);return[q.x+Math.cos(h)*to+Math.sin(h)*.150,q.y+Math.sin(h)*to-Math.cos(h)*.150,0];};
  const PZ=j.pelota;PZ.forEach((s,i)=>{const q=PZ[i+1];if(s.lleva==null&&q&&q.pie!=null)s.a=pie(q.pie,Z(q));else if(s.lleva==null&&q&&q.lleva!=null){const n=Math.round(q.t0*HZ);s.a=A[q.lleva].arq?s.a:lle(q.lleva,n);if(!A[q.lleva].arq)(A[q.lleva].toca??=[]).push({t:q.t0,que:'pie',p:s.a});q.de=null;}if(s.lleva==null&&s.pie==null&&!s.de)s.de=!i?s.a:PZ[i-1].a||lle(PZ[i-1].lleva,Math.round(s.t0*HZ));});
  const her=(p0,v0,p1,v1,T,u)=>{const u2=u*u,u3=u2*u;return[0,1].map(k=>(2*u3-3*u2+1)*p0[k]+(u3-2*u2+u)*T*v0[k]+(3*u2-2*u3)*p1[k]+(u3-u2)*T*v1[k]).concat(0);};
  let M=[[1,0,0],[0,1,0],[0,0,1]],w=[0,0,0];
  for(let n=0;n<N;n++){const t=n/HZ;let b=null,sg=null;for(const s of PZ)if(t>=s.t0||!b){if(t<s.t0)break;sg=s;const u=cl((t-s.t0)/(s.t1-s.t0));
      if(s.lleva!=null){b=lle(s.lleva,n);const z=A[s.lleva].gestos?.filter(z=>z.k==='pega').find(z=>Math.abs(z.t-s.t1)<.020),TT=Math.min(.700,s.t1-s.t0);
        // el último toque antes de pegarle: la pelota rueda sola hasta el lugar justo
        if(z&&s.t1-t<TT){const m=pie(s.lleva,z),a=Math.round((s.t1-TT)*HZ),p0=lle(s.lleva,a),p1=lle(s.lleva,a+3),v0=[(p1[0]-p0[0])*20,(p1[1]-p0[1])*20],d=Math.hypot(m[0]-p0[0],m[1]-p0[1]),e=[(m[0]-p0[0])/(d||1),(m[1]-p0[1])/(d||1)],v=Math.min(Math.hypot(...v0),d/TT*1.900);b=her(p0,e.map(x=>x*v),m,e.map(x=>x*Math.min(1.200,d/TT)),TT,1-(s.t1-t)/TT);}}
      else{ // va sola: por el piso frena de a poco; por el aire casi no frena y cae con la gravedad
        const e=s.fr?1-(1-u)**s.fr:u*(1+(s.alto?.080:.260)*(1-u)),c=s.cur||[0,0],k=4*e*(1-e),z0=s.de[2]||0,z1=s.a[2]||0;b=[mz(s.de[0],s.a[0],e)+c[0]*k,mz(s.de[1],s.a[1],e)+c[1]*k,Math.max(0,s.cae?z0+(z1-z0)*u*u:mz(z0,z1,u)+(s.alto||0)*4*u*(1-u))];}}
    // el giro se va acumulando: por el piso rueda para donde va; por el aire gira más lento, para atrás o de costado si va con efecto
    const a=n?B[n-1]:{x:b[0],y:b[1]},vx=(b[0]-a.x)*HZ,vy=(b[1]-a.y)*HZ,v=Math.hypot(vx,vy)||1e-6,aire=b[2]>.120&&sg&&sg.lleva==null,W=sg?.cur?[0,0,-Math.sign(sg.cur[1]*(sg.a[0]-sg.de[0])||1)*9]:aire?[vy/v*7,-vx/v*7,0]:[-vy/v*15*Math.tanh(v/.230/15),vx/v*15*Math.tanh(v/.230/15),0];
    w=w.map((x,i)=>x+(W[i]-x)*.250);const g=Math.hypot(...w)/HZ;if(g>1e-5){const u=uni(w),c=Math.cos(g),q=Math.sin(g);M=M.map(m=>{const d=u[0]*m[0]+u[1]*m[1]+u[2]*m[2],x=[u[1]*m[2]-u[2]*m[1],u[2]*m[0]-u[0]*m[2],u[0]*m[1]-u[1]*m[0]];return m.map((k,i)=>k*c+x[i]*q+u[i]*d*(1-c));});}
    B.push({x:b[0],y:b[1],z:b[2],v,M});}
  /* hacia dónde mira: al correr, hacia donde va; quieto o marcando, a la pelota. Gira de a poco */
  for(const a of A){const v0=a.T[0];if(!a.arq&&!a.marca&&v0.v>1.800)a.ya0=Math.atan2(v0.vy,v0.vx);const ya0=a.ya0;const ll=a.arq?[]:PZ.filter(s=>s.lleva!=null&&A[s.lleva]===a);
    // para mirar la pelota alcanza con que quede a la vista: el cuerpo gira lo justo y el resto lo hace la cabeza
    const vista=(al,y)=>{const d=dan(al-y);return y+Math.sign(d)*Math.max(0,Math.abs(d)-.900);};
    rumbo(N,(n,y)=>{const q=a.T[n],b=B[n],t=n/HZ,v=Math.hypot(q.vx,q.vy)*.5+q.v*.5,al=Math.atan2(b.y-q.y,b.x-q.x),cb=.010+.300*su((Math.hypot(b.y-q.y,b.x-q.x)-1.500)/4.500), // si le pasa pegada no la sigue con todo el cuerpo
      vd=Math.atan2(q.vy,q.vx);
      // los gestos mandan sobre todo lo demás
      for(const z of a.gestos||[]){if(z.k==='pega'){const p=pat(z);if(t>p.t0-.100&&t<p.t1-.250)return[z.yk,25];}if(z.k==='vuela'&&t>z.t-.350&&t<z.t+1.900)return[z.ya??Math.PI,25];if(z.k==='tira'&&t>z.t+z.v.de-.300)return[Math.PI,25];if((z.k==='barre'||z.k==='cae')&&z.yk!=null&&t>z.t-.350&&t<z.t+(z.k==='barre'?BAR:CAE))return[z.yk,25];}
      if((a.gestos||[]).some(z=>(z.k==='festeja'||z.k==='lamenta')&&t>z.t)&&v<2.200)return[y,0];
      for(const m of a.mira||[])if(t>=m[0]&&t<m[1])return[Math.atan2(m[3]-q.y,m[2]-q.x),1.500];
      if(a.arq){const k=PZ.find(s=>s.lleva!=null&&A[s.lleva]===a);return k&&t>=k.t0-.050?[y,0]:[al,1];}
      if(ll.some(s=>t>s.t0-.150&&t<s.t1))return[q.hb,2];
      const en=(a.marca||[]).some(m=>t>=m[0]&&t<m[1]);
      // el que marca corre mirando de reojo la pelota; los demás miran para donde corren y, si están casi parados, a la pelota
      const c=su((v-1.500)/1.200);if(en){const d=dan(al-vd),o=vd+Math.sign(d)*Math.min(Math.abs(d),mz(1.500,.350,su((v-1.800)/2.200)))*(1-su((Math.abs(d)-1.900)/.900));return c>.350?[o,c]:[vista(al,y),cb];}
      return c>.300?[vd,c]:[vista(al,y),cb*(1-c)];
    },ya0).forEach((y,n)=>a.T[n].ya=y);}
  for(const s of PZ)if(s.lleva!=null&&A[s.lleva].arq){const a=A[s.lleva],n0=Math.round(s.t0*HZ),p0=B[Math.max(0,n0-1)],h0=[p0.x,p0.y,p0.z];(a.agarra??=[]).push([s.t0,s.t1]);if(!(a.toca||[]).some(z=>z.que==='manos'&&Math.abs(z.t-s.t0)<.300))(a.toca??=[]).push({t:s.t0,que:'manos',p:h0,an:.300,de:.350});
    for(let n=n0;n<=Math.min(N-1,Math.round(s.t1*HZ));n++){const q=a.T[n],p=cuerpoDe(a,q,n/HZ),d=mano(p,-1),e=mano(p,1),c=Math.cos(q.ya),v=Math.sin(q.ya),m=[0,1,2].map(k=>(d[k]+e[k])/2),w=su((n-n0)/14),X=[q.x+(m[0]*c-m[1]*v)*S,q.y+(m[0]*v+m[1]*c)*S,Math.max(0,m[2]*S-.200)];B[n]={...B[n],x:Math.min(j.gol==null?-.140:9,mz(h0[0],X[0],w)),y:mz(h0[1],X[1],w),z:mz(h0[2],X[2],w),v:0,M:p0.M,mano:1};}}
  /* el pie apoyado queda clavado en el pasto: se busca cada apoyo, se elige un punto fijo y se guarda cuánto hay que correr el pie en cada cuadro */
  for(const a of A){const Q=a.T.map((q,n)=>{const{p}=pose(a,q,n/HZ),c=Math.cos(q.ya),s=Math.sin(q.ya);return[-1,1].map(l=>{const u=punta(p,l);return[q.x+(u[0]*c-u[1]*s)*S,q.y+(u[0]*s+u[1]*c)*S,u[2]];});});
    [0,1].forEach(l=>{const X=new Array(N).fill(null),ap=n=>{if(n<1||n>=N-1)return false;const b=Q[n-1][l],c=Q[n+1][l];return Q[n][l][2]<9.500&&Q[n][l][2]<Q[n][1-l][2]+5&&Math.hypot(c[0]-b[0],c[1]-b[1])*HZ/2<.600+.420*a.T[n].v;};
      for(let n=0;n<N;){if(!ap(n)){n++;continue;}let m=n;while(m<N&&ap(m))m++;if(m-n>2){let x=0,y=0;const lg=m-n;if(lg<70){for(let i=n;i<m;i++){x+=Q[i][l][0]/lg;y+=Q[i][l][1]/lg;}for(let i=n;i<m;i++)X[i]=[x-Q[i][l][0],y-Q[i][l][1]];}}n=m;}
      const Y=X.map(v=>v||[0,0]);for(let k=0;k<3;k++){const Z=Y.map(v=>v.slice());for(let n=1;n<N-1;n++)for(const q of[0,1])Y[n][q]=X[n]&&X[n-1]&&X[n+1]?Z[n][q]:(Z[n-1][q]+Z[n][q]*2+Z[n+1][q])/4;}
      a.T.forEach((q,n)=>{(q.pi??=[])[l]=Y[n];});});}
  return hornea({...j,A,B,N});
}
const dob=(a,b,l1,l2,po)=>{let v=b.map((x,i)=>x-a[i]),d=Math.hypot(...v)||1e-6;const mx=(l1+l2)*.998;if(d>mx){v=v.map(x=>x*mx/d);d=mx;}const u=v.map(x=>x/d),t=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-t*t)),k=po[0]*u[0]+po[1]*u[1]+po[2]*u[2],w=uni(po.map((x,i)=>x-u[i]*k)),r=u.map((x,i)=>x*t+w[i]*h);return[uni(r),uni(v.map((x,i)=>x-r[i]))];};
function clava(p,q){const c=Math.cos(q.ya),s=Math.sin(q.ya),v=p.v.slice();[0,1].forEach(l=>{const[dx,dy]=q.pi[l];if(Math.abs(dx)+Math.abs(dy)<.002)return;const i=l?6:3,f=(dx*c+dy*s)/S,g=(-dx*s+dy*c)/S,a=[0,0,0],m=v[i].map((x,k)=>x*23+v[i+1][k]*22+(k===0?f:k===1?g:0));const po=v[i].map((x,k)=>x-v[i+1][k]);po[0]+=.150;[v[i],v[i+1]]=dob(a,m,23,22,po);});return{...p,v};}
// ningún pie se hunde en el pasto: el que quedaría abajo se levanta doblando la rodilla
function suelo(p){if(p.v[2][2]<.500||p.sue)return p;const v=p.v;let o=null;for(const l of[-1,1]){const i=l<0?3:6,F=v[i+2],h=p.r[2]+v[0][2]*l*4.700-1.500,t=h+v[i][2]*23+v[i+1][2]*22,d=-Math.sqrt(Math.max(0,1-F[2]*F[2])),s=Math.min(t+d*3.500,t+F[2]*8.600+d*2.500-1.700);if(s<-.200){o??=v.slice();const m=[0,1,2].map(k=>v[i][k]*23+v[i+1][k]*22-(k===2?s:0)),k=v[i].map((x,q)=>x-v[i+1][q]);k[0]+=.300;[o[i],o[i+1]]=dob([0,0,0],m,23,22,k);}}return o?{...p,v:o}:p;}
const cuerpoDe=(a,q,t)=>{const p=pose(a,q,t).p;return suelo(alcanza(q.pi&&!p.sue?clava(p,q):p,q,a,t));};
/* deja listas todas las poses de una jugada y alisa los saltos: ningún brazo ni pierna gira más rápido que los de una persona */
function hornea(J){for(const a of J.A){const V=a.V=a.T.map((q,n)=>cuerpoDe(a,q,n/HZ)),N=V.length,an=(u,w)=>Math.acos(cl(u[0]*w[0]+u[1]*w[1]+u[2]*w[2],-1,1))*HZ/rad;
    for(let h=0;h<13;h++){const X=V.map(p=>p.v[h]),tope=h<3?700:h===4||h===7?1900:1500;for(let vu=0;vu<4;vu++){let algo=0;const m=new Float32Array(N);for(let n=1;n<N;n++)if(an(X[n],X[n-1])>tope){algo=1;for(let i=-7;i<=6;i++){const k=n+i;if(k>0&&k<N-1)m[k]=Math.max(m[k],1-Math.abs(i+.500)/7.500);}}if(!algo)break;const Y=X.slice();for(let n=1;n<N-1;n++)if(m[n]>0){const s=[0,0,0];for(let i=-4;i<=4;i++){const x=Y[cl(n+i,0,N-1)],w=Math.exp(-i*i/8);for(let k=0;k<3;k++)s[k]+=x[k]*w;}const u=uni(s);X[n]=uni(Y[n].map((x,k)=>x+(u[k]-x)*m[n]));}}
      V.forEach((p,n)=>{if(p.v[h]!==X[n]){V[n]={...p,v:p.v.slice()};V[n].v[h]=X[n];}});}
    V.forEach((p,n)=>V[n]=suelo(p));
    // la cadera sube y baja sin golpes
    for(let n=2;n<N-2;n++)if(Math.abs(V[n].r[2]-V[n-1].r[2])>3.200){for(let i=-3;i<=3;i++){const k=cl(n+i,1,N-2);V[k]={...V[k],r:[V[k].r[0],V[k].r[1],(V[k-1].r[2]+V[k].r[2]*2+V[k+1].r[2])/4]};}}}
  return J;}
function pose(a,q,t){
  let p=paso(q.v,q.f),al=0;const h=dan(Math.atan2(q.vy,q.vx)-q.ya),co=a.arq?1:su((Math.abs(Math.sin(h))-.550)/.350)*su((q.v-.500)/.8);
  {const at=a.arq?0:su((-Math.cos(h)-.350)/.350);if(at>0)p=mzV(p,paso(q.v,-q.f),at);}
  if(co>0){const L=cua('lado',q.fl,1),iz=(Math.sin(h)>0)!==(CAP.lado.sg>0);p=mzV(p,iz?esp(L):L,co*(a.arq?1:.800));}
  const re=a.arq?mzV(aV('ataja'),piso({...cua('lado',.25,1),r:[0,0,0]}),.25+.12*Math.sin(t*7+(a.f0||0)*6)):quieto(t+(a.f0||0)*9);
  p=mzV(re,p,su((q.v-.150)/(a.arq?1.100:1)));
  {const c=Math.cos(q.ya),s=Math.sin(q.ya),k=a.arq?.4:1;p=inclina(p,cl((q.ay*c-q.ax*s)/9.800*.550,-.260,.260)*k,cl((q.ax*c+q.ay*s)/9.800*.340,-.200,.180)*k);}
  for(const[t0,t1]of a.agarra||[])if(t>t0-.050&&t<t1+.200){const w=su((t-t0-.120)/.300)*(1-su((t-t1)/.200)),k=su((t-t0-.250)/.550)*(1-su((q.v-.600)/.8));p=mzV(brazos(p,'agarra',w),{...aV('agarra')},k*w);}
  for(const z of a.gestos||[]){const d=t-z.t;
    if(z.k==='pega'){const w=wPat(z,t);if(w>0){const g=pPat(z,t);p=mzV(p,{...g,r:[0,0,g.r[2]],cab:z.cab?-6:14},w*(z.su??1));}}
    if(z.k==='vuela'&&d>-.360)p=mzV(p,(k=>({...k,r:[0,0,k.r[2]+(d>.060&&d<.480?Math.sin((d-.060)/.420*Math.PI)*11*(z.alto??1):0)]}))(vuela(d,z.s)),su((d+.360)/.120)*(1-su((d-1.350)/.750)));
    if(z.k==='tira'&&d>z.v.de){const g=z.v.P(d),m=z.s>0?g:esp(g);p=mzV(p,m,su((d-z.v.de)/.220));if(d>z.v.de+.220)p={...p,sue:1};}
    if(z.k==='barre'&&d>-.420&&d<BAR+.200)p=mzV(p,barre(d),su((d+.420)/.160)*(1-su((d-BAR+.200)/.400)));
    if(z.k==='cae'&&d>0&&d<CAE+.200)p=mzV(p,caePo(d),su(d/.160)*(1-su((d-CAE+.200)/.400)));
    if(z.k==='salta'&&d>-.500&&d<.500){const c=CAP.salto,g=cua('salto',(d+.500)*30);p=mzV(p,{...g,r:[0,0,g.r[2]]},su((d+.500)/.150)*(1-su((d-.300)/.200)));}
    if(z.k==='festeja'&&d>0)p=brazos(brazos(p,'llega',su(d/.300)),'festeja',su((d-.180)/.400)*(.880+.120*Math.sin(t*9+(a.f0||0)*5)));
    if(z.k==='lamenta'&&d>0)p=brazos(p,'lamenta',su(d/.450)*(1-su((q.v-2)/1.500)));}
  // la agarró en el aire: los brazos siguen con la pelota aunque el cuerpo todavía esté bajando
  if(a.arq&&(a.gestos||[]).some(z=>z.k==='salta'))for(const[t0,t1]of a.agarra||[])if(t>t0-.050&&t<t1)p=brazos(p,'agarra',su((t-t0-.060)/.420));
  return{p,al};
}
// cuando va muy fuerte, una estela corta y suave para que el ojo la siga
const estela=(P,J,n,c)=>{const v=J.B[n].v,k=cl((v-11)/10);if(k<=0||n<5)return'';const R=x=>Math.round(x*10)/10,q=[0,1,2,3,4,5].map(i=>{const b=i?J.B[n-i]:c;return P(b.x,b.y,b.z+.170);}),L=[],D=[];q.forEach((p,i)=>{const a=q[Math.max(0,i-1)],b=q[Math.min(5,i+1)],h=Math.hypot(b[0]-a[0],b[1]-a[1])||1,w=p[2]*.190*(1-i/5);L.push([p[0]-(b[1]-a[1])/h*w,p[1]+(b[0]-a[0])/h*w]);D.unshift([p[0]+(b[1]-a[1])/h*w,p[1]-(b[0]-a[0])/h*w]);});return`<path d="M${L.concat(D).map(p=>R(p[0])+' '+R(p[1])).join('L')}Z" fill="#fff" opacity="${Math.round(k*22)/100}"/>`;};
/* un cuadro: devuelve el svg de los futbolistas y la pelota, de lejos a cerca */
function cuadro(J,P,t,vi){
  const x=cl(t,0,J.dura)*HZ,n=Math.min(J.N-2,Math.floor(x)),u=x-n,m=(a,b,k)=>mz(a[k],b[k],u),b0=J.B[n],b1=J.B[n+1],b={x:m(b0,b1,'x'),y:m(b0,b1,'y'),z:m(b0,b1,'z')};
  const L=J.A.filter(a=>{if(!vi)return 1;const q=a.T[n],p=P(q.x,q.y);return p[0]>vi[0]&&p[0]<vi[2]&&p[1]>vi[1]&&p[1]<vi[3];}).map(a=>{const q0=a.T[n],q1=a.T[n+1],q={};for(const k of['x','y','v','f','fl','vx','vy','ax','ay'])q[k]=m(q0,q1,k);if(Math.abs(q1.f-q0.f)>.200)q.f=q0.f;q.ya=q0.ya+dan(q1.ya-q0.ya)*u;q.pi=[0,1].map(l=>[0,1].map(k=>mz(q0.pi[l][k],q1.pi[l][k],u)));let{p,al}=pose(a,q,t);p=alcanza(clava(p,q),q,a,t);return{e:P(q.x,q.y)[2],h:()=>mj3d.pone(P,{...a.base,x:q.x,y:q.y,ya:q.ya/rad,m:null,mi:[b.x,b.y],po:p,al})};});
  const s0=P(b.x,b.y),pe=estela(P,J,n,b)+mj3d.pelota(P,b.x,b.y,b.z,1,(u<.5?b0:b1).M);
  const den=b.x>.12&&b.y>-3.700; // adentro del arco (o detrás, del lado de allá)
 if(!den)L.push({e:s0[2],h:()=>pe});
  return{gente:L.sort((a,c)=>a.e-c.e).map(l=>l.h()).join(''),red:den?pe:'',b};
}
/* lo mismo, pero para pintar en el lienzo: la lista de futbolistas (de lejos a cerca), la pelota y su estela */
function escena(J,P,t,vi){
  const x=cl(t,0,J.dura)*HZ,n=Math.min(J.N-2,Math.floor(x)),u=x-n,b0=J.B[n],b1=J.B[n+1],b={x:mz(b0.x,b1.x,u),y:mz(b0.y,b1.y,u),z:mz(b0.z,b1.z,u),M:(u<.5?b0:b1).M,v:mz(b0.v,b1.v,u)},L=[];if(J.de){const w=1-su((t-J.de.t)/.300);if(w>0){const k=Math.round(J.de.t*HZ),z=J.de.J.B[Math.min(J.de.J.N-1,k)],r0=J.B[k];b.x+=(z.x-r0.x)*w;b.y+=(z.y-r0.y)*w;b.z=Math.max(0,b.z+(z.z-r0.z)*w);}}
  for(const a of J.A){const q0=a.T[n],p0=P(q0.x,q0.y);if(vi&&(p0[0]<vi[0]||p0[0]>vi[2]||p0[1]<vi[1]||p0[1]>vi[3]))continue;const q1=a.T[n+1];
    let X=mz(q0.x,q1.x,u),Y=mz(q0.y,q1.y,u),ya=q0.ya+dan(q1.ya-q0.ya)*u,po=u<.020?a.V[n]:mzV(a.V[n],a.V[n+1],u);
    // al seguir después de elegir: de la pose congelada a la que toca, sin salto
    if(J.de){const w=1-su((t-J.de.t)/.380);if(w>0){const D=J.de.J,z=D.A[J.A.indexOf(a)],k=Math.min(D.N-1,n),k0=Math.min(D.N-1,Math.round(J.de.t*HZ)),r0=a.T[Math.round(J.de.t*HZ)];X+=(z.T[k0].x-r0.x)*w;Y+=(z.T[k0].y-r0.y)*w;ya+=dan(z.T[k].ya-ya)*w;if(w>.020)po=mzV(po,z.V[k],w);}}
    L.push({...a.base,id:J.A.indexOf(a),or:a.O&&a.O[Math.min(a.O.length-1,Math.floor(n/3))],e:p0[2],x:X,y:Y,ya:ya/rad,mi:[b.x,b.y],po,yo:a.yo});}
  L.sort((a,c)=>a.e-c.e);let es=null;const k=cl((b.v-11)/10);if(k>0&&n>5&&!b0.mano){es={k,p:[]};for(let i=0;i<6;i++){const c=i?J.B[n+1-i]:b;es.p.push(P(c.x,c.y,c.z+.200));}}
  return{L,b,eb:P(b.x,b.y)[2],es,den:b.x>.120&&b.y>-3.700};
}
window.mjMueve={escena,cuerpoDe,clava,pose,punta,arma,cuadro,paso,su,cl,CAP};
})()
;
/* La volada del golero. No hay grabaciones libres de esto: está armada con las fases y los tiempos medidos en goleros de verdad
   (Ibrahim y otros 2019 y 2020, Frontiers in Sports and Active Living; sensores inerciales, Sensors 2022, 22, 7519): paso al costado, carga, empuja la pierna de atrás,
   después la de adelante, despega en diagonal, llega a la pelota estirado, cae de costado con las piernas en alto y resbala.
   Se dan los lugares de la cadera, los pies y las manos en cada momento; las rodillas y los codos salen solos. Todo hacia la izquierda del golero; la otra es en espejo.
   mjVolada({D,Z,queda}) -> {de,X(d),P(d)}. D: metros al costado; Z: altura; queda: 1 si se la queda, 2 si la saca, 0 si no llega. d=0 es cuando las manos llegan a la pelota */
window.mjVolada=(()=>{
const{S,uni}=mj3d,rad=Math.PI/180,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mz=(a,b,t)=>a+(b-a)*t;
const mas=(a,...r)=>{const o=a.slice();for(const[v,k]of r)for(let i=0;i<3;i++)o[i]+=v[i]*k;return o;},cru=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
// curva que pasa por todos los puntos sin pasarse nunca (así un pie apoyado queda quieto)
function curva(T,Y){const n=T.length,h=[],m=[],g=[];for(let i=0;i<n-1;i++){h.push(T[i+1]-T[i]);m.push((Y[i+1]-Y[i])/h[i]);}g.push(0);for(let i=1;i<n-1;i++){if(m[i-1]*m[i]<=0)g.push(0);else{const a=2*h[i]+h[i-1],b=h[i]+2*h[i-1];g.push((a+b)/(a/m[i-1]+b/m[i]));}}g.push(0);
  return t=>{if(t<=T[0])return Y[0];if(t>=T[n-1])return Y[n-1];let i=0;while(t>T[i+1])i++;const u=(t-T[i])/h[i],v=u*u,w=v*u;return(2*w-3*v+1)*Y[i]+(w-2*v+u)*h[i]*g[i]+(3*v-2*w)*Y[i+1]+(w-v)*h[i]*g[i+1];};}
// dos huesos que llegan de a hasta b doblando hacia po
const dob=(a,b,l1,l2,po)=>{let v=b.map((x,i)=>x-a[i]),d=Math.hypot(...v)||1e-6;const mx=(l1+l2)*.995;if(d>mx){v=v.map(x=>x*mx/d);d=mx;}const u=v.map(x=>x/d),t=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-t*t)),k=po[0]*u[0]+po[1]*u[1]+po[2]*u[2],w=uni(po.map((x,i)=>x-u[i]*k)),r=u.map((x,i)=>x*t+w[i]*h);return[uni(r),uni(v.map((x,i)=>x-r[i]))];};
const marco=(a,f,r)=>{const A=a*rad,B=f*rad,Q=r*rad,U=[Math.sin(B),Math.cos(B)*Math.sin(A),Math.cos(B)*Math.cos(A)],L0=[0,Math.cos(A),-Math.sin(A)],F0=cru(L0,U);return{U,L:uni(mas([0,0,0],[L0,Math.cos(Q)],[F0,-Math.sin(Q)])),F:uni(mas([0,0,0],[F0,Math.cos(Q)],[L0,Math.sin(Q)]))};};
return function({D=2.300,Z=.600,queda=0}){
  const u=(Z+.200)/S,l=Math.max(34,D/S),k=cl((u-16)/64),Hc=mz(15,44,k),ac=Math.acos(cl((u-Hc)/58,-.080,.980))/rad,Xc=Math.max(16,l-58*Math.sin(ac*rad)),Xd=Xc-mz(7,9,k),cae=.140+.200*k,B=[7,l,u];
  const xi=Math.max(11,Xd-27),T=[-.950,-.640,-.480,-.310,-.130,0,cae,cae+.300,cae+.750];
  const x=[0,-1.500,Math.min(xi*.550,Xd*.220),Xd*.560,Xd,Xc,Xc+8+8*k,Xc+15+8*k,Xc+16+8*k],h=[41,37.500,34,33.500,mz(27,42,k),Hc,11.500,10,10],
    a=[0,-3,10,31,mz(66,46,k),ac,91,91,88],f=[27,32,30,24,13,5,0,0,2],r=[0,0,3,9,16,20,24,30,22];
  const M=T.map((_,i)=>({...marco(a[i],f[i],r[i]),H:[0,x[i],h[i]]})),de=(i,U,L,F)=>mas(M[i].H,[M[i].U,U],[M[i].L,L],[M[i].F,F]),pl=(q,y,z=3.500)=>[q,y,z],pis=(p,z)=>[p[0],p[1],Math.max(z,p[2])];
  // el pie de atrás (el derecho): queda clavado hasta que termina de empujar, y después acompaña doblado y por arriba
  const PC=[pl(0,-13),pl(0,-13),pl(0,-13),pl(-1,-12.500,4.500),de(4,-37,-14,-14),de(5,-36,-15,-17),de(6,-37,-23,-7),de(7,-38,-12,1),pis(de(8,-34,-1,9),4)];
  // el de adelante: da el paso, recibe el peso y es el último en despegar
  const PI=[pl(0,13),pl(3,14,7.500),pl(5,xi),pl(5,xi),pl(3.500,xi+.5,4.500),de(5,-44.500,0,-3),de(6,-39,-7,-9),pis(de(7,-37,-1,-3),4.500),pis(de(8,-33,1,5),4)];
  const mn=(i,U,L,F,s)=>de(i,U,L*s,F),lej=(i,s)=>pis(mas(de(i,57,0,4),[M[i].L,4.500*s]),3.500),aca=(i,s)=>pis(mas(de(i,34,0,13),[M[i].L,4.800*s]),4);
  const MA=s=>{const b=mas(B,[M[5].L,4.700*s]),q=queda===1;return[mn(0,17,23,17,s),mn(1,9,25,14,s),mn(2,7,22,15,s),mas(mn(3,25,11,24,s),[[0,1,0],6]),mas(mn(4,51,5.500,11,s),[[0,1,0],1]),b,q?mas(de(6,46,0,9),[M[6].L,4.700*s]):lej(6,s),q?aca(7,s):lej(7,s),q?aca(8,s):pis(mas(de(8,54,0,5),[M[8].L,5.500*s]),3.500)];};
  const cv=L=>[0,1,2].map(q=>curva(T,L.map(p=>p[q]))),c={x:curva(T,x),h:curva(T,h),a:curva(T,a),f:curva(T,f),r:curva(T,r),pc:cv(PC),pi:cv(PI),md:cv(MA(-1)),mi:cv(MA(1))},en=(q,d)=>q.map(g=>g(d));
  function P(d){
    const X=c.x(d),H=c.h(d),{U,L,F}=marco(c.a(d),c.f(d),c.r(d)),C=marco(c.a(d)*.930,c.f(d)*.300,c.r(d)*.700).L,hip=[0,X,H],v=[C,L,U],vu=cl((d+.330)/.300);
    [[-1,c.pc],[1,c.pi]].forEach(([s,q],n)=>{const j=mas(hip,[C,s*4.700],[[0,0,1],-1.500]),p=en(q,d),ro=mas(F,[C,s*.550*(1-vu)],[[0,0,1],.150*vu]),[m,t]=dob(j,p,23,22,ro);
      // el pie: apoyado, plano y apuntando adelante; en el aire, en punta siguiendo la pierna
      const ap=cl((7.500-p[2])/4)*(d<.050?1:0),pu=uni(mas(t,[F,.350])),pf=uni([.930,s*.360,0]);v.push(m,t,uni(pu.map((z,i)=>mz(z,pf[i],ap))));});
    [[-1,c.md],[1,c.mi]].forEach(([s,q])=>{const j=mas(hip,[U,26],[uni(mas(L,[U,-(L[0]*U[0]+L[1]*U[1]+L[2]*U[2])])),s*10.300]);v.push(...dob(j,en(q,d),15.500,14.500,mas([0,0,0],[F,-.300],[L,s*.900],[U,-.500])));});
    return{v,r:[0,0,H],cab:mz(4,-12,vu),son:0,sue:1};}
  return{de:T[0],X:d=>c.x(d)*S,P,fin:T[8]};
};
})()
;
/* Mi jugador: el dibujo en lienzo (canvas), para que las jugadas vayan fluidas en el celular.
   El esqueleto y la cámara P son los de mj_fig3d.js; el dibujo copia el estilo de los personajes del juego.
   mj2d.futbolista(ctx,P,j) · mj2d.sombra(ctx,P,j) · mj2d.pelota(ctx,P,b) · mj2d.campo(texto svg de la cancha) */
(()=>{
const{aV,S,uni,GAJ}=mj3d,rad=Math.PI/180,PI=Math.PI,TAU=2*PI;
const mas=(a,b,t)=>[a[0]+b[0]*t,a[1]+b[1]*t,a[2]+b[2]*t],me=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t],pun=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cru=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],cl=(v,a=0,b=1)=>v<a?a:v>b?b:v;
/* --- las formas, escritas en el lienzo --- */
const cas=l=>{l.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const h=[];const x=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);for(const c of l){while(h.length>1&&x(h[h.length-2],h[h.length-1],c)<=0)h.pop();h.push(c);}const n=h.length+1;for(let i=l.length-2;i>=0;i--){const c=l[i];while(h.length>=n&&x(h[h.length-2],h[h.length-1],c)<=0)h.pop();h.push(c);}h.pop();return h.reverse();};
let BO=0;
const sua=(g,l)=>{const n=l.length;if(n<3)return;if(BO)l=l.map((q,i)=>{const p=l[(i+n-1)%n],r=l[(i+1)%n],x=r[0]-p[0],y=r[1]-p[1],k=BO/(Math.hypot(x,y)||1);return[q[0]-y*k,q[1]+x*k];});let a=l[n-1],b=l[0];g.moveTo((a[0]+b[0])/2,(a[1]+b[1])/2);for(let i=0;i<n;i++){a=l[i];b=l[(i+1)%n];g.quadraticCurveTo(a[0],a[1],(a[0]+b[0])/2,(a[1]+b[1])/2);}g.closePath();};
const pol=(g,l)=>{g.moveTo(l[0][0],l[0][1]);for(let i=1;i<l.length;i++)g.lineTo(l[i][0],l[i][1]);g.closePath();};
const cap=(g,A,B,r,s)=>{r+=BO;s+=BO;const dx=B[0]-A[0],dy=B[1]-A[1],d=Math.hypot(dx,dy);if(d<=Math.abs(r-s)+.03){const C=r>s?A:B,q=Math.max(r,s);g.moveTo(C[0]+q,C[1]);g.arc(C[0],C[1],q,0,TAU,true);g.closePath();return;}const t=Math.atan2(dy,dx),f=Math.acos((r-s)/d);g.moveTo(A[0]+r*Math.cos(t+f),A[1]+r*Math.sin(t+f));g.arc(B[0],B[1],s,t+f,t-f,true);g.arc(A[0],A[1],r,t-f,t+f-TAU,true);g.closePath();};
const tub=(g,A,B,r,s,l3)=>{const dx=B[0]-A[0],dy=B[1]-A[1],d=Math.hypot(dx,dy)||.01;r+=BO;s+=BO;if(BO){const x=dx/d*BO*.8,y=dy/d*BO*.8;A=[A[0]-x,A[1]-y];B=[B[0]+x,B[1]+y];}const m0=Math.sqrt(Math.max(0,1-Math.min(1,d/l3)**2)),m=m0*(.42+.58*m0**5),a=Math.atan2(dy,dx),nx=-dy/d,ny=dx/d;g.moveTo(A[0]+nx*r,A[1]+ny*r);g.ellipse(B[0],B[1],Math.max(.05,s*m),s,a,PI/2,-PI/2,true);g.ellipse(A[0],A[1],Math.max(.05,r*m),r,a,-PI/2,-1.500*PI,true);g.closePath();};
const ovl=(g,x,y,a,b)=>{a+=BO;b+=BO;g.moveTo(x+a,y);g.ellipse(x,y,a,b,0,0,TAU,true);};
/* --- cada cuerpo se calcula una vez por cuadro: los puntos en la cancha y en la pantalla --- */
const BT=[[-1.500,8.600,6],[8,7.900,5.500],[18,9.700,6.200],[25.500,10.800,5.300],[29.500,7,4.300],[31.500,3.900,3.600]],COS=[];for(let i=0;i<12;i++)COS.push([Math.cos(i*PI/6),Math.sin(i*PI/6)]);
const ES=[];for(let i=0;i<=8;i++)for(let k=0;k<(i%8?14:1);k++){const t=i/8*PI,f=k/14*TAU;ES.push([Math.sin(t)*Math.cos(f),Math.sin(t)*Math.sin(f),Math.cos(t)]);}
function cuerpo(P,j){
  const p=aV(j.po),V=p.v,ya=(j.ya||0)*rad,cy=Math.cos(ya),sy=Math.sin(ya),al=j.al||0,c0=p.r;
  const W=a=>[j.x+S*(a[0]*cy-a[1]*sy),j.y+S*(a[0]*sy+a[1]*cy),S*a[2]+al],Q=a=>P(j.x+S*(a[0]*cy-a[1]*sy),j.y+S*(a[0]*sy+a[1]*cy),S*a[2]+al);
  const ejs=[];for(let i=0;i<=4;i++){let L=me(V[0],V[1],i/4);L=uni(mas(L,V[2],-pun(L,V[2])));ejs.push([cru(L,V[2]),L]);}
  const T=(f,l,u)=>{const t=cl(u/25)*4,i=Math.min(3,Math.floor(t)),k=t-i,A=ejs[i],B=ejs[i+1],F=me(A[0],B[0],k),L=me(A[1],B[1],k),U=V[2];return[c0[0]+F[0]*f+L[0]*l+U[0]*u,c0[1]+F[1]*f+L[1]*l+U[1]*u,c0[2]+F[2]*f+L[2]*l+U[2]*u];};
  const pierna=(l,i)=>{const c=mas(mas(c0,V[0],l*4.700),[0,0,-1],1.500),r=mas(c,V[i],23),q=mas(r,V[i+1],22),fd=V[i+2],b=Math.abs(fd[2])>.85?mas([0,0,-1],V[i+1],2):[0,0,-1],dn=uni(mas(b,fd,-pun(b,fd)));return{l,c,r,q,fd,dn};};
  const brazo=(l,i)=>{const h=T(0,l*10.300,26),c=mas(h,V[i],15.500),m=mas(c,V[i+1],14.500);return{l,h,c,m,u:V[i+1]};};
  return{p,V,ya,W,Q,T,aco:cl((.75-V[2][2])/.6),pd:pierna(-1,3),pi:pierna(1,6),bd:brazo(-1,9),bi:brazo(1,11),ejs};
}
/* la sombra copia el cuerpo sobre el pasto: la luz viene de la izquierda de la pantalla, desde atrás */
const LUZ=[.300,-.260];
function sombra(g,P,j){
  const C=j.C??=cuerpo(P,j),pr=a=>{const w=C.W(a);return P(w[0]+LUZ[0]*w[2],w[1]+LUZ[1]*w[2],0);},c=(a,b,r,s)=>{const A=pr(a),B=pr(b);cap(g,A,B,r*A[2]*S*.900,s*B[2]*S*.900);};
  const ce=C.W(C.T(0,0,8)),o=P(ce[0],ce[1],0),e=o[2],k=cl(1-ce[2]*.080,.6,1);
  g.fillStyle='rgba(6,20,14,.200)';g.beginPath();ovl(g,o[0],o[1],e*(.560+.450*C.aco)*k,e*(.220+.120*C.aco)*k);g.fill();
  g.fillStyle='rgba(6,20,14,.340)';g.beginPath();
  for(const L of[C.pd,C.pi]){c(L.c,L.r,6.500,4.800);c(L.r,L.q,4.300,3);c(L.q,mas(L.q,L.fd,8),2.800,2.200);}
  c(C.T(0,0,2),C.T(0,0,24),8.500,9.500);for(const B of[C.bd,C.bi]){c(B.h,B.c,4.600,3.400);c(B.c,B.m,3,2.600);}
  c(C.T(0,0,30),C.T(1.500,0,40),5,7);g.fill();
}
/* --- el dibujo: copia el de los personajes de Nano Banana (docs/pedidos-imagenes/1 a 4): contorno negro parejo en cada pieza, una sola sombra
   del lado derecho, pelo con mechones, cara, pliegues, manos con dedos y botines con suela. Las 16 caras son las mismas que elige el usuario
   (per/f0 a f15): [piel, sombra, pelo, corte, barba (0 no, 1 candado, 2 entera), color de la barba]
   corte: c corto con mechones, f flequillo lacio, r rulos con los costados rapados, l largo ondulado, a rapado, h peinado para atrás, t trenzas, p pelado, v largo con vincha */
const CARAS=[['#EFB48C','#CE8A63','#54351F','c',0],['#DDA268','#B87C48','#1E1C20','f',0],['#93593A','#6E3F28','#2E1D15','r',0],['#F4BE9A','#D59470','#D9B467','l',0],['#D3925F','#AC6F43','#2A1C16','r',2,'#33221A'],['#8E5638','#6A3C26','#2B1B14','a',2,'#2B1B14'],['#F6C4A2','#D99C79','#1E1C20','h',0],['#CC8B5C','#A66A41','#3A2519','t',0],['#EFB48C','#CE8A63','#231F20','c',0],['#F8CDB2','#DEA184','#C75A22','c',0],['#87502F','#643822','#231712','r',1,'#231712'],['#CC8B5C','#A66A41','#E6D49A','c',0],['#EBB088','#C98760','#4A4644','p',2,'#6B6560'],['#DFA273','#B97C50','#43403F','h',0],['#8A5233','#673A24','#2B1D17','r',2,'#4A403B'],['#EFB48C','#CE8A63','#7A5331','v',2,'#8A6240']];
const TIN='#15120F',MEZ={},rgb=c=>{if(c[0]==='r')return c.match(/\d+/g).map(Number);let h=String(c).replace('#','');if(h.length===3)h=h.replace(/./g,'$&$&');return[0,2,4].map(i=>parseInt(h.slice(i,i+2),16));},mez=(c,d,t)=>{const k=c+d+t;return MEZ[k]??=(()=>{const a=rgb(c),b=rgb(d);return'rgb('+a.map((v,i)=>Math.round(v+(b[i]-v)*t))+')';})();},LUMI={},lumi=c=>LUMI[c]??=(()=>{const a=rgb(c);return(a[0]*.3+a[1]*.59+a[2]*.11)/255;})(),
 osc=c=>MEZ[c]??=(l=>mez(c,l>.7?'#5D6C92':'#0A1230',l>.7?.34:l>.3?.3:.42))(lumi(c)),tenue=c=>lumi(c)>.25?mez(c,'#0A1230',.55):mez(c,'#C4D0EA',.17);
// los números van solo en la espalda. Se escriben una vez y después se pegan
const CIF={};function cifra(n,a,b,fr){const cl=!fr&&lumi(a)>.6,f=cl?(lumi(a)-lumi(b)>.35?b:'#16244A'):'#fff',id=n+f+cl;let c=CIF[id];if(c)return c;c=document.createElement('canvas');c.width=c.height=112;const g=c.getContext('2d');g.scale(4,4);g.font='800 17px "Saira Condensed",sans-serif';g.textAlign='center';g.lineJoin='round';if(!cl){g.lineWidth=2.400;g.strokeStyle='#0B1530';g.strokeText(n,14,22);}g.fillStyle=f;g.fillText(n,14,22);return CIF[id]=c;}
/* --- quién va adelante --- 
   medir: qué tan adelante (hacia la cámara) está cada brazo respecto del tronco a su misma altura, y cuánto lo tapa en la pantalla; lo mismo entre las dos piernas.
   acomoda: con eso, para la jugada entera, elige de qué lado va cada uno y cuándo cambia. Cambiar mientras se están tapando cuesta caro, así que el cambio cae
   cuando el brazo está al costado y no se nota. Nunca se decide cuadro por cuadro: ahí es donde el brazo saltaba. La cabeza va siempre arriba de los brazos. */
function medir(P,j){
  const C=j.C??=cuerpo(P,j),{Q,T,V,p}=C,c0=p.r,m0=mas(c0,[0,0,1],15),e0=Q(m0)[2],g=uni([[1,0,0],[0,1,0],[0,0,1]].map(v=>Q(mas(m0,v,8))[2]-e0)),ve=n=>pun(n,g);
  const co=ve(V[0]);const brazo=X=>{let d=0,t=0,w=0;for(const[a,k]of[[me(X.h,X.c,.6),1],[X.c,1.5],[me(X.c,X.m,.5),1.5],[X.m,1.5],[mas(X.m,X.u,4),1]]){const u=cl(pun(mas(a,c0,-1),V[2]),-6,30),x=T(0,0,u),q=Q(a),z=Q(x),ds=Math.hypot(q[0]-z[0],q[1]-z[1])/(z[2]*S);d+=k*ve(mas(a,x,-1));t+=k*cl((13.500-ds)/5);w+=k;}return[d/w+1.500+5*X.l*co,t/w];}; // el brazo del lado de la cámara va adelante; ante la duda, también
  const D=C.pd,I=C.pi,le=ve(mas(D.c,I.c,-1))*1.2+ve(mas(D.r,I.r,-1))+ve(mas(D.q,I.q,-1)),se=(a,b)=>{const x=Q(a),y=Q(b);return cl(1-Math.hypot(x[0]-y[0],x[1]-y[1])/(x[2]*S*9));};
  return{bd:brazo(C.bd),bi:brazo(C.bi),p:[le/3,Math.max(se(D.r,I.r),se(D.q,I.q),se(D.r,I.q),se(D.q,I.r),.15)]};
}
// el mejor camino de dos estados (adelante 1, atrás 0). m: [cuánto adelante, cuánto se tapan] por cuadro; de: con qué empieza, si ya venía de antes
function camino(m,de){
  let a=de===1?1e9:0,b=de===0?1e9:0;const V=[];for(const[d,t]of m){const c=.1+8*t+45*t*t,w=.15+t,x=Math.min(a,b+c)+Math.max(0,d)*w*.12,y=Math.min(b,a+c)+Math.max(0,-d)*w*.12;V.push([b+c<a?1:0,a+c<b?0:1]);a=x;b=y;}
  const o=new Array(m.length);let e=b<=a?1:0;for(let i=m.length-1;i>=0;i--){o[i]=e;e=V[i][e];}return o;
}
const PASO=3;
function acomoda(J,P){
  const n0=J.de?Math.min(J.N-1,Math.round(J.de.t*60)):0;
  J.A.forEach((a,i)=>{const M=[],b=J.de&&J.de.J.A[i],o=b&&b.O&&b.O[Math.min(b.O.length-1,Math.floor(n0/PASO))];for(let n=n0;n<J.N;n+=PASO){const q=a.T[n];M.push(medir(P,{x:q.x,y:q.y,ya:q.ya/rad,po:a.V[n]}));}
    const z=k=>camino(M.map(m=>m[k]),o?o[k]:null),bd=z('bd'),bi=z('bi'),p=z('p'),O=a.O=[];for(let n=0,i0=Math.floor(n0/PASO);n*PASO<J.N;n++){const q=Math.max(0,Math.min(M.length-1,n-i0));O.push({bd:bd[q],bi:bi[q],p:p[q]});}});
}
const orden=(P,j)=>{const m=medir(P,j),o=j.or||{bd:+(m.bd[0]>0),bi:+(m.bi[0]>0),p:+(m.p[0]>0)};return{...o,tbd:m.bd[1],tbi:m.bi[1],tp:m.p[1]};};
/* --- el pelo, en las medidas de la cabeza: n es la dirección [adelante, izquierda, arriba] y cada mechón va de n hacia donde se peina --- */
const nz=(x,y,z)=>uni([x,y,z]),MECH={
  c:[[.78,.35,.66,.5,.5,-.35],[.82,0,.66,.5,.5,-.3],[.76,-.4,.66,.3,-.6,-.35],[.62,.7,.5,.2,.4,-.5],[.62,-.72,.5,.2,-.4,-.5],[.6,.2,.95,.6,.1,.5],[.6,-.3,.95,.5,-.3,.5],[.1,.4,1,.1,.5,.6],[.1,-.4,1,-.1,-.5,.6],[-.4,.2,1,-.6,.2,.5],[-.45,-.35,.9,-.6,-.3,.4],[-.8,.4,.5,-.6,.3,-.2],[-.85,-.3,.5,-.6,-.3,-.2],[-.95,.1,.1,-.4,.1,-.6],[-.8,.55,-.12,-.2,.3,-.5],[-.8,-.55,-.12,-.2,-.3,-.5],[-.9,0,-.26,-.2,0,-.5]],
  f:[[.92,.5,.42,.1,.25,-1],[.96,.2,.42,.1,.15,-1],[.96,-.12,.42,.1,.05,-1],[.9,-.45,.42,.1,-.2,-1],[.55,.85,.3,0,.25,-1],[.55,-.85,.3,0,-.25,-1],[.2,.2,1,-.4,.3,.5],[-.3,-.25,1,-.6,-.2,.4],[-.7,.5,.6,-.6,.4,-.2],[-.75,-.45,.6,-.6,-.4,-.2],[-.85,.4,-.22,-.1,.2,-1],[-.95,0,-.25,-.1,0,-1],[-.85,-.4,-.22,-.1,-.2,-1]],
  h:[[.9,.3,.55,-.2,.3,1],[.92,-.1,.55,-.2,-.1,1],[.85,-.45,.55,-.2,-.3,1],[.3,.3,1,-.9,.2,.4],[.2,-.3,1,-.9,-.2,.4],[-.5,0,.9,-.9,0,-.1],[-.8,.4,.1,-.4,.3,-.5],[-.8,-.4,.1,-.4,-.3,-.5],[-.9,.3,-.2,-.1,.2,-.8],[-.9,-.3,-.2,-.1,-.2,-.8],[.95,.5,.3,-.5,.4,.6],[.95,-.5,.3,-.5,-.4,.6]],
  l:[[.7,.55,.68,.2,1,-.3],[.7,.15,.82,.35,.9,-.1],[.7,-.45,.72,.2,-1,-.3],[.55,.9,.2,.2,.8,-.7],[.55,-.9,.2,.2,-.8,-.7],[.3,1,-.2,.2,.7,-.8],[.3,-1,-.2,.2,-.7,-.8],[-.1,1,-.55,0,.7,-.8],[-.1,-1,-.55,0,-.7,-.8],[.5,.2,1,.4,.4,.6],[.3,-.4,1,.2,-.6,.5],[-.3,.2,1,-.6,.3,.5],[-.6,-.3,.8,-.7,-.3,.3],[-.9,.4,.3,-.7,.4,-.3],[-.9,-.4,.2,-.7,-.4,-.3],[-.75,.6,-.55,-.4,.5,-.8],[-.9,.1,-.62,-.4,.1,-.9],[-.75,-.6,-.55,-.4,-.5,-.8]]};MECH.v=MECH.l;
const RUL=[];for(const[z,m,f]of[[.98,1,0],[.8,6,.3],[.5,9,0],[.2,9,.35]])for(let i=0;i<m;i++){const a=f+i*TAU/m,r=Math.sqrt(1-z*z);RUL.push([r*Math.cos(a),r*Math.sin(a),z]);}
const FI=[];for(let i=0;i<=10;i++)for(let k=0;k<(i%10?14:1);k++){const t=i/10*PI,f=k/14*TAU;FI.push([Math.sin(t)*Math.cos(f),Math.sin(t)*Math.sin(f),Math.cos(t)]);}
// la mandíbula: de los pómulos para abajo la cabeza se afina
const man=n=>{const t=Math.max(0,-n[2]-.05);return t?[n[0]*(n[0]>0?1-.06*t:1-.42*t),n[1]*(1-.36*t),n[2]]:n;};
function futbolista(g,P,j){
  const C=j.C??=cuerpo(P,j),{p,V,Q,T,aco,ya}=C,k=j.k,{num=''}=j,or=j.or||orden(P,j),cara=CARAS[(j.car??0)%16],[piel,som,pelo,corte,barba,cBar]=cara,c0=p.r,m0=mas(c0,[0,0,1],15),e0=Q(m0),U=e0[2]*S,LW=Math.max(.26,U*.33),px=U*(g.getTransform().a||1),fino=px>1.25&&!mj2d.liviano,ojos=px>.8;
  const gr=uni([Q(mas(m0,[1,0,0],8))[2]-e0[2],Q(mas(m0,[0,1,0],8))[2]-e0[2],Q(mas(m0,[0,0,1],8))[2]-e0[2]]),ve=n=>n[0]*gr[0]+n[1]*gr[1]+n[2]*gr[2],G3=[[1,0,0],[0,1,0],[0,0,1]].map(v=>{const q=Q(mas(m0,v,10));return[(q[0]-e0[0])/10,(q[1]-e0[1])/10];}),gl=(v,k=1)=>[(v[0]*G3[0][0]+v[1]*G3[1][0]+v[2]*G3[2][0])*k,(v[0]*G3[0][1]+v[1]*G3[1][1]+v[2]*G3[2][1])*k];
  g.lineJoin='round';g.lineCap='round';
  // una pieza: contorno y relleno. L son funciones que escriben la forma
  const pz=(L,c,w=1)=>{if(w){BO=LW*w;g.beginPath();for(const f of L)f();BO=0;g.fillStyle=TIN;g.fill();}g.beginPath();for(const f of L)f();g.fillStyle=c;g.fill();},
    // con trazo de verdad: para lo que termina en punta (mechones, suela, vincha)
    pt_=(L,c,w=1)=>{g.beginPath();for(const f of L)f();g.strokeStyle=TIN;g.lineWidth=LW*2*w;g.stroke();g.fillStyle=c;g.fill();};
  const ray=(l,c,w=.45,si=fino)=>{if(!si)return;g.strokeStyle=c;g.lineWidth=Math.max(.22,U*w);g.beginPath();for(const q of l){g.moveTo(q[0][0],q[0][1]);q.length>2?g.quadraticCurveTo(q[1][0],q[1][1],q[2][0],q[2][1]):g.lineTo(q[1][0],q[1][1]);}g.stroke();};
  const mus=(a,b,r,s)=>{const A=Q(a),B=Q(b);r*=A[2]*S;s*=B[2]*S;return()=>cap(g,A,B,r,s);},tubo=(a,b,r,s)=>{const A=Q(a),B=Q(b),l=Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2])*A[2]*S;r*=A[2]*S;s*=B[2]*S;return()=>tub(g,A,B,r,s,l);};
  const aro=(o,d,r)=>{const O=Q(o),e1=uni(cru(d,uni(gr))),m=Math.abs(ve(d)),q=.42+.58*Math.min(1,m)**5;let e2=uni(cru(e1,d));if(ve(e2)<0)e2=mas([0,0,0],e2,-1);const l=[];for(let i=0;i<=8;i++){const f=i*PI/8,v=gl(mas(mas([0,0,0],e1,r*Math.cos(f)),e2,r*q*Math.sin(f)));l.push([O[0]+v[0],O[1]+v[1]]);}return l;},
    banda=(a,b,r,s,c)=>{const d=uni(mas(b,a,-1)),A=aro(a,d,r),B=aro(b,d,s).reverse();g.fillStyle=c;g.beginPath();pol(g,A.concat(B));g.fill();},linea=(o,d,r,c,w=.4)=>{if(!fino)return;const l=aro(o,d,r);g.strokeStyle=c;g.lineWidth=Math.max(.22,U*w);g.beginPath();l.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.stroke();};
  // la parte iluminada de un tramo: la misma forma, más angosta y corrida hacia la luz
  const luz=(a,b,r,s,f=.7,t)=>{const A=Q(a),B=Q(b),dx=B[0]-A[0],dy=B[1]-A[1],d=Math.hypot(dx,dy)||1,nx=-dy/d,ny=dx/d,sg=nx*-.85+ny*-.45>0?1:-1,z=(1-f)*sg;r*=A[2]*S;s*=B[2]*S;const X=[A[0]+nx*r*z,A[1]+ny*r*z],Y=[B[0]+nx*s*z,B[1]+ny*s*z],l=t?Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2])*A[2]*S:0;return()=>t?tub(g,X,Y,r*f,s*f,l):cap(g,X,Y,r*f,s*f);};
  const junta=l=>{const q=[];for(const[a,r]of l){const A=Q(a),R=r*A[2]*S;for(const c of COS)q.push([A[0]+R*c[0],A[1]+R*c[1]]);}const h=cas(q);return()=>sua(g,h);};
  const q2=a=>{const q=Q(a);return[q[0],q[1]];},E=(a,b)=>(Q(a)[2]+Q(b)[2])/2,Ls=o=>o?mez(piel,som,.55*o):piel,of=(c,o)=>o?mez(c,lumi(c)>.7?'#5D6C92':'#0A1230',.17*o):c;
  /* piernas */
  const pata=(X,o)=>{
    const{c,r,q,fd,dn}=X,ro=me(c,r,.42),pi=t=>me(r,q,t),A=Q(r),B=Q(q),corto=Math.hypot(A[0]-B[0],A[1]-B[1])<A[2]*S*22*.7&&B[2]<A[2],me1=of(k.me,o),la=uni(cru(fd,dn));
    const piel_=()=>{pz([mus(ro,r,5.600,4.150),mus(r,pi(.32),4.050,3.900)],som);pz([luz(ro,r,5.600,4.150,.74),luz(r,pi(.32),4.050,3.900,.74)],Ls(o),0);
      if(ve(uni(mas(fd,dn,-.3)))>.15){const K=mas(r,fd,3.600),x=q2(mas(K,la,1.700)),y=q2(mas(mas(K,dn,1.500),fd,.3)),z=q2(mas(K,la,-1.700));ray([[x,y,z]],som,.5);}};
    const media=()=>{pz([tubo(pi(.2),pi(.42),4.350,4.750),mus(pi(.42),pi(.98),4.750,2.700)],osc(me1));pz([luz(pi(.2),pi(.42),4.350,4.750,.72,1),luz(pi(.42),pi(.98),4.750,2.700,.72)],me1,0);
      const d=uni(mas(q,r,-1));if(k.mv!==k.me)banda(pi(.235),pi(.29),4.350,4.500,of(k.mv,o));linea(pi(.35),d,4.600,tenue(me1),.36);};
    const boti=()=>{
      const pt=(a,b,l=0)=>mas(mas(mas(q,fd,a*.86),dn,b*.86),la,l),bo=k.bo2||(lumi(k.bo)>.6?'#A9AEB6':k.bo),b1=of(bo,o),su=ve(dn);
      if(fino&&su<.5)for(const[a,l]of[[-2.300,1],[-2.300,-1],[5.200,1.300],[5.200,-1.300],[7.800,.6],[7.800,-.6]])pz([mus(pt(a,3.400,l),pt(a,4.700,l),.55,.42)],'#2A2C31',.5);
      pz([junta([[pt(-2.700,3.100),1],[pt(3,3.300),.85],[pt(8.700,3.150),.85]])],mez(bo,'#0A1230',.62));
      pz([junta([[pt(-2.300,1.300),1.800],[pt(-.3,-1.300),2.150],[pt(3.800,.8),1.800],[pt(8.300,1.900),1.350]])],osc(b1));
      pz([junta([[pt(-2.200,.9),1.100],[pt(-.3,-1.600),1.550],[pt(3.900,.4),1.200],[pt(8.100,1.500),.8]])],b1,0);
      if(su>.42){const N=[[-3,1.300],[-3.600,0],[-3,-1.300],[1.500,-1.500],[5.500,-2.200],[8.500,-1.500],[9.800,0],[8.500,1.500],[5.500,2.200],[1.500,1.500]].map(([a,l])=>q2(pt(a,3.700,l)));pz([()=>sua(g,N)],mez(bo,'#0A1230',.5));if(fino)pz([[-2.200,.7],[-2.200,-.7],[4.800,1.300],[4.800,-1.300],[7.600,.8],[7.600,-.8]].map(([a,l])=>{const z=Q(pt(a,4.100,l));return()=>ovl(g,z[0],z[1],U*.5,U*.5);}),'#D9DEE6',.3);}
      else if(su<.1)ray([0,1.300,2.600].map(a=>[q2(pt(2.200+a,-1.900+a*.4,1.100)),q2(pt(2.600+a,-1.700+a*.4,-1.100))]),TIN,.42);};
    if(corto){media();boti();piel_();}else{piel_();media();boti();}
  };
  const shA=k.sh,muslo=(X,o)=>{const{c,r}=X,h=me(c,r,.7),s1=of(shA,o);pz([tubo(c,h,6.200,7.200),mus(c,me(c,r,.2),5.700,6.500)],osc(s1));pz([luz(c,h,6.200,7.200,.76,1),luz(c,me(c,r,.2),5.700,6.500,.76)],s1,0);
    const d=uni(mas(r,c,-1)),L0=uni(cru(d,uni(gr))),z=(t,l,a=0)=>{const w=mas(me(c,r,t),L0,l);return q2(mas(w,d,a));};ray([[z(.3,2),z(.4,.4),z(.55,-.6)],[z(.62,-4.600),z(.5,-3.800),z(.42,-2.400)],[z(.64,4.500),z(.55,3.600),z(.5,2.200)]],tenue(s1),.42);return s1;};
  const co=ve(V[0]),[l1,l2]=or.p?[C.pi,C.pd]:[C.pd,C.pi],osl=l=>Math.round(cl((-l*co-.05)*2.200)*4)/4; // el costado de atrás va más oscuro, de a poco
  /* brazos */
  const mano=(X,c,cs,r=1)=>{ // palma, dedos algo cerrados y pulgar
    const{l,m,u}=X,ad=uni(mas([.55,-l*.75,.1],u,-pun([.55,-l*.75,.1],u))),de=uni(cru(u,ad)),pa=mas(m,u,2),nu=mas(m,u,4),pu=mas(mas(m,u,5.900),ad,.9);
    pz([...(X.br||[]),mus(mas(m,u,.8),mas(pa,ad,1.200),1*r,1.050*r),mus(mas(pa,ad,1.200),mas(mas(nu,ad,2.200),u,.6),1.050*r,.75*r),junta([[m,1.900*r],[mas(nu,de,.8),1.650*r],[mas(nu,de,-.8),1.650*r]]),junta([[mas(nu,de,.9),1.350*r],[mas(nu,de,-.9),1.350*r],[mas(pu,de,.8),1.100*r],[mas(pu,de,-.8),1.100*r]])],cs);if(X.luz)X.luz();
    pz([luz(m,nu,1.900*r,2.200*r,.74),luz(nu,pu,1.900*r,1.500*r,.74)],c,0);
    const D=[-1.150,0,1.150].map(t=>[q2(mas(mas(nu,de,t),u,.2)),q2(mas(mas(pu,de,t*.95),u,.8))]);ray(D,cs,.38);};
  const braz=X=>{
    const{l,h,c,m,u}=X,o=osl(l),KM=k.ma&&k.ma[l>0?1:0],mc=KM?KM.c:k.a,pu=mc===k.b?k.a:k.b,mg=of(mc,o),en=T(0,l*8.300,24);
    const hom=()=>pz([mus(en,me(h,c,.14),2.300,3.650)],mg,0);
    if(k.gu){const G=mas(m,u,1.500);pz([mus(h,c,4.400,4),mus(c,m,4.200,3.200)],osc(mg));pz([luz(h,c,4.400,4,.74),luz(c,m,4.200,3.200,.74)],mg,0);hom();ray([[q2(mas(c,V[0],1.500)),q2(c),q2(mas(c,u,-2.500))]],tenue(mg),.42);
      pz([tubo(me(c,m,.86),G,2.900,3)],mez(k.gu,'#0A1230',.4));mano({...X,m:G},k.gu,mez(k.gu,'#33405F',.38),1.420);return;}
    const br=()=>mano({...X,br:[mus(me(h,c,.6),c,3.300,2.900),mus(c,m,2.900,1.850)],luz:()=>pz([luz(me(h,c,.6),c,3.300,2.900,.74),luz(c,m,2.900,1.850,.74)],Ls(o),0)},Ls(o),som),
      ma=()=>{let ya=0;const f=me(h,c,.74);const d=uni(mas(c,h,-1)),h0=mas(me(h,T(0,0,24),.1),[0,0,-1],.4);pz([mus(h0,me(h,c,.25),3.900,4.450),tubo(h,f,4.150,5)],osc(mg));pz([luz(h0,me(h,c,.25),3.900,4.450,.78),luz(h,f,4.150,5,.78,1)],mg,0);
        if(KM&&KM.h)for(const[q,w]of KM.n?[[.12,.27],[.42,.56]]:[[.12,.18],[.28,.34],[.44,.5],[.6,.66]])banda(me(h,c,q),me(h,c,w),4.150+q,4.200+w,of(KM.h,o));
        if(KM&&KM.r){const e=uni(cru(d,uni(gr)));hom();ya=1;g.save();g.beginPath();mus(h0,me(h,c,.25),3.900,4.450)();tubo(h,f,4.150,5)();g.clip();g.strokeStyle=of(KM.r,o);g.lineCap='butt';g.lineJoin='round';g.lineWidth=U*(KM.n===1?3:KM.n?1.900:.700);const tp=mas(h0,d,-4.600);g.beginPath();for(const x of KM.n===1?[0]:[-3.200,0,3.200]){const a=q2(mas(tp,e,x*.550)),b=q2(mas(me(h,c,.120),e,x*.920)),z=q2(mas(f,e,x));g.moveTo(...a);g.quadraticCurveTo(...q2(mas(me(h0,h,.5),e,x*.900)),...b);g.lineTo(...z);}g.stroke();g.lineCap='round';g.restore();}
        else banda(me(h,c,.68),f,4.900,5,of(pu,o));if(!ya)hom();
        const L0=uni(cru(d,uni(gr))),z=(t,a)=>q2(mas(me(h,c,t),L0,a));ray([[z(.62,2.500),z(.45,1.800),z(.3,.4)],[z(.64,-2.800),z(.5,-2.600),z(.4,-1.600)]],tenue(mg),.42);};
    const ade=E(c,m)>E(h,c)+.02*e0[2]/20&&ve(uni(mas(m,c,-1)))>.35;if(ade){ma();br();}else{br();ma();}};
  const cs=[];for(const u of[-5.500,4]){const O=Q([c0[0],c0[1],c0[2]+u]);for(const c of COS)cs.push([O[0]+G3[0][0]*6*c[0]+G3[1][0]*8.200*c[1],O[1]+G3[0][1]*6*c[0]+G3[1][1]*8.200*c[1]]);}const hc0=cas(cs);
  for(const[X,k]of[[C.bd,'bd'],[C.bi,'bi']])if(!or[k])braz(X); // los brazos de atrás van primero: los tapan el tronco y las piernas
  pata(l1,osl(l1.l));muslo(l1,osl(l1.l));pz([()=>sua(g,hc0)],shA);pata(l2,osl(l2.l));muslo(l2,osl(l2.l));
  {const m=me(l1.c,l2.c,.62),a=mas(m,[0,0,1],1);pz([mus(a,mas(l2.c,[0,0,1],2.500),5.500,5.800)],shA,0);} // sin línea entre la cadera y el muslo de adelante
  /* tronco */
  const BT2=[[-5.200,9.700,7],[3,8.700,6.200],[9,8.500,5.900],[18,9.900,6.300],[25.500,10.700,5.300],[29.300,6.800,4.300],[31.300,3.900,3.600]];
  const ani=u=>{let i=0;while(i<5&&u>BT2[i+1][0])i++;const A=BT2[i],B=BT2[i+1],t=(u-A[0])/(B[0]-A[0]),k=Math.round(cl(u/25)*4),O=Q(T(0,0,u)),f=gl(C.ejs[k][0],A[2]+(B[2]-A[2])*t),l=gl(C.ejs[k][1],A[1]+(B[1]-A[1])*t);return(a,b)=>[O[0]+f[0]*a+l[0]*b,O[1]+f[1]*a+l[1]*b];};
  const tronco=()=>{
    const t=[];for(const b of BT2){const f=ani(b[0]);for(const c of COS)t.push(f(c[0],c[1]));}const ht=cas(t),cu=()=>sua(g,ht);pz([cu],k.a);g.save();g.beginPath();cu();g.clip();
    const cara_=a=>ve(uni(mas(mas([0,0,0],C.ejs[2][0],Math.cos(a)),C.ejs[2][1],Math.sin(a)*.7)));
    // el dibujo de la camiseta: cada paño va en ángulo alrededor del cuerpo y en altura, y se apoya sobre el tronco. Sin paños (la página de prueba), rayas
    if(k.fr){const FA=[-5.200,3,9,18,25.500,29.500].map(ani),en=f=>{f=cl(f,-5.200,29.500);let q=0;const F=[-5.200,3,9,18,25.500,29.500];while(q<4&&f>F[q+1])q++;const t=(f-F[q])/(F[q+1]-F[q]),A=FA[q],B=FA[q+1];return(a,b)=>{const x=A(a,b),y=B(a,b);return[x[0]+(y[0]-x[0])*t,x[1]+(y[1]-x[1])*t];};};
      const PA=k.pa||Array.from({length:7},(_,i)=>{const u=i*360/7-180+180/7;return[1,u-13.500,u+13.500,0,0,1,1];});
      for(const col of[2,1]){g.fillStyle=col===2?k.c||k.b:k.b;g.beginPath();let hay=0;
        for(const[z,u0,u1,t,T,y,Y]of PA){if(z!==col)continue;const n=Math.max(1,Math.ceil((u1-u0)/18));let L=[];const p=([u,v0,v1],m)=>en(29.500-34.700*(v0+(v1-v0)*m))(Math.cos(u),Math.sin(u)),cie=()=>{if(L.length>1){const I=L[0],D=L[L.length-1],M=[.25,.5,.75];pol(g,[...L.map(q=>p(q,0)),...M.map(m=>p(D,m)),...L.map(q=>p(q,1)).reverse(),...M.map(m=>p(I,1-m))]);hay=1;}L=[];};
          for(let i=0;i<=n;i++){const h=i/n,u=(u0+(u1-u0)*h)*PI/180;if(cara_(u)<-.2){cie();continue;}L.push([u,t+(T-t)*h,y+(Y-y)*h]);}
          cie();}
        if(hay)g.fill();}}
    // el costado en sombra, con el borde quebrado de la tela
    {let x0=1e9,x1=-1e9;for(const q of ht){if(q[0]<x0)x0=q[0];if(q[0]>x1)x1=q[0];}const A=Q(T(0,0,31)),B=Q(T(0,0,-3)),w=x1-x0,L=[[.30,0],[.23,.22],[.29,.38],[.17,.6],[.25,.78],[.13,1]].map(([a,t])=>[A[0]+(B[0]-A[0])*t+w*a,A[1]+(B[1]-A[1])*t]);g.fillStyle=lumi(k.a)>.7?'rgba(70,88,135,.260)':'rgba(8,14,40,.250)';g.beginPath();g.moveTo(L[0][0],L[0][1]-w);for(const q of L)g.lineTo(q[0],q[1]);g.lineTo(L[5][0],L[5][1]+w);g.lineTo(x1+w,L[5][1]+w);g.lineTo(x1+w,L[0][1]-w);g.closePath();g.fill();}
    // pliegues
    if(fino){const L=[],F=[2,6,12,20].map(ani);for(const[a,i,b,m]of[[.7,2,1.150,0],[-.7,2,-1.150,0],[.35,0,.8,1],[-.35,0,-.85,1],[PI-.55,2,PI-1,0],[PI+.55,2,PI+1,0],[PI-.25,1,PI-.6,2],[PI+.3,0,PI+.75,1],[1.450,0,1.200,1],[-1.450,0,-1.200,1]]){if(cara_(a)<.25||cara_(b)<.1)continue;const x=F[i](Math.cos(a)*.9,Math.sin(a)*.9),y=F[m===0&&i===2?3:m](Math.cos(b)*.92,Math.sin(b)*.92);L.push([x,[(x[0]+y[0])/2+U*.6,(x[1]+y[1])/2+U*.8],y]);}ray(L,k.fr?'rgba(8,12,30,.500)':tenue(k.a),.42);}
    g.restore();
    // el número va pintado sobre la espalda curva, en tiras: acompaña el giro del cuerpo y se angosta hacia el costado, sin aparecer ni borrarse
    if(num){const im=cifra(num,k.a,k.b,k.fr),A=ani(24.300),B=ani(8.700),K=.84,W=String(num).length>1?8.600:5.600,N=8,pu=f=>[-Math.cos(f),-Math.sin(f)],F=C.ejs[2][0],Lt=C.ejs[2][1];
      for(let i=0;i<N;i++){const x0=-W+2*W*i/N,x1=x0+2*W/N,f0=x0/9.300,f1=x1/9.300,m=(f0+f1)/2;if(ve(uni(mas(mas([0,0,0],F,-Math.cos(m)*1.400),Lt,-Math.sin(m))))<.03)continue;
        const a=A(...pu(f0)),b=A(...pu(f1)),d=B(...pu(f0)),w=(x1-x0)/K,h=15.600/K,sx=14+x0/K,sy=5.200;g.save();g.transform((b[0]-a[0])/w,(b[1]-a[1])/w,(d[0]-a[0])/h,(d[1]-a[1])/h,a[0],a[1]);g.drawImage(im,sx*4,sy*4,w*4+1.200,h*4,0,0,w+.300,h);g.restore();}}
    const cuel=cas(COS.map(c=>Q(T(4.500*c[0]+.3,4.700*c[1],30.700))));pz([()=>sua(g,cuel)],k.fr||lumi(k.b)>.7&&lumi(k.a)>.7?osc(k.a):k.b,.7);};
  /* cabeza */
  const cabeza=()=>{
    const hy=j.mi?cl(((Math.atan2(j.mi[1]-j.y,j.mi[0]-j.x)-ya+3*PI)%TAU+TAU)%TAU-PI,-1.200,1.200):0,hp=(p.cab||0)*rad-.2*aco,a=Math.cos(hy),b=Math.sin(hy),INC=-.30,cg=uni(gr),gi=v=>{const e=uni([-cg[1],cg[0],0]),c=Math.cos(INC),z=Math.sin(INC),x=cru(e,v);return mas(mas(mas([0,0,0],v,c),x,z),e,pun(e,v)*(1-c));},q=Math.cos(hp),r=Math.sin(hp),Hf=gi([a*q,b*q,-r]),Hl=gi([-b,a,0]),Hu=gi([a*r,b*r,q]),hc=mas(mas(mas(T(0,0,31.500),V[2],3.800),[0,0,1],3.600),[a,b,0],1.300),M=[6.700,5.700,7.900];
    const D=n=>[Hf[0]*n[0]+Hl[0]*n[1]+Hu[0]*n[2],Hf[1]*n[0]+Hl[1]*n[1]+Hu[1]*n[2],Hf[2]*n[0]+Hl[2]*n[1]+Hu[2]*n[2]],mira=n=>ve(D(uni(n))),HC=Q(hc),xf=gl(Hf,M[0]),xl=gl(Hl,M[1]),xu=gl(Hu,M[2]),vf=ve(Hf),vl=ve(Hl),vu=ve(Hu),H=(n,s=1)=>[HC[0]+(xf[0]*n[0]+xl[0]*n[1]+xu[0]*n[2])*s,HC[1]+(xf[1]*n[0]+xl[1]*n[1]+xu[1]*n[2])*s],vi=n=>n[0]*vf+n[1]*vl+n[2]*vu;
    const zona=(f,s,v,w=man)=>{const l=[];for(const n of FI)if(f(n)&&(!v||vi(n)>-.06))l.push(H(w(n),s));if(l.length<3)return null;const h=cas(l);return()=>sua(g,h);},si=l=>l.filter(Boolean),bol=(n,r,s=1)=>{const z=H(man(n),s);return()=>ovl(g,z[0],z[1],r*U,r*U);};
    pz([mus(T(-.2,0,30.600),mas(hc,Hu,-3),3.400,3.200)],som);if(ve(Hf)>-.2)pz([luz(T(0,0,30.500),mas(hc,Hu,-5),3,2.900,.6)],piel,0);
    pz(si([zona(()=>1,1)]),som);
    // orejas del lado que se ve
    const orej=()=>{for(const l of[1,-1])if(mira([-.1,l,.1])>-.05){const A=H(man([-.1,l,.06]),1.010),B=H(man([-.07,l*.98,-.16]),1);pz([()=>cap(g,A,B,U*.9,U*.6)],som,vf<-.25*Math.hypot(vf,vl,vu)?.35:.6);if(vf<-.25*Math.hypot(vf,vl,vu))continue;const A1=[A[0]-U*.12,A[1]-U*.05],B1=[B[0]-U*.1,B[1]-U*.2];pz([()=>cap(g,A1,B1,U*.62,U*.36)],piel,0);ray([[[A[0]-U*.2,A[1]-U*.3],[A[0]+U*.35,A[1]+U*.1],[B[0]-U*.1,B[1]-U*.1]]],som,.3);}};
    const pc=(...n)=>mas([0,0,0],uni(n),1),pel2=mez(pelo,lumi(pelo)>.45?'#8A5A1E':'#000',lumi(pelo)>.45?.3:.36),pel3=mez(pelo,'#fff',lumi(pelo)>.45?.28:.14),largo=corte==='l'||corte==='v',rap=corte==='r'||corte==='a'||corte==='t';
    const nuca=largo?-.6:corte==='p'?9:rap?-.28:-.36,gros=largo?1.150:corte==='a'?1.030:corte==='r'?1.060:corte==='t'?1.050:1.090;
    // el casco de pelo; después la cara se pinta encima y el flequillo encima de la cara
    if(corte!=='p'){
      const casco=si([zona(n=>n[0]>.35?n[2]>.36:n[2]>(n[0]<-.15?nuca-(corte==='l'||corte==='v'||corte==='a'?.06:.34)*Math.pow(Math.max(0,1-Math.abs(n[1])*1.250),.6):.0),gros,0,n=>n[2]<-.3&&n[0]<0?[n[0],n[1]*(1+.55*(n[2]+.3)),n[2]]:n)]);
      if(rap&&corte!=='t'){pz(casco,mez(pelo,som,.38));}
      if(corte==='r')pz([zona(n=>n[2]>.3,1.080,0,n=>n),...RUL.filter(n=>n[2]>.35).map(n=>bol(n,1.750,1.100))].filter(Boolean),pelo);
      else if(corte!=='a')pt_([...casco,...(MECH[corte]||[]).map(mecha),...(corte==='t'?[1,-1].flatMap(l=>[[-.3,l*.95,-.2],[-.6,l*.8,-.2],[-.85,l*.45,-.25]]).map(n=>{const A=H(pc(...n),1.020),z=mas(mas(hc,D([n[0]*M[0]*1.050,n[1]*M[1]*1.050,n[2]*M[2]]),1),[0,0,-1],7),B=Q(z);return()=>cap(g,A,B,U*1.050,U*.7);}):[])],pelo);
    }
    function mecha([x,y,z,a,b,c]){const n=nz(x,y,z),t0=[a,b,c],t=uni(mas(t0,n,-pun(t0,n)*.75)),s=uni(cru(n,t)),e=largo?.34:.27,la=(largo?.34:.21)*(x>.7?.85:1),A=H(mas(mas(n,s,e),t,-.25),gros*.99),B=H(mas(mas(n,s,-e),t,-.25),gros*.99),Z=H(mas(mas(n,t,la),n,.05),gros),K=H(mas(mas(n,s,e*.8),t,la*.55),gros*1.040),L=H(mas(mas(n,s,-e*.5),t,la*.45),gros*1.020);return()=>{let r=(B[0]-A[0])*(Z[1]-A[1])-(B[1]-A[1])*(Z[0]-A[0]);if(r>0){g.moveTo(A[0],A[1]);g.quadraticCurveTo(K[0],K[1],Z[0],Z[1]);g.quadraticCurveTo(L[0],L[1],B[0],B[1]);}else{g.moveTo(B[0],B[1]);g.quadraticCurveTo(L[0],L[1],Z[0],Z[1]);g.quadraticCurveTo(K[0],K[1],A[0],A[1]);}g.closePath();};}
    // la cara
    const fr=corte==='p'?.95:largo||corte==='f'?.46:.52,ros=si([zona(n=>n[0]>.12&&n[2]<fr,1.005,1),zona(n=>n[2]<.06&&n[0]>-.38,1.005,1)]);
    if(corte==='p')pz(si([zona(n=>n[2]>-.5,1.005)]),piel);
    if(ros.length&&mira([1,0,-.1])>-.55){const na=[];if(mira([1,0,-.1])>-.35){const z0=H([.96,0,.02]),z1=H([1.095,0,-.2]);na.push(()=>cap(g,z0,z1,U*.55,U*.72));}
      pz([...ros,...na],som,corte==='p'?0:.85);if(corte==='p'&&na.length&&Math.abs(vl)>.55*Math.hypot(vf,vl,vu))pz(na,som,.85);
      // la luz de la cara, corrida hacia la izquierda de la pantalla
      g.save();g.translate(-U*.75,-U*.35);const k1=.93,cx=HC[0],cy=HC[1];g.translate(cx,cy);g.scale(k1,k1);g.translate(-cx,-cy);pz([...ros,...na],piel,0);g.restore();}
    if(vf<-.500&&!largo&&corte!=='t'&&corte!=='p')pz([mus(mas(hc,Hu,-5),T(-.2,0,31.600),3.300,3.100)],som,0);
    // visto de atrás, el pelo de la nuca va por encima de la mandíbula y baja en curva hasta el cuello
    if(corte!=='p'&&!largo&&vf<-.12){const f=n=>-.36-.34*Math.pow(Math.max(0,1-Math.abs(n[1])*1.250),.6),cN=rap&&corte!=='t'?mez(pelo,som,.38):pelo,w=n=>n[2]<-.3?[n[0],n[1]*(1+.55*(n[2]+.3)),n[2]]:n,N=zona(n=>n[0]<-.18&&n[2]<.250&&n[2]>f(n),gros,1,w),M2=zona(n=>n[0]<-.1&&n[2]<.5&&n[2]>-.150,gros*.985,1,w);if(N&&M2){pz([N],cN,.7);pz([M2],cN,0);}}
    if(barba&&mira([1,0,-.6])>-.45){const B=si([zona(barba===1?n=>n[0]>.62&&n[2]<-.62:n=>n[0]>-.02&&n[2]<-.42-.12*Math.max(0,n[0]-.5)||n[0]>-.05&&n[0]<.35&&n[2]<-.12,1.010,1)]);if(B.length){pz(B,cBar||pelo,0);}}
    if(ojos&&mira([1,0,0])>-.3){
      const pt=(x,y,z)=>{const n=nz(x,y,z);return vi(n)>.03?H(man(n),1.010):null;},tr=(a,b,c)=>{const l=[pt(...a),pt(...b),pt(...c)];return l.every(Boolean)?[l[0],[2*l[1][0]-(l[0][0]+l[2][0])/2,2*l[1][1]-(l[0][1]+l[2][1])/2],l[2]]:null;};
      const ce=[],oj=[],bl=[];for(const l of[1,-1]){ce.push(tr([.95,l*.18,.17],[.88,l*.4,.24],[.76,l*.6,.15]));oj.push(tr([.95,l*.2,.0],[.87,l*.38,.055],[.78,l*.55,-.01]));const n=nz(.87,l*.375,-.035),v=vi(n);if(v>.1){const z=H(n,1.005),e=Math.max(.5,Math.sqrt(1-vl*vl));pz([()=>ovl(g,z[0],z[1],U*1.050*e,U*.6)],'#F4F1EA',0);pz([()=>ovl(g,z[0],z[1],U*.62*e,U*.68)],'#22160F',0);}}
      ray(ce.filter(Boolean),corte==='p'?'#4A3A30':mez(pelo,'#1A0F0A',.35),.72,ojos);ray(oj.filter(Boolean),TIN,.5);
      const nz1=mira([1,.35,-.1])>mira([1,-.35,-.1])?1:-1,z=[pt(.99,-nz1*.06,-.02),pt(1.0,-nz1*.12,-.2),pt(.98,nz1*.02,-.26)];if(z.every(Boolean))ray([[z[0],z[1],z[2]]],som,.5);
      if(p.son){const s=tr([.85,.26,-.46],[.9,0,-.60],[.85,-.26,-.46]),v=pt(.88,0,-.5);if(s&&v){g.fillStyle='#fff';g.beginPath();g.moveTo(...s[0]);g.quadraticCurveTo(...s[1],...s[2]);g.closePath();g.fill();ray([s,[s[0],s[2]]],TIN,.35);}}
      else bl.push(tr([.88,.21,-.51],[.92,0,-.53],[.88,-.21,-.51]));ray(bl.filter(Boolean),barba?'#1A0F0A':mez(som,'#5A2018',.55),.5);}
    orej();
    // flequillo, luces del pelo y vincha
    if(MECH[corte]){const F=corte==='h'?[]:MECH[corte].filter(([x,,z])=>x>.5&&z<.75).filter(m=>vi(nz(...m))>0);if(F.length)pt_(F.map(mecha),pelo,.55);if(F.length)pz(F.map(mecha),pelo,0);
      const L=[];for(const[x,y,z,a,b,c]of MECH[corte]){const n=nz(x,y,z);if(vi(n)<.25||corte==='h'&&x>.7)continue;const t=[a,b,c];L.push([H(mas(n,t,-.22),gros),H(mas(mas(n,t,.05),n,.05),gros),H(mas(n,t,.26),gros)]);}ray(L,pel2,.45);ray(L.filter((_,i)=>i%3===1).map(l=>l.map(q=>[q[0]-U*.7,q[1]-U*.35])),pel3,.34);}
    if(corte==='r')ray(RUL.filter(n=>n[2]>.35&&vi(n)>.2).map(n=>{const z=H(n,1.100);return[[z[0]-U*.7,z[1]+U*.2],[z[0],z[1]-U*.9],[z[0]+U*.7,z[1]+U*.1]];}),pel3,.36);
    if(corte==='t')ray([-.7,-.35,0,.35,.7].flatMap(y=>[[.75,.65],[.2,.95],[-.4,.85],[-.8,.4]].slice(0,3).map(([x,z],i,q)=>{const A=nz(x,y,z),w=[[.2,.95],[-.4,.85],[-.8,.4]][i],B=nz(w[0],y,w[1]);return vi(A)>.1&&vi(B)>.1?[H(A,gros),H(B,gros)]:null;})).filter(Boolean),mez(pelo,som,.6),.4);
    if(corte==='v'){const A=[],B=[];for(let i=-8;i<=8;i++){const t=i/8*1.900,n=nz(Math.cos(t),Math.sin(t),.42),m=nz(Math.cos(t),Math.sin(t),.62);if(vi(n)>-.02&&vi(m)>-.02){A.push(H(n,1.100));B.unshift(H(m,1.120));}}if(A.length>2)pt_([()=>pol(g,A.concat(B))],'#2B2D33',.6);}
  };
  tronco();for(const[X,k]of[[C.bd,'bd'],[C.bi,'bi']].sort((a,b)=>Q(a[0].c)[2]-Q(b[0].c)[2]))if(or[k])braz(X);cabeza();
}
/* --- la pelota: 12 gajos negros y 20 blancos. b: {x,y,z,M (cómo está girada)} --- */
function sombraP(g,P,b){const[x,y,e]=P(b.x+LUZ[0]*b.z,b.y+LUZ[1]*b.z,0),r=e*.230;g.fillStyle=`rgba(6,20,14,${(.45/(1+b.z*.3)).toFixed(2)})`;g.beginPath();ovl(g,x+r*.15,y+r*.08,r*1.050,r*.42);g.fill();}
function pelota(g,P,b){
  const{x,y,z,M}=b,q0=P(x,y,z+.200),r=q0[2]*.230,h=.2,dq=[P(x+h,y,z+.2),P(x,y+h,z+.2),P(x,y,z+.2+h)],X=uni(dq.map(v=>v[0]-q0[0])),Y0=dq.map(v=>v[1]-q0[1]),Y=uni(mas(Y0,X,-pun(Y0,X))),n0=cru(X,Y),Z=pun(n0,dq.map(v=>v[2]-q0[2]))<0?n0.map(v=>-v):n0;
  const m=[0,1,2].map(i=>[M[0][i]*X[0]+M[1][i]*X[1]+M[2][i]*X[2],M[0][i]*Y[0]+M[1][i]*Y[1]+M[2][i]*Y[2],M[0][i]*Z[0]+M[1][i]*Z[1]+M[2][i]*Z[2]]);
  const MM=[[M[0][0],M[1][0],M[2][0]],[M[0][1],M[1][1],M[2][1]],[M[0][2],M[1][2],M[2][2]]];void MM;void m;
  const gi=v=>{const a=v[0]*M[0][0]+v[1]*M[1][0]+v[2]*M[2][0],b=v[0]*M[0][1]+v[1]*M[1][1]+v[2]*M[2][1],c=v[0]*M[0][2]+v[1]*M[1][2]+v[2]*M[2][2];return[a*X[0]+b*X[1]+c*X[2],a*Y[0]+b*Y[1]+c*Y[2],a*Z[0]+b*Z[1]+c*Z[2]];};
  g.save();g.translate(q0[0],q0[1]);g.fillStyle='#fff';g.beginPath();g.arc(0,0,r,0,TAU);g.fill();
  g.strokeStyle='#8D99AE';g.lineWidth=r*.075;g.lineCap='round';g.beginPath();for(const[A,B]of GAJ.CO){const u=gi(A),v=gi(B);if(u[2]<.05||v[2]<.05)continue;const k=gi(uni(me(A,B,.5)));g.moveTo(u[0]*r,u[1]*r);g.quadraticCurveTo((2*k[0]-(u[0]+v[0])/2)*r,(2*k[1]-(u[1]+v[1])/2)*r,v[0]*r,v[1]*r);}g.stroke();
  g.fillStyle='#18202F';g.beginPath();for(const G of GAJ.GA){const l=G.map(gi);if(!l.some(v=>v[2]>.02))continue;pol(g,l.map(v=>{if(v[2]>=0)return[v[0]*r,v[1]*r];const h=Math.hypot(v[0],v[1])||1;return[v[0]/h*r,v[1]/h*r];}));}g.fill();
  g.fillStyle='rgba(11,24,56,.200)';g.beginPath();g.arc(0,0,r,-PI/3,PI*5/6);g.arc(-r*.34,-r*.42,r*1.130,PI*.70,-PI*.12,true);g.fill();
  g.strokeStyle='rgba(8,18,36,.600)';g.lineWidth=Math.max(.3,r*.080);g.beginPath();g.arc(0,0,r,0,TAU);g.stroke();g.restore();
}
/* --- la cancha: se lee una vez del dibujo de mj_jugada.js. La tribuna queda hecha foto; el pasto y las líneas se pintan siempre nítidos --- */
const lee=t=>{const o=[],r=/<(path|rect)\b([^>]*)\/>/g;let m;while(m=r.exec(t)){const at=k=>{const q=new RegExp('(?:^|\\s)'+k+'="([^"]*)"').exec(m[2]);return q&&q[1];};let p;if(m[1]==='rect'){p=new Path2D;p.rect(+at('x')||0,+at('y')||0,+at('width'),+at('height'));}else p=new Path2D(at('d'));o.push({p,f:at('fill'),o:+(at('opacity')??1),s:at('stroke'),w:+at('stroke-width')||0,so:+(at('stroke-opacity')??1),c:at('stroke-linecap')||'butt',j:at('stroke-linejoin')||'miter',d:(at('d')||'').length});}return o;};
const pin=(g,l)=>{for(const q of l){if(q.f&&q.f!=='none'){g.globalAlpha=q.o;g.fillStyle=q.f;g.fill(q.p);}if(q.s){g.globalAlpha=q.so*q.o;g.strokeStyle=q.s;g.lineWidth=q.w;g.lineCap=q.c;g.lineJoin=q.j;g.stroke(q.p);}}g.globalAlpha=1;};
function campo(svg,W=844,H=390,esc=2.400){
  const l=lee(svg),i=l.findIndex(q=>q.f==='#164F38'),c=document.createElement('canvas');c.width=Math.round(W*esc);c.height=Math.round(H*esc);const g=c.getContext('2d');g.scale(esc,esc);pin(g,l.slice(0,i));
  const pasto=l.slice(i),NX=12,NY=8,w=W/NX,h=H/NY,T=[],m=document.createElement('canvas').getContext('2d');
  for(let y=0;y<NY;y++)for(let x=0;x<NX;x++){let af=0;for(const[a,b]of[[0,0],[1,0],[0,1],[1,1],[.5,.5]])if(!m.isPointInPath(pasto[0].p,(x+a)*w,(y+b)*h))af=1;if(af)T.push([x*w,y*h]);}
  return(k,v)=>{for(const[x,y]of T){if(x>v[2]||y>v[3]||x+w<v[0]||y+h<v[1])continue;k.drawImage(c,x*esc,y*esc,w*esc,h*esc,x,y,w+.300,h+.300);}pin(k,pasto);};}
/* control: ¿algún brazo tapa la cara? Devuelve cuánto (0 = nada). Sirve para revisar todas las jugadas (audita.py) */
function tapa(){return 0;}
window.mj2d={medir,acomoda,orden,CARAS,tapa,futbolista,sombra,sombraP,pelota,campo,lee,pin,cap,cuerpo};
})()
;
/* Mi jugador: de un guion (jugada real ya limpia, ver jugadas/guiones.json) a algo que el motor sabe mover. K: las camisetas; PC: los colores de piel y pelo */
(()=>{
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),hy=Math.hypot,dan=a=>Math.atan2(Math.sin(a),Math.cos(a));
const PELOS=['#17120F','#2A1C16','#3B271D','#241A15','#6B4425','#120E0C','#8A5227'],PIEL=[['#E2AD86','#C68B66'],['#D9A27C','#B98160'],['#C48A62','#A87049'],['#F0C3A0','#DDA47F'],['#8A5A3C','#6F452C'],['#A9734C','#8C5B3A']];
function lista(g,K){
  const at=g.puesto==='defensa'||g.puesto==='golero'?'r':'n',cu={n:0,r:0},NU=[9,10,7,11,8,5,6,3,2,4,14,16],sem=[...g.id].reduce((s,c)=>s*31+c.charCodeAt(0),7);
  const vel=(r,t)=>{let i=0;while(i<r.length-2&&t>r[i+1][0])i++;const a=r[i],b=r[i+1]||a,h=(b[0]-a[0])||1;return[(b[1]-a[1])/h,(b[2]-a[2])/h];},pos=(r,t)=>{let i=0;while(i<r.length-2&&t>r[i+1][0])i++;const a=r[i],b=r[i+1]||a,u=cl((t-a[0])/((b[0]-a[0])||1));return[a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u];};
  const A=g.act.map((a,i)=>{const n=(sem+i*7)%6,arq=a.arq?1:0;return{base:{car:(sem+i*7)%16,k:arq?(a.eq==='n'?K.AQ:K.AR):a.eq==='n'?K.BR:K.NA,num:arq?1:NU[cu[a.eq]++%12],piel:PIEL[n][0],som:PIEL[n][1],pelo:PELOS[(sem+i*5)%7],cor:(sem+i)%5===0?1:0},f0:(i*.370+.1)%1,r:a.r.map(q=>q.slice()),gestos:[],arq,yo:a.yo?1:0,eq:a.eq,...(a.eq!==at&&!arq?{marca:[[0,99]]}:{})};});
  const pel=[];let gol=null;const fin=g.fin;
  g.pel.forEach((s,i)=>{const b=g.pel[i-1],o={t0:s.t0,t1:Math.max(s.t0+.050,s.t1)};
    if(s.lleva!=null){pel.push({...o,lleva:s.lleva});return;}
    o.a=s.a.slice();while(o.a.length<3)o.a.push(0);o.alto=s.alto||0;if(s.fr)o.fr=s.fr;
    if(s.de){o.de=s.de.slice();while(o.de.length<3)o.de.push(0);}
    if(s.pie==null){if(o.a[2]<.100&&b&&b.a&&b.a[2]>.350&&!o.alto)o.cae=1;pel.push(o);return;}
    const p=pos(A[s.pie].r,s.t0),v=vel(A[s.pie].r,Math.max(0,s.t0-.150)),d=hy(o.a[0]-p[0],o.a[1]-p[1]),w=d/(o.t1-o.t0),gi=hy(...v)>.800?dan(Math.atan2(o.a[1]-p[1],o.a[0]-p[0])-Math.atan2(v[1],v[0])):0;
    const largo=b&&b.lleva===s.pie?s.t0-b.t0:.45;
    A[s.pie].gestos.push({k:'pega',t:s.t0,a:[o.a[0],o.a[1]],cab:s.cab,...(s.pen?{pen:s.pen,yk:s.yk}:{}),toma:w>18?2:d<10?3:1,zur:gi<-.600?1:0,su:s.cab?1:w<10&&d<9?.72:1,vel:s.pen?1:largo<.55?1.450:w>18?1.250:1.150});pel.push({...o,pie:s.pie});});
  // el golero
  const G=g.golero;if(G&&G.i!=null&&A[G.i]){const a=A[G.i],p=pos(a.r,G.t),s=pel.find(q=>G.t>=q.t0-.020&&G.t<=q.t1+.020&&q.a)||{},y=s.a?s.a[1]:p[1],dy=y-p[1],iz=G.lado==='izq'?1:G.lado==='der'?-1:dy<0?1:-1,z=s.a?s.a[2]:0;
    if(G.hace==='tira'){a.gestos.push({k:'tira',t:G.t,s:iz,v:mjVolada({D:G.D,Z:G.Z,queda:G.saca?G.queda?1:2:0})});if(G.saca&&s.a)a.toca=[{t:G.t,que:'manos',p:[s.a[0],s.a[1],z],an:.200,de:G.queda?.250:.160}];}
    else if(G.hace==='vuela'){a.gestos.push({k:'vuela',t:G.t-(G.saca?.300:.180),s:iz,alto:.300+1.300*(G.alto??.3),fz:cl((Math.abs(dy)-1.100)/1.500,.150,1.100)});if(G.saca&&s.a)a.toca=[{t:G.t,que:'manos',p:[s.a[0],s.a[1],z],an:.240,de:.300}];}
    else if(G.saca&&s.a&&G.hace!=='nada'&&G.hace!=='tira'){const ox=g.pel[0]&&s.pie!=null?pos(A[s.pie].r,s.t0):[p[0]-9,p[1]],h=hy(ox[0]-p[0],ox[1]-p[1])||1;s.a[0]=p[0]+(ox[0]-p[0])/h*.850;s.a[1]=cl(s.a[1],p[1]-.700,p[1]+.700);s.a[2]=cl(s.a[2],.150,2.300);}
    if(G.saca&&s.a&&G.hace!=='nada'&&G.hace!=='vuela'&&G.hace!=='tira')a.toca=[{t:G.t,que:'manos',p:s.a.slice(),an:.300,de:.300}];}
  // un rebote nunca se mete en el arco si no fue gol: sale para el costado
  if(fin!=='gol')pel.forEach((q,n)=>{const b=pel[n-1];if(n&&q.a&&q.pie==null&&q.lleva==null&&b.a&&b.a[0]<0&&q.a[0]>0){const u=-b.a[0]/(q.a[0]-b.a[0]),y=b.a[1]+(q.a[1]-b.a[1])*u;if(Math.abs(y)<4.300)for(let k=n;k<pel.length;k++)if(pel[k].a)pel[k].a=[-4.500,q.a[1],pel[k].a[2]];}});
  // si la atajó y no dio rebote, se la queda en las manos
  if(G&&G.saca&&A[G.i]){const n=pel.findIndex(q=>q.a&&Math.abs(q.t1-G.t)<.120),r=pel[n+1],p=pos(A[G.i].r,G.t+.300);if(n>=0&&r&&r.lleva==null&&r.pie==null&&hy(r.a[0]-p[0],r.a[1]-p[1])<2.600){pel.length=n+1;pel.push({t0:pel[n].t1,t1:g.dura,lleva:G.i});}}
  for(const q of g.toques||[]){const a=A[q.i],s=pel.find(p=>Math.abs(p.t1-q.t)<.060&&p.a);if(a&&!a.arq&&s&&/quite|tapa|despeje/.test(q.que)&&!a.gestos.some(z=>z.k==='pega'&&Math.abs(z.t-q.t)<.300))(a.toca??=[]).push({t:q.t,que:'pie',p:s.a,an:.260,de:.300});}
  for(const q of g.estira||[])(A[q.i].toca??=[]).push({t:q.t,que:'pie',p:q.p,an:.280,de:.300});
  for(const q of g.extra||[]){if(q.k==='manos')(A[q.i].toca??=[]).push({t:q.t,que:'manos',p:q.p,an:.350,de:.350});else A[q.i].gestos.push({k:q.k,t:q.t,a:q.a});}
  if(fin==='gol'){const s=pel.find(q=>q.a&&q.a[0]>.500);gol=s?s.t1:null;if(gol!=null){const a=s.a;s.a=[Math.min(1.750,Math.max(1.500,a[0])),cl(a[1],-3.200,3.200),cl(a[2],0,2)];
    A.forEach((q,i)=>{const t=gol+.250+(i%5)*.070;if(q.eq===at&&!q.arq)q.gestos.push({k:'festeja',t});else if(!q.arq&&i%2===0)q.gestos.push({k:'lamenta',t:t+.350});});}}
  else if(fin==='afuera'||fin==='atajado'){const p=pel.filter(q=>q.pie!=null).pop();if(p){const t=(G?.t??p.t1)+.350;A.forEach((q,i)=>{if(q.eq===at&&!q.arq&&(i===p.pie||(i*7+sem)%4===0))q.gestos.push({k:'lamenta',t:t+(i%3)*.120});});}}
  A.forEach(a=>{const p=a.r[0],b=g.pel[0].lleva!=null?pos(A[g.pel[0].lleva].r,0):[g.pel[0].a[0],g.pel[0].a[1]];a.ya0=Math.atan2(b[1]-p[2],b[0]-p[1]);});
  return{id:g.id,tipo:g.tipo,puesto:g.puesto,dura:g.dura,aparta:g.aparta,t0:g.t0||1,actores:A,pelota:pel,gol,red:gol!=null?{t:gol,y:pel.find(q=>q.t1===gol).a[1],z:pel.find(q=>q.t1===gol).a[2]}:null,at};
}
/* la cámara: sigue la jugada entera ya sabiendo a dónde va, así nunca pega tirones. Devuelve por cuadro [centro x, centro y, zoom] */
function camara(J,P,{W=844,H=390,asp=H/W,HM=H,z0=2.300,z1=2.850}={}){
  mj2d.acomoda(J,P);const N=J.N,X=[],ul=J.pelota.filter(s=>s.pie!=null).pop(),tf=J.gol??(ul&&ul.t1>J.dura-3?ul.t1:1e9);let fijo=null;
  for(let n=0;n<N;n++){const t=n/60;let b=J.B[n];
    if(!b.mano&&(t>tf||b.x>1||Math.abs(b.y)>36)){fijo??={x:Math.min(b.x,-1),y:cl(b.y,-9,36),z:0};b=fijo;if(J.gol!=null&&ul&&J.at!=='r'){const q=J.A[ul.pie].T[n];b={x:q.x*.750+fijo.x*.250,y:q.y*.750+fijo.y*.250,z:0};}}
    const c=[cl(b.x,-50,-1),b.y*.920],p=P(...c),g=cl((-9-b.x)/16);X.push([p[0]+14,p[1]-(b.z*p[2])*.250,z1-(z1-z0)*g]);}
  const gau=(s)=>{const r=Math.round(s*2.500),k=[];let t=0;for(let i=-r;i<=r;i++){const w=Math.exp(-i*i/(2*s*s));k.push(w);t+=w;}return X.map((_,n)=>{const o=[0,0,0];for(let i=-r;i<=r;i++){const q=X[cl(n+i,0,N-1)],w=k[i+r]/t;for(let a=0;a<3;a++)o[a]+=q[a]*w;}return o;});};
  return gau(26).map(([x,y,z])=>{z=Math.max(z,W*asp/HM);const w=W/z,h=W*asp/z;return[cl(x,w/2,W-w/2),cl(y+h*.030,h/2,Math.max(h/2,HM-h/2)),z];});
}
/* la acción siempre del lado de allá de la cancha, que se ve entero: si hace falta se da vuelta en espejo */
const voltea=g=>{const y=g.pel.reduce((s,p)=>s+(p.a?p.a[1]:(g.act[p.lleva].r[0][2]))*(p.t1-p.t0),0);if(y>=0)return g;const ce=t=>t&&t.replace(/izquierda|derecha|izq\b|der\b/g,x=>({izquierda:'derecha',derecha:'izquierda',izq:'der',der:'izq'})[x]);
  return{...g,tipo:ce(g.tipo),nota:ce(g.nota),act:g.act.map(a=>({...a,r:a.r.map(q=>[q[0],q[1],-q[2]])})),pel:g.pel.map(p=>p.a?{...p,a:[p.a[0],-p.a[1],p.a[2]||0],...(p.de?{de:[p.de[0],-p.de[1],p.de[2]||0]}:{})}:p),golero:g.golero&&{...g.golero,lado:ce(g.golero.lado)}};};
window.mjGuion={lista,camara,voltea};
})()
;
/* Mi jugador: el lienzo donde se juega la jugada. Pinta cancha, arco, futbolistas y pelota en un solo canvas.
   mjLienzo(canvas,{P,cancha,red,palos,W,H}) -> {pinta(J,t,[cx,cy,zoom],{trazos}),mide(),ms} */
window.mjLienzo=(cv,{P,cancha,red,palos,W=844,H=390,HM=H,PB=P})=>{
  const g=cv.getContext('2d',{alpha:false}),{futbolista,sombra,sombraP,pelota,campo,lee,pin}=mj2d,cl=mjMueve.cl;
  let asp=H/W;const fondo=campo(cancha,W,HM,HM!==H?2.900:2.400),r0=lee(red(P)),po=lee(palos(P));let esc=1,cal=1,ms=0,ult=null;
  // nitidez: la de la pantalla, con tope; si el aparato no llega, primero saca los pliegues y otros detalles finos y después baja un escalón
  const mide=(k=1)=>{if(HM!==H){const b=cv.getBoundingClientRect();if(b.width){asp=b.height/b.width;k=b.width/W;}}esc=Math.min(2.200,(window.devicePixelRatio||1)*k)*cal;const w=Math.round(W*esc),h=Math.round(W*asp*esc);mide.k=k;if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;if(ult)pinta(...ult);}};
  function pinta(J,t,[cx,cy,z],{antes,anillo}={}){
    ult=[J,t,[cx,cy,z],{antes,anillo}];const t0=performance.now(),w=W/z,h=W*asp/z,x=cl(cx-w/2,0,Math.max(0,W-w)),y=cl(cy-h/2,0,Math.max(0,HM-h)),k=cv.width/W*z;
    g.setTransform(k,0,0,k,-x*k,-y*k);fondo(g,[x,y,x+w,y+h]);
    const E=mjMueve.escena(J,P,t,[x-16,y-8,x+w+16,y+h+(PB===P?44:190)]),d=J.red?t-J.red.t:-1;
    pin(g,d>0&&d<1.500?lee(red(P,{y:J.red.y,z:J.red.z,a:.900*Math.exp(-d*3)*Math.cos(d*8.500)*cl(d/.050)})):r0);
    const bo=()=>{if(E.es){const L=[],D=[];E.es.p.forEach((p,i,q)=>{const a=q[Math.max(0,i-1)],b=q[Math.min(5,i+1)],m=Math.hypot(b[0]-a[0],b[1]-a[1])||1,v=p[2]*.200*(1-i/5);L.push([p[0]-(b[1]-a[1])/m*v,p[1]+(b[0]-a[0])/m*v]);D.unshift([p[0]+(b[1]-a[1])/m*v,p[1]-(b[0]-a[0])/m*v]);});g.fillStyle='rgba(255,255,255,'+(E.es.k*.240).toFixed(2)+')';g.beginPath();L.concat(D).forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.fill();}pelota(g,PB,E.b);};
    if(E.den){sombraP(g,PB,E.b);bo();}pin(g,po);
    antes?.(g);
    for(const j of E.L){if(j.yo&&anillo)anillo(g,j);sombra(g,P,j);}if(!E.den)sombraP(g,PB,E.b);
    let hecho=E.den;for(const j of E.L){if(!hecho&&E.eb<=j.e){bo();hecho=1;}futbolista(g,P,j);}if(!hecho)bo();
    ms+=(performance.now()-t0-ms)*.100;return E;
  }
  mide();return{pinta,mide,g,get asp(){return asp;},get ms(){return ms;},baja(){if(!mj2d.liviano){mj2d.liviano=true;return;}if(cal>.500){cal-=.200;mide(mide.k);}},get cal(){return cal;}};
};
;
/* Mi jugador: las decisiones. De la foto en que se congela una jugada real salen tres opciones, con su dificultad, y para cada una cómo sigue si sale y si no sale.
   Lo que sigue se inventa acá: a los que hacen algo se les marca a dónde van y cuándo; los demás acompañan, marcan o vuelven, sin pisarse.
   mjDecide.mira(guion,o) -> la foto con sus opciones; mjDecide.sigue(foto,i,sale) -> {g: guion entero, r: lo que pasó} */
(()=>{
const hy=Math.hypot,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mz=(a,b,t)=>a+(b-a)*t,su=v=>{v=cl(v);return v*v*(3-2*v);},sig=x=>1/(1+Math.exp(-x)),dis=(a,b)=>hy(a[0]-b[0],a[1]-b[1]),uni=(a,b)=>{const d=dis(a,b)||1e-6;return[(b[0]-a[0])/d,(b[1]-a[1])/d];},mas=(a,u,k)=>[a[0]+u[0]*k,a[1]+u[1]*k],med=(a,b,t)=>[mz(a[0],b[0],t),mz(a[1],b[1],t)];
const dado=n=>{let a=n>>>0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};};
// el recorrido real, con curva
const enR=(r,t)=>{if(t<=r[0][0])return r[0].slice(1,3);for(let i=0;i<r.length-1;i++)if(t<=r[i+1][0]){const a=r[Math.max(0,i-1)],b=r[i],c=r[i+1],d=r[Math.min(r.length-1,i+2)],h=c[0]-b[0],u=(t-b[0])/h,u2=u*u,u3=u2*u;return[1,2].map(k=>{const va=i===0?(c[k]-b[k])/h:(c[k]-a[k])/(c[0]-a[0]),vb=i+2>=r.length?0:(d[k]-b[k])/(d[0]-b[0]);return(2*u3-3*u2+1)*b[k]+(u3-2*u2+u)*h*va+(-2*u3+3*u2)*c[k]+(u3-u2)*h*vb;});}return r[r.length-1].slice(1,3);};
const veR=(r,t)=>{const a=enR(r,Math.max(0,t-.120)),b=enR(r,t+.120),h=Math.min(.240,t+.120);return[(b[0]-a[0])/h,(b[1]-a[1])/h];};
const angulo=p=>{const x=Math.max(.3,-p[0]),a=Math.atan2(p[1]+3.660,x),b=Math.atan2(p[1]-3.660,x);return Math.abs(a-b);};
// cuánto entra un remate promedio desde ahí
const xg=p=>cl(sig(-3.300+5.100*angulo(p)),.010,.750);
// cuánto corre una persona en h segundos hacia un punto, y cuánto tarda en llegar
const corrido=(a,q,h)=>{const u=uni(a.p,q),v0=cl(a.v[0]*u[0]+a.v[1]*u[1],-3,6.600),tr=(6.600-v0)/5,k=h<tr?v0*h+2.500*h*h:v0*tr+2.500*tr*tr+6.600*(h-tr);return Math.max(.050,k*.900);};
const alc=(a,q,h)=>{const d=dis(a.p,q),c=corrido(a,q,h);return d<=c?[q[0],q[1]]:mas(a.p,uni(a.p,q),c);};
const tarda=(a,q)=>{const d=dis(a.p,q);let h=.200;while(corrido(a,q,h)<d&&h<6)h+=.050;return h;};
const nomDif=p=>p>=.620?'Fácil':p>=.430?'Parejo':p>=.220?'Difícil':'Muy difícil';

function mira(g,o={}){
  const R=dado(o.semilla??Math.floor(Math.random()*1e9)),T=g.t0||1,A=g.act.map((a,i)=>({i,eq:a.eq,arq:!!a.arq,r:a.r,p:enR(a.r,T),v:veR(a.r,T)})),yo=g.act.findIndex(a=>a.yo),q=(o.yo&&o.yo.q)||{},Q=k=>q[k]??60,dif=o.dif||0,can=(cl(o.piernas??1)-.850)*1.300;
  const F={g,o,R,T,A,yo,Q,ata:g.puesto==='delantero'||g.puesto==='volante',arq:g.puesto==='golero'};
  F.gk=A.findIndex(a=>a.arq);F.mios=A.filter(a=>a.eq==='n'&&!a.arq&&a.i!==yo);F.riv=A.filter(a=>a.eq==='r'&&!a.arq);
  // los nombres: los de adelante para los que están más arriba
  const pon=(L,N,k)=>{const l=L.slice().sort((a,b)=>b.p[0]*k-a.p[0]*k),n=(N||[]).slice();l.forEach((a,i)=>{const c=n.length?n.splice(Math.min(n.length-1,Math.floor(i*n.length/l.length*.500)),1)[0]:null;a.nom=c?c.nom:'';a.num=c?c.num:null;});};
  pon(F.mios,(o.comp||[]).filter(c=>c.pos!=='ARQ').sort((a,b)=>LIN(b.pos)-LIN(a.pos)),F.ata?1:-1);pon(F.riv,(o.rivs||[]).filter(c=>c.pos!=='ARQ').sort((a,b)=>LIN(b.pos)-LIN(a.pos)),F.ata?-1:1);
  if(A[F.gk]&&F.gk!==yo){const c=((A[F.gk].eq==='n'?o.comp:o.rivs)||[]).find(c=>c.pos==='ARQ');A[F.gk].nom=c?c.nom:'';}if(yo>=0){A[yo].nom=(o.yo&&o.yo.nom)||'Vos';A[yo].num=o.yo&&o.yo.num;}
  if(g.noms)A.forEach((a,i)=>{[a.nom,a.num]=g.noms[i];});F.et=g.et||0;
  const nv=L=>L&&L.length?L.reduce((s,c)=>s+(c.nv||60),0)/L.length:62;F.nr=nv(o.rivs);
  F.pro=(k,ba,x)=>cl(sig(ba+(Q(k)-F.nr+(x||0))*.048+dif*.012+can),.050,.930);
  F.op=F.ata?opAta(F):F.arq?opArq(F):opDef(F);F.op.forEach(x=>{if(F.arq)x.gc=F.cen?.420:.550;x.dif=nomDif(x.p);x.v=Math.round(Q(x.q));});return F;
}
const LIN=p=>({ARQ:0,LD:2,LI:2,DFC:1,MCD:3,MC:4,MCO:5,ED:6,EI:6,DC:7})[p]??4;
const QN={vel:'velocidad',gam:'gambeta',rem:'remate',fis:'físico',pas:'pase',def:'defensa',ref:'reflejos',sal:'salida',jue:'juego con los pies'};
const op=(k,t,q,p,ex)=>({k,t,q,qn:ex&&ex.qn||QN[q],p,g:0,...ex});
/* --- quién la tiene al congelarse y cuándo la tiene el que decide --- */
function posee(F,i){const P=F.g.pel;for(let n=0;n<P.length;n++){const s=P[n];if(s.t1<=F.T+.010)continue;if(s.lleva===i)return{t:Math.max(s.t0,F.T),n,prim:false};if(s.lleva==null&&P[n+1]&&(P[n+1].lleva===i||P[n+1].pie===i))return{t:s.t1,n:n+1,prim:P[n+1].pie===i,z:s.a?s.a[2]||0:0};if(s.pie===i&&s.t0>=F.T-.050)return{t:s.t0,n,prim:true,z:0};}return{t:F.T,n:0,prim:false};}
const dueno=F=>{for(const s of F.g.pel){if(s.t1<=F.T+.010)continue;const i=s.lleva??s.pie;if(i!=null)return i;const n=F.g.pel[F.g.pel.indexOf(s)+1];if(n)return n.lleva??n.pie;}return null;};
const tapan=(F,a,b,L,ti=.100)=>{let m=9;for(const q of L){const d=dis(a,b),u=uni(a,b),k=cl((q.p[0]-a[0])*u[0]+(q.p[1]-a[1])*u[1],.8,d),c=mas(a,u,k),e=Math.max(0,dis(q.p,c)-k/16*3-ti);m=Math.min(m,e);}return m;};

/* ===== con la pelota ===== */
function opAta(F){
  const{A,yo,Q,T}=F,Y=A[yo],po=posee(F,yo),p=enR(Y.r,Math.max(T,po.t)),D=hy(p[0],p[1]),cab=po.prim&&po.z>1.300,L=[],gk=A[F.gk];F.po=po;F.py=p;F.cab=cab;
  const pres=Math.min(...F.riv.map(r=>dis(enR(r.r,T+.2),p))),tapado=tapan(F,p,[0,0],F.riv.filter(r=>r.p[0]>p[0]))<.700,x=xg(p)*(tapado?.750:1)*(cab?.800:1);
  // quedaste solo contra el arquero
  if(F.et&&!cab&&D<19&&angulo(p)>.300&&Math.min(...F.riv.map(r=>dis(r.p,p)))>1.300&&!tapado){const y=cl(x*.900,.030,.700),b=Math.log(y/(1-y))+.120,a=[0,p[1]>0?-2.400:2.400],w=F.mios.map(m=>({m,R:recibe(F,p,m,'pase')})).map(q=>({...q,w:xg(q.R),d:dis(p,q.m.p)})).filter(q=>q.d>4&&q.d<22&&q.w>x*1.150&&q.w>.180&&tapan(F,p,q.R,F.riv)>.600).sort((a,b)=>b.w-a.w)[0];
    L.push(op('tiro','Definir a un palo','rem',F.pro('rem',b),{ic:'tiro',c:'#FF8A80',g:1,a}),w?op('pase',w.m.nom?'Dársela a '+w.m.nom:'Dársela al compañero','pas',F.pro('pas',1),{ic:'pase',c:'#F7D259',m:w.m.i,R:w.R,g:.480}):op('tiro','Picarla por arriba','gam',F.pro('gam',b-.350),{ic:'picar',c:'#F7D259',g:1,a:[0,0],pica:1}),op('arq','Gambetear al arquero','gam',F.pro('gam',b*.500-.150),{ic:'encara',c:'#7CCBF7',r:F.gk,g:.930}));return L;}
  if(D<31){const y=x*.780,b=Math.log(y/(1-y))+(F.et?.250:.100);L.push(op('tiro',cab?'Cabecear al arco':po.prim?'Pegarle de primera':D>20?'Pegarle de afuera':Math.abs(p[1])>9?'Pegarle cruzado':'Pegarle al arco','rem',F.pro('rem',b),{ic:D>20?'afuera':'tiro',c:'#FF8A80',g:1,qn:cab?'cabezazo':'remate',a:[0,p[1]>0?-2.400:2.400]}));}
  // los compañeros
  const M=F.mios.map(m=>{const d=dis(p,m.p),ad=m.p[0]-p[0],area=m.p[0]>-15&&Math.abs(m.p[1])<14,tp=tapan(F,p,m.p,F.riv),lej=Math.abs(m.p[1]-p[1]);
    const tipo=Math.abs(p[1])>12&&p[0]>-24&&area&&d>9?'centro':lej>22&&d>26?'cambio':ad>5&&hy(...m.v)>2.200&&m.p[0]>-42?'filtra':'pase',R=recibe(F,p,m,tipo),w=xg(R)*(tipo==='centro'?.750:1);
    const ba={centro:.350,cambio:.700,filtra:.450,pase:1.450}[tipo]-Math.max(0,d-14)*.028-(tp<.700&&tipo!=='centro'&&tipo!=='cambio'?.650:0)-(po.prim?.350:0);
    return{m,tipo,d,R,w,p:F.pro('pas',ba)};}).filter(m=>m.d>4.500&&m.d<40&&Math.abs(m.m.p[1]-p[1])<33&&!(m.m.p[1]<-15&&p[1]>m.m.p[1]+14));
  const N=(m,t)=>m.nom?t+' '+m.nom:({centro:'Tirar el centro',cambio:'Cambiar de frente',filtra:'Filtrar el pase',pase:'Dársela al compañero'})[t==='Centro para'?'centro':t==='Cambiarla para'?'cambio':t==='Filtrarla para'?'filtra':'pase'];
  const oP=q=>op(q.tipo,N(q.m,{centro:'Centro para',cambio:'Cambiarla para',filtra:'Filtrarla para',pase:'Pase a'}[q.tipo]),'pas',q.p,{ic:{centro:'banda',cambio:'banda',filtra:'filtrar',pase:'pase'}[q.tipo],c:'#F7D259',m:q.m.i,R:q.R,g:q.tipo==='centro'?.300:q.w>.110?(q.tipo==='filtra'?.340:.290):0});
  const mejor=M.slice().sort((a,b)=>(b.w*1.600+b.p*.350)-(a.w*1.600+a.p*.350))[0];if(mejor)L.push(oP(mejor));
  // encarar al que tiene más cerca, adelante
  const de=F.riv.map(r=>({r,d:dis(r.p,p),ad:(r.p[0]-p[0])})).filter(q=>q.ad>-1.500&&q.d<11&&!(F.g.pas||[]).includes(q.r.i)).sort((a,b)=>a.d-b.d)[0];
  if(D<9.500&&!cab)L.push(op('tiro','Picarla por arriba','gam',F.pro('gam',Math.log(x/(1-x))-.350),{ic:'picar',c:'#7CCBF7',g:1,a:[0,0],pica:1}));
  else if(!po.prim)L.push(op(de?'encara':'pica',de?(de.r.nom?'Encarar a '+de.r.nom:'Encarar'):'Irte con la pelota',de?'gam':'vel',F.pro(de?'gam':'vel',de?.150-F.riv.filter(r=>dis(r.p,p)<7).length*.180:.900),{ic:'encara',c:'#7CCBF7',r:de?de.r.i:null,g:D<30?.300:0}));
  else if(M.length)L.push(op('para','Pararla y encarar','gam',F.pro('gam',-.050),{ic:'encara',c:'#7CCBF7',r:de?de.r.i:null,g:.290}));
  if(L.length<3){const o=M.filter(q=>q!==mejor).sort((a,b)=>b.p-a.p)[0];if(o){const k=oP(o);k.c=L.some(x=>x.c==='#FF8A80')?'#F7D259':'#FF8A80';L.push(k);}}
  if(L.length<3)L.push(op('aguanta','Aguantarla y esperar','fis',F.pro('fis',.900),{ic:'linea',c:'#FF8A80',g:0}));
  return L.slice(0,3);
}
// a dónde se le tira a un compañero: hacia el arco, donde no haya nadie encima
function recibe(F,p,m,tipo){
  const go=[-6,m.p[1]*.350],u=uni(m.p,go),L=tipo==='filtra'?7.500:tipo==='centro'?0:tipo==='cambio'?4:2.400;let mej=null;
  if(tipo==='centro'){const c=[cl(m.p[0]+2,-10.500,-5.500),cl(m.p[1]*.700,-5.500,5.500)];return[c[0],c[1],2.250];}
  for(const k of[0,-.450,.450,-.850,.850])for(const l of[L,L*.650]){const c=Math.cos(k),s=Math.sin(k),q=[cl(m.p[0]+(u[0]*c-u[1]*s)*l,-52,-3.500),cl(m.p[1]+(u[0]*s+u[1]*c)*l,-32,32)],d=Math.min(...F.riv.map(r=>dis(r.p,q))),t=tapan(F,p,q,F.riv),v=Math.min(d,4)*.500+Math.min(t,1.500)*1.200-Math.abs(k)*.500+(q[0]-m.p[0])*.080;if(!mej||v>mej[0])mej=[v,q];}
  return[...mej[1],0];
}

/* cuando dos se cruzan, el que no tiene la pelota se abre un poco: nadie atraviesa a nadie */
function aparta(F,plan,X,dt){
  const T=F.T,nT=X[0].length,cal=(i,n)=>{const t=T+(n+1)*dt;if(F.A[i].arq)return 3;for(const s of plan.pel){if(s.lleva===i&&t>s.t0-.150&&t<s.t1+.100)return 2;if(s.pie===i&&Math.abs(t-s.t0)<.300)return t<s.t0+.050?2:1;}for(const e of plan.extra||[])if(e.i===i&&t>e.t-.300&&t<e.t+2.500)return 2;return 0;},patea=(a,b,t)=>plan.pel.some(s=>(s.pie===a||s.pie===b)&&t>s.t0-.500&&t<s.t0+.700),bar=(plan.extra||[]).filter(e=>e.k==='barre'||e.k==='cae');
  for(let vu=0;vu<60;vu++){let m=null;for(let a=0;a<X.length;a++)for(let b=a+1;b<X.length;b++)for(let n=1;n<nT;n++){const t=T+(n+1)*dt,c=bar.length&&bar.some(e=>(e.i===a||e.i===b)&&t>e.t-.200&&t<e.t+1.200),mi=c?((bar.some(e=>e.i===a)||a===plan.vic)&&(bar.some(e=>e.i===b)||b===plan.vic)?.700:1.900):patea(a,b,t)?1.750:1.050,d=dis(X[a][n],X[b][n]);if(d<mi-.050&&(!m||mi-d>m.f)){const ca=cal(a,n),cb=cal(b,n);if(ca===cb&&ca)continue;m={f:mi-d,a,b,n,d,ca,cb};}}
    if(!m)return;const{a,b,n}=m,pa=X[a][n],pb=X[b][n],n1=Math.min(nT-1,n+1),n0=Math.max(0,n-1),w=[(X[b][n1][0]-X[b][n0][0])-(X[a][n1][0]-X[a][n0][0]),(X[b][n1][1]-X[b][n0][1])-(X[a][n1][1]-X[a][n0][1])],vw=hy(...w)/(2*dt);let u=m.d>.150?uni(pa,pb):null;if(!u||vw>1.500){const q=vw>.300?[-w[1]/hy(...w),w[0]/hy(...w)]:[0,1];const s=(pb[0]-pa[0])*q[0]+(pb[1]-pa[1])*q[1]>=0?1:-1;u=[q[0]*s,q[1]*s];}
    const an=vw>1.500?.450:.900,mu=(i,s)=>{for(let k=0;k<nT;k++){const e=(k-n)*dt/an,h=(k+1)*dt,g=Math.exp(-e*e)*Math.min(1,h/.500);if(g>.010)X[i][k]=mas(X[i][k],u,s*m.f*1.080*g);}};if(m.ca>m.cb)mu(b,1);else if(m.cb>m.ca)mu(a,-1);else{mu(a,-.500);mu(b,.500);}}
}
/* ===== el motor de lo que sigue ===== */
function corre(F,plan){
  const{A,T,g}=F,dt=.100,N=Math.ceil((plan.dura-T)/dt)+4,wp=plan.wp||{},S=A.map(a=>({p:a.p.slice(),v:a.v.slice(),k:0,seg:null})),r=A.map(a=>{const l=a.r.filter(q=>q[0]<T-.120).map(q=>q.slice());l.push([T,...a.p]);return l;});
  const X=A.map(()=>[]),pel=plan.pel,te=plan.ev??1e9,bola=t=>{const s=pel.find(s=>t<s.t1)||pel[pel.length-1];if(s.lleva!=null)return S[s.lleva].p;const n=pel.indexOf(s),b=pel[n-1],de=s.de||(s.pie!=null?S[s.pie].p:b&&b.a)||s.a;return med(de,s.a,cl((t-s.t0)/(s.t1-s.t0)));};
  const tiene=t=>{const s=pel.find(s=>t<s.t1)||pel[pel.length-1];return s.lleva??s.pie??null;};
  for(let n=1;n<=N;n++){const t=T+n*dt,b=bola(t),due=tiene(t),des=[];
    const eqA=F.ata?'n':'r',qui=A.filter(a=>a.eq!==(due!=null?A[due].eq:eqA)&&!a.arq&&!(wp[a.i]&&S[a.i].k<wp[a.i].length)).sort((x,y)=>dis(S[x.i].p,b)-dis(S[y.i].p,b))[0];
    A.forEach((a,i)=>{const s=S[i],W=wp[i];
      while(W&&s.k<W.length&&t>W[s.k][0]+1e-6){s.k++;s.seg=null;}
      if(W&&s.k<W.length){const w=W[s.k];if(!s.seg){const sg=W[s.k+1],ho=w[0]-(t-dt),pv=w[3]||(sg?[(sg[1]-s.p[0])/(sg[0]-t+dt),(sg[2]-s.p[1])/(sg[0]-t+dt)]:[(w[1]-s.p[0])/ho*.500,(w[2]-s.p[1])/ho*.500]);s.seg={t:t-dt,p:s.p.slice(),v:s.v.slice(),q:[w[1],w[2]],w:pv,T:ho};}
        const h=s.seg,u=cl((t-h.t)/h.T),u2=u*u,u3=u2*u,q=[0,1].map(k=>(2*u3-3*u2+1)*h.p[k]+(u3-2*u2+u)*h.T*h.v[k]+(3*u2-2*u3)*h.q[k]+(u3-u2)*h.T*h.w[k]);des[i]={fijo:q};return;}
      let d;const rv=veR(a.r,t),ca=1-su((t-te-.200)/1.300);
      if(a.arq){const o=[0,0],u=uni(o,b),D=dis(o,b),q=mas(o,u,cl(D*.085+.500,.900,3));q[0]=Math.min(q[0],-.600);d=[(q[0]-s.p[0])*1.800,(q[1]-s.p[1])*1.800];const m=hy(...d);if(m>3)d=d.map(x=>x*3/m);}
      else if(a.eq===eqA){d=[rv[0]*.850*ca,rv[1]*.850*ca];}
      else{const lej=dis(s.p,b);if(qui&&qui.i===i&&lej>(F.ata||t>te?2.200:5)&&t<te){const u=uni(s.p,mas(b,uni(b,[0,0]),1.500));const m=Math.min(6.300,1.500+lej*.700);d=[u[0]*m,u[1]*m];}else d=[rv[0]*.800*ca,rv[1]*.800*ca];if(s.p[0]>-3.500)d[0]=Math.min(d[0],-.300);}
      des[i]={v:d};});
    // que nadie se pise: se corre el que no está haciendo nada importante
    A.forEach((a,i)=>{const q=des[i];if(q.fijo)return;for(let k=0;k<A.length;k++){if(k===i)continue;const o=S[k].p,d=dis(S[i].p,o);if(d<2){const u=uni(o,S[i].p),f=(2-d)*3.600;q.v=[q.v[0]+u[0]*f,q.v[1]+u[1]*f];}}});
    A.forEach((a,i)=>{const s=S[i],q=des[i];if(q.fijo){s.v=[(q.fijo[0]-s.p[0])/dt,(q.fijo[1]-s.p[1])/dt];s.p=q.fijo;}else{let dx=q.v[0]-s.v[0],dy=q.v[1]-s.v[1];const m=hy(dx,dy),mx=6.500*dt;if(m>mx){dx*=mx/m;dy*=mx/m;}s.v=[s.v[0]+dx,s.v[1]+dy];const v=hy(...s.v);if(v>7.800)s.v=s.v.map(x=>x*7.800/v);s.p=[s.p[0]+s.v[0]*dt,s.p[1]+s.v[1]*dt];}X[i].push(s.p.slice());});
  }
  aparta(F,plan,X,dt);X.forEach((l,i)=>l.forEach((p,n)=>{if((n+1)%2===0||n===l.length-1)r[i].push([T+(n+1)*dt,...p]);}));
  const act=g.act.map((a,i)=>({...a,r:r[i]}));return{...g,act,pel,dura:plan.dura,fin:plan.fin,golero:plan.golero||null,toques:plan.toques||[],estira:[...(g.estira||[]).filter(q=>q.t<T),...(plan.estira||[])],extra:[...(g.extra||[]).filter(q=>q.t<T),...(plan.extra||[])],aparta:T,ev:plan.ev};
}
// lo que ya pasó hasta que se congela, más el tramo que está en juego
function antes(F,i,tk){const P=F.g.pel,o=[];for(const s of P){if(s.t0>=tk-.010)break;const dueñ=s.lleva;if(s.t1<=F.T+.010){o.push({...s});continue;}if(dueñ!=null){o.push({...s,t1:tk});break;}o.push({...s});if(s.pie===i&&s.t0>=F.T-.050){o.pop();break;}const q=P[P.indexOf(s)+1];if(q&&q.lleva!=null&&s.t1<tk-.010){o.push({...q,t1:tk});break;}if(s.t1>=tk-.010)break;}const u=o[o.length-1];if(u)u.t1=tk;return o;}
/* --- un remate, de quien sea --- */
function remate(F,W,i,p,tk,que,cab,pica){
  const{R,A}=F,ro=F.riv.concat(F.mios),k=F.gk,D=hy(p[0],p[1]),vel=pica?11.500:cab?15:cl(20+D*.260,21,27),u=uni([0,0],p),gd=cl(D*.085+.500,.900,W.sale?6:3),G=W.gk||mas([0,0],u,gd),pel=[],o={};G[0]=Math.min(G[0],-.500);const tG=Math.max(F.T+.250,tk-.050);if(!W.gkFijo){const l=alc(A[k],G,tG-F.T);G[0]=l[0];G[1]=l[1];}
  const llega=a=>tk+Math.max(.200,dis(p,a)/vel),en=(y,x=G[0])=>[x,y];(W.wp[k]??=[]);if(!W.gkFijo)W.wp[k].push([tG,G[0],G[1],[0,0]]);
  if(que==='tapa'){const L=A.filter(a=>a.eq!==A[i].eq&&!a.arq&&!W.wp[a.i]),c=L.map(a=>{const d=cl(((a.p[0]-p[0])*-u[0]+(a.p[1]-p[1])*-u[1]),1.900,6),q=mas(p,u,-d);return{a,q,e:dis(a.p,q)/Math.max(.350,tk-F.T+.100)};}).sort((x,y)=>x.e-y.e)[0];if(c&&c.e<4.600){const q=c.q,t=tk+dis(p,q)/vel;W.wp[c.a.i]=[[t-.020,q[0]+u[0]*-.300,q[1]+u[1]*-.300,[0,0]],[t+.600,q[0],q[1]]];const s=R()<.500?1:-1,z=[q[0]-5*u[0]*-1*.600-u[1]*s*6,q[1]+3*u[1]*.600+u[0]*s*6,0];pel.push({t0:tk,t1:t,pie:i,a:[q[0],q[1],.350],alto:0,cab},{t0:t,t1:t+1.300,a:[Math.min(z[0],-2),z[1],0],alto:.500,fr:1.500});W.toques.push({t,i:c.a.i,que:'tapa'});return{pel,fin:'tapado',t,quien:c.a.i,golero:null};}que='ataja';}
  const lad=R()<.5?1:-1;if(que==='afuera'&&p[0]>-4&&Math.abs(p[1])<=3.500)que='ataja';
  if(que==='gol'){let y=pica?mz(-1.200,1.200,R()):[-1,1].map(s=>s*mz(2.200,3.100,R())).sort((a,b)=>Math.abs(b-G[1]*1)-Math.abs(a-G[1]*1))[0];const z=pica?.500:cab?mz(.300,1.600,R()):R()<.550?mz(.150,.600,R()):mz(1,1.950,R()),a=[1.700,y,z],t1=llega(a);const tg=tk+(t1-tk)*cl((G[0]-p[0])/(a[0]-p[0])),yg=mz(p[1],y,cl((G[0]-p[0])/(a[0]-p[0])));
    pel.push({t0:tk,t1,pie:i,a,alto:pica?1.230*(t1-tk)**2+1.300:cab?0:z>.9?.300:0,cab},{t0:t1,t1:t1+.260,a:[1.450,y*.960,0]},{t0:t1+.260,t1:t1+1.200,a:[.950,y*.880,0],fr:2});return{pel,fin:'gol',t:t1,golero:{i:k,t:tg,lado:yg<G[1]?'izq':'der',alto:cl(z/2),hace:Math.abs(yg-G[1])>.600?'vuela':'nada',saca:false}};}
  if(que==='ataja'){const par=R()<.340||D>24&&R()<.500,dy=par?mz(-.450,.450,R()):lad*mz(1.350,2.150,R());let y=cl(G[1]+dy,-3.300,3.300);const x=G[0]-.100,z=par?mz(.500,1.300,R()):mz(.200,1.500,R()),a=[x-(par?.800:0),y,z],t1=llega(a),ret=par||R()<.450;pel.push({t0:tk,t1,pie:i,a,alto:0,cab});if(ret)pel.push({t0:t1,t1:t1+2.400,lleva:k});else pel.push({t0:t1,t1:t1+1.300,a:[-4.500,Math.sign(y||lad)*10,0],alto:.500,fr:1.500});return{pel,fin:'atajado',t:t1,ret,golero:{i:k,t:t1,lado:Math.abs(y-G[1])<.700?'centro':y<G[1]?'izq':'der',alto:cl(z/2),hace:par?'ataja parado':'vuela',saca:true}};}
  const ce=cl((9+p[0])/7),fil=p[0]>-4.500&&Math.abs(p[1])>3,alt=!fil&&R()<.330,y=alt?mz(-2.800,2.800,R()):(fil?Math.sign(p[1]):lad)*(mz(4.300,6,R())+ce*1.800),zl=alt?mz(2.950,3.500,R())+ce*.900:mz(.200,1.900,R()),f=Math.min(1,3.800/Math.max(1,-p[0])),z0=cab?2.300:.250,a=fil?[1.300,Math.sign(p[1])*mz(5.200,6.200,R()),mz(.300,1.500,R())]:[-p[0]*f,y+(y-p[1])*f,Math.max(.150,zl+(zl-z0)*f)],t1=llega(a);pel.push({t0:tk,t1,pie:i,a,alto:0,cab},{t0:t1,t1:t1+1.100,a:[Math.max(a[0]+2.500,6.200),a[1]*1.080,0],fr:1.500});return{pel,fin:'afuera',t:t1,alt,golero:{i:k,t:t1-.100,lado:y<G[1]?'izq':'der',alto:.400,hace:!alt&&Math.abs(y)<5?'vuela':'nada',saca:false}};
}
// el que hizo el gol corre a festejar y los compañeros van con él
function festejo(F,W,i,p,t){W.wp[i]=(W.wp[i]||[]).filter(w=>w[0]<t+.100);const{A}=F,s=p[1]>=0?1:-1,v=uni(p,[-9,s*22]),q=mas(p,v,8.500);(W.wp[i]??=[]).push([t+.250,...mas(p,v,.700)],[t+2.200,q[0],q[1]]);let n=0;A.filter(a=>a.eq===A[i].eq&&!a.arq&&a.i!==i).forEach(a=>{const an=n++*2.100+.900,z=[q[0]-1.900+Math.cos(an)*1.500-1.200,q[1]-s*1.400+Math.sin(an)*1.700],W0=W.wp[a.i]||[],l=W0.length?W0[W0.length-1]:[F.T,...a.p],d=dis([l[1],l[2]],z),h=Math.max(.8,t+2.300-Math.max(l[0],t));const k=Math.min(1,6.200*h/d);(W.wp[a.i]??=[]).push([Math.max(l[0]+.300,t+2.350),...med([l[1],l[2]],z,k)]);});}
const ultimo=(l,f)=>{for(let i=l.length-1;i>=0;i--)if(f(l[i]))return i;return -1;};
const nuevo=()=>({wp:{},toques:[],estira:[],extra:[]});
const des=(F,W,t)=>W; // (lugar para ajustes)
// después de recibir o de quedar libre: control y remate, o sigue
function define(F,W,i,q,t,xw,pel,cont){
  const{R}=F,tk=t+(cont??.800),D=hy(q[0],q[1]),u=uni(q,[0,0]),p=mas(q,u,Math.min(3,D*.180));(W.wp[i]??=[]).push([tk,p[0],p[1],[u[0]*3.500,u[1]*3.500]],[tk+.500,...mas(p,u,1.100)]);pel.push({t0:t,t1:tk,lleva:i});
  const que=R()<xw?'gol':R()<.620?'ataja':R()<.700?'afuera':'tapa',m=remate(F,W,i,p,tk,que);pel.push(...m.pel);if(m.fin==='gol')festejo(F,W,i,p,m.t);return{...m,tk,p};
}
const patea=(F,W,i,tk,dir,v0=3.300)=>{const a=F.A[i],T=F.T,h=tk-T,u=uni(a.p,dir),v=hy(...a.v)>.5?a.v:[u[0]*2,u[1]*2],m=[v[0]*.450+u[0]*v0*.600,v[1]*.450+u[1]*v0*.600],p=[a.p[0]+m[0]*h,a.p[1]+m[1]*h];(W.wp[i]??=[]).push([tk,p[0],p[1],[u[0]*3.400,u[1]*3.400]],[tk+.450,...mas(p,u,1)]);return p;};
const N=a=>a&&a.nom?a.nom:'';
const cierre=(F,W,pel,o)=>corre(F,{...W,pel,...o});
const RES=(F,i,sale,x)=>({op:i,sale,gol:0,autor:null,asist:null,tarjeta:null,pier:-3,...x});

/* ===== lo que sigue, con la pelota ===== */
function sigueAta(F,i,sale){
  const o=F.op[i],{A,T,yo,R}=F,W=nuevo(),Y=A[yo],po=F.po,pr=po.prim,tk=pr?po.t:Math.max(T+.640,po.t+.580),pel=antes(F,yo,tk);let p;
  const fija=()=>{if(pr){p=F.py;const u=uni(p,o.a||[0,0]);W.wp[yo]=[[tk,p[0],p[1],[u[0]*2,u[1]*2]],[tk+.450,...mas(p,u,.700)]];}else p=patea(F,W,yo,tk,o.a||[0,0]);return p;};
  if(o.k==='tiro'){fija();const x=R(),que=sale?'gol':x<.520?'ataja':x<.830?'afuera':'tapa',m=remate(F,W,yo,p,tk,que,F.cab?1:0,o.pica);pel.push(...m.pel);if(sale)festejo(F,W,yo,p,m.t);
    const g=cierre(F,W,pel,{dura:m.t+(sale?2.600:1.900),ev:m.t,fin:m.fin,golero:m.golero}),k=N(A[F.gk]);
    return{g,r:RES(F,i,sale,sale?{gol:1,autor:'yo',tit:`¡Gol de ${Y.nom}!`,tx:o.pica?'La picaste por arriba del arquero':F.et?'Definiste como los grandes':F.cab?'De cabeza, imposible para el arquero':hy(...p)>20?'Un golazo de afuera del área':'Definiste como los grandes',ic:'gol',nota:1.400,tec:4,hin:7}:m.fin==='atajado'?{tit:k?'La sacó '+k:'La sacó el arquero',tx:m.ret?'Se la quedó en las manos':'Pegó bien, pero llegó',ic:'mal',nota:-.050,tec:0,hin:1}:m.fin==='tapado'?{tit:'Te la taparon',tx:`${N(A[m.quien])||'El defensa'} puso el cuerpo`,ic:'mal',nota:-.150,tec:-1,hin:-1}:{tit:m.alt?'Por arriba':'Se fue afuera',tx:m.alt?'La mandaste a la tribuna':'Pasó cerca del palo',ic:'afuera',nota:-.200,tec:-1,hin:-1})};}
  if(['pase','filtra','cambio','centro'].includes(o.k)){
    const M=A[o.m],Rr=o.R,air=o.k==='centro'||o.k==='cambio';o.a=[Rr[0],Rr[1]];fija();const d=dis(p,Rr),tp=tapan(F,p,Rr,F.riv),alza=air||tp<.700&&d>13,v=alza?cl(9.500+d*.270,12,19):cl(9.500+d*.300,10.500,19),t1=tk+Math.max(alza?.950:.350,d/v),h=alza?1.230*(t1-tk)**2:0,zc=o.k==='centro'?2.150:0;
    if(sale){const l=dis(M.p,Rr),q=alc(M,Rr,t1-T),u=uni(M.p,q);
      // te la devuelve: la pared
      if(F.enc&&o.k!=='centro'&&o.k!=='cambio'&&F.et<2&&hy(p[0],p[1])<42&&R()<.550){const t2=t1+.420,go=uni(p,[-7,p[1]*.300]);let S=null;for(const l of[9,7,5.500])for(const k of[0,-.500,.500]){const c=Math.cos(k),s=Math.sin(k),z=[Math.min(-6,p[0]+(go[0]*c-go[1]*s)*l),cl(p[1]+(go[0]*s+go[1]*c)*l,-31,31)],d3=dis(q,z),t3=Math.max(t2+Math.max(.450,d3/12.500),tk+.100+tarda({p,v:[u[0]*2.500,u[1]*2.500]},z)),li=Math.min(...F.riv.map(r=>dis(r.p,z))),v=Math.min(li,5)+Math.min(tapan(F,q,z,F.riv),1.500)*1.500+l*.150-Math.max(0,t3-t2-1.500)*3;if(d3>4&&(!S||v>S.v))S={z,t3,v};}
        if(S&&S.v>2.500){W.wp[o.m]=[[t1,q[0],q[1],[u[0]*2,u[1]*2]],[t2+.500,...mas(q,uni(q,S.z),1)]];W.wp[yo].splice(1);const w=uni(S.z,[-5,S.z[1]*.300]);W.wp[yo].push([S.t3,S.z[0],S.z[1],[w[0]*5,w[1]*5]],[S.t3+.550,...mas(S.z,w,2.700)],[S.t3+1.500,...mas(S.z,w,Math.min(6,hy(...S.z)*.450))]);
          pel.push({t0:tk,t1,pie:yo,a:[q[0],q[1],0],alto:h},{t0:t1,t1:t2,lleva:o.m},{t0:t2,t1:S.t3,pie:o.m,a:[S.z[0],S.z[1],0],alto:0},{t0:S.t3,t1:S.t3+1.600,lleva:yo});
          return{cad:{t:S.t3+.500,tx:`${N(M)||'Tu compañero'} te la devuelve`},g:cierre(F,W,pel,{dura:S.t3+1.500,fin:'sigue'}),r:RES(F,i,true,{tit:'La pared salió',tx:`${N(M)||'Tu compañero'} te la devolvió`,ic:'bien',nota:.300,tec:3,hin:2})};}}
W.wp[o.m]=[[t1,q[0],q[1],[u[0]*Math.min(5,l/(t1-T)),u[1]*Math.min(5,l/(t1-T))]]];
      if(o.k==='centro'){const ru=R(),que=ru<o.g?'gol':ru<.700?'ataja':'afuera';pel.push({t0:tk,t1,pie:yo,a:[q[0],q[1],zc],alto:h});W.wp[o.m].push([t1+.450,...mas(q,uni(q,[0,0]),.900)]);const m=remate(F,W,o.m,q,t1,que,1);pel.push(...m.pel);const go=m.fin==='gol';if(go)festejo(F,W,o.m,q,m.t);
        return{g:cierre(F,W,pel,{dura:m.t+(go?2.600:1.800),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,true,go?{gol:1,autor:o.m,asist:'yo',tit:'¡Qué centro!',tx:`Gol de ${N(M)||'tu compañero'}, de cabeza`,ic:'gol',nota:1,tec:5,hin:5}:{tit:'Gran centro',tx:m.fin==='atajado'?`${N(M)||'Tu compañero'} cabeceó y la sacó el arquero`:`${N(M)||'Tu compañero'} la cabeceó afuera`,ic:'bien',nota:.350,tec:3,hin:2})};}
      pel.push({t0:tk,t1,pie:yo,a:[q[0],q[1],0],alto:h});
      if(o.g>0){const m=define(F,W,o.m,q,t1,o.g,pel,.700),go=m.fin==='gol';return{g:cierre(F,W,pel,{dura:m.t+(go?2.600:1.800),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,true,go?{gol:1,autor:o.m,asist:'yo',tit:`¡Qué pase, ${Y.nom}!`,tx:`Gol de ${N(M)||'tu compañero'}`,ic:'gol',nota:1,tec:5,hin:5}:{tit:'Muy buen pase',tx:m.fin==='atajado'?`Le sacaron el gol a ${N(M)||'tu compañero'}`:`${N(M)||'Tu compañero'} no la pudo meter`,ic:'bien',nota:.350,tec:3,hin:2})};}
      const u2=uni(q,[-14,q[1]*.700]);W.wp[o.m].push([t1+1,...mas(q,u2,4.200)],[t1+2.100,...mas(q,u2,8.500)]);pel.push({t0:t1,t1:t1+2,lleva:o.m});return{g:cierre(F,W,pel,{dura:t1+1.900,fin:'sigue'}),r:RES(F,i,true,{tit:o.k==='cambio'?'Qué cambio de frente':'Bien jugada',tx:`${N(M)||'Tu compañero'} sigue la jugada`,ic:'bien',nota:.300,tec:3,hin:1})};}
    // la cortan
    if(o.k==='centro'){const c=F.riv.map(r=>({r,q:mas([Rr[0],Rr[1]],uni([Rr[0],Rr[1]],p),.900)})).sort((a,b)=>dis(a.r.p,a.q)-dis(b.r.p,b.q))[0],q=c.q,z=alc(c.r,q,t1-T);W.wp[c.r.i]=[[t1,z[0],z[1]],[t1+.700,...mas(z,uni([0,0],z),1.200)]];W.wp[o.m]=[[t1,...mas(z,uni(z,M.p),1.500)]];const s=p[1]>=0?1:-1,a2=[-24,-s*mz(4,15,R()),0];pel.push({t0:tk,t1,pie:yo,a:[z[0],z[1],zc],alto:h},{t0:t1,t1:t1+1.450,pie:c.r.i,cab:1,a:a2,alto:1.500},{t0:t1+1.450,t1:t1+2.300,a:[-31,-s*17,0],fr:1.500});
      return{g:cierre(F,W,pel,{dura:t1+2.100,ev:t1,fin:'despeje'}),r:RES(F,i,false,{tit:'La rechazaron',tx:`${N(c.r)||'El defensa'} ganó de arriba`,ic:'mal',nota:-.150,tec:-1,hin:-1})};}
    const c=F.riv.map(r=>{const u=uni(p,Rr),k=cl((r.p[0]-p[0])*u[0]+(r.p[1]-p[1])*u[1],Math.min(3.500,d*.450),d*.920),q=mas(p,u,k),t=tk+k/v;return{r,q,t,e:tarda(r,q)-(t-T)};}).sort((a,b)=>a.e-b.e)[0],q=c.e>.300?med(p,Rr,.880):c.q,tc=c.e>.300?t1:c.t,u=uni([0,0],q);
    const ti=Math.max(tc,T+tarda(c.r,q));W.wp[c.r.i]=[[ti,q[0],q[1],[u[0]*2,u[1]*2]],[ti+1,...mas(q,u,3.600)],[ti+2,...mas(q,u,8)]];pel.push({t0:tk,t1:ti,pie:yo,a:[q[0],q[1],0],alto:0},{t0:ti,t1:ti+2,lleva:c.r.i});
    return{g:cierre(F,W,pel,{dura:ti+1.800,ev:ti,fin:'quite'}),r:RES(F,i,false,{tit:'Te la cortaron',tx:`${N(c.r)||'El defensa'} leyó el pase`,ic:'mal',nota:-.250,tec:-2,hin:-1})};}
  // gambeta, pique, pararla o aguantarla
  const D0=o.r!=null?A[o.r]:null,t0=Math.max(T,po.t),ini=pr?F.py:Y.p,go=uni(ini,[-4,ini[1]*.350]);
  if(o.k==='arq'){const G0=alc(D0,mas(ini,uni(ini,[0,0]),Math.min(3.800,hy(...ini)*.450)),.800),s=[1,-1].map(s=>({s,q:mas(G0,[-go[1]*s,go[0]*s],2.100)})).sort((a,b)=>Math.abs(b.q[1])>Math.abs(a.q[1])?-1:1)[0],t1=T+cl(Math.max(dis(ini,s.q)/4.600,tarda(Y,s.q)),.850,2.200),P0=antes(F,yo,t1+.550);W.gkFijo=1;
    if(sale){const z=[Math.min(-1.800,s.q[0]+1.700),s.q[1]*.900],gol=R()<o.g;W.gk=mas(G0,uni(G0,ini),.300);W.wp[o.r]=[[t1-.100,G0[0],G0[1],[0,0]]];W.wp[yo]=[[t1,s.q[0],s.q[1],[go[0]*4.500,go[1]*4.500]],[t1+.550,z[0],z[1],[2,0]],[t1+1.100,Math.min(-1,z[0]+.700),z[1]]];
      const tk2=t1+.550,sy=Math.sign(z[1])||1,m=gol?remate(F,W,yo,z,tk2,'gol'):{fin:'afuera',t:tk2+.400,pel:[{t0:tk2,t1:tk2+.400,pie:yo,a:[1.600,sy*5.200,.300],alto:0},{t0:tk2+.400,t1:tk2+1.300,a:[5.500,sy*7.500,0],fr:1.500}]};W.extra.push({i:o.r,k:'barre',t:t1+.050,a:mas(G0,uni(G0,s.q),3)});P0.push(...m.pel);if(m.fin==='gol')festejo(F,W,yo,z,m.t);const ok=m.fin==='gol';
      return{g:cierre(F,W,P0,{dura:m.t+(ok?2.600:1.900),ev:m.t,fin:m.fin}),r:RES(F,i,true,ok?{gol:1,autor:'yo',tit:`¡Gol de ${Y.nom}!`,tx:'Dejaste al arquero tirado y la empujaste',ic:'gol',nota:1.600,tec:4,hin:9}:{tit:'¡No se puede creer!',tx:'Pasaste al arquero y la tiraste afuera',ic:'afuera',nota:-.200,tec:-2,hin:-2})};}
    const te=t1-.150,q=mas(G0,uni(G0,ini),1.300);W.wp[yo]=[[te,q[0],q[1],[go[0]*2,go[1]*2]],[te+.900,...mas(q,go,1)]];W.wp[o.r]=[[te,G0[0],G0[1],[0,0]]];const P1=antes(F,yo,te),b=mas(G0,uni(G0,q),.500);P1.push({t0:te,t1:te+2,lleva:o.r});W.extra.push({i:o.r,k:'manos',t:te,p:[b[0],b[1],.250]});
    return{g:cierre(F,W,P1,{dura:te+1.900,ev:te,fin:'atajado'}),r:RES(F,i,false,{tit:'Te la sacó el arquero',tx:`${N(D0)||'El arquero'} se te tiró a los pies`,ic:'mal',nota:-.200,tec:-1,hin:-1})};}
  if(o.k==='aguanta'){const u=uni([0,0],ini),q=mas(ini,u,2.500),M=F.mios.slice().sort((a,b)=>dis(a.p,ini)-dis(b.p,ini))[0],tp=T+1.300;W.wp[yo]=[[tp,q[0],q[1],[0,0]],[tp+.500,...mas(q,uni(q,M.p),.900)]];const P0=antes(F,yo,tp);if(sale){const z=mas(M.p,uni(M.p,ini),1.500),t1=tp+Math.max(.350,dis(q,z)/11);W.wp[M.i]=[[t1,z[0],z[1]],[t1+1.500,...mas(z,uni(z,[-20,0]),4)]];P0.push({t0:tp,t1,pie:yo,a:[z[0],z[1],0],alto:0},{t0:t1,t1:t1+1.600,lleva:M.i});return{g:cierre(F,W,P0,{dura:t1+1.500,fin:'sigue'}),r:RES(F,i,true,{tit:'La cuidaste bien',tx:'Tu equipo sigue con la pelota',ic:'bien',nota:.200,tec:3,hin:0})};}
    const c=F.riv.slice().sort((a,b)=>dis(a.p,q)-dis(b.p,q))[0];W.wp[c.i]=[[tp,...mas(q,uni(q,c.p),1)],[tp+1.500,...mas(q,uni([0,0],q),6)]];P0.push({t0:tp,t1:tp+.350,a:[...mas(q,uni([0,0],q),1.500),0],alto:0,fr:1.300},{t0:tp+.350,t1:tp+1.900,lleva:c.i});W.estira.push({i:c.i,t:tp,p:[...q,0]});return{g:cierre(F,W,P0,{dura:tp+1.800,ev:tp,fin:'quite'}),r:RES(F,i,false,{tit:'Te la sacaron',tx:`${N(c)||'El defensa'} te ganó la posición`,ic:'mal',nota:-.250,tec:-2,hin:-1})};}
  let pp;const tc=pr?po.t+.010:null;if(pr){pp=F.g.pel.filter(s=>s.t0<po.t-.010).map(s=>({...s}));pp[pp.length-1].t1=po.t;const a=pp[pp.length-1];a.a=[ini[0],ini[1],0];W.wp[yo]=[[po.t,ini[0],ini[1],[go[0]*2,go[1]*2]]];}
  // si venía para otro lado, sale por el costado por el que tiene que girar menos
  const vY=veR(Y.r,t0),cz=(a,b)=>a[0]*b[1]-a[1]*b[0],vuel=hy(...vY)>1&&(vY[0]*go[0]+vY[1]*go[1])<.300*hy(...vY)?Math.sign(cz(vY,go)):0;
  const de=D0?enR(D0.r,t0+.2):mas(ini,go,4),lad=[1,-1].map(s=>{const q=mas(mas(de,go,.3),[-go[1]*s,go[0]*s],1.900);return{s,q,v:Math.min(...F.riv.filter(r=>r!==D0).map(r=>dis(r.p,q)),6)-Math.abs(q[1])*.040-Math.max(0,q[0]+3)*3-(vuel&&cz(vY,[q[0]-ini[0],q[1]-ini[1]])*vuel<0?4*Math.abs(vuel):0)};}).sort((a,b)=>b.v-a.v)[0],pas=lad.q,t1=t0+cl(Math.max(dis(ini,pas)/4.800,tarda({p:ini,v:veR(Y.r,t0)},pas)),.600,2);
  if(D0){const l=alc(D0,mas(pas,uni(pas,D0.p),1.350),t1-T);W.wp[D0.i]=[[t1,l[0],l[1],[0,0]],[t1+.900,...mas(l,go,-.500)]];}
  const xy=mas(pas,uni(pas,[-5,pas[1]*.300]),sale?3.800:.300);
  if(sale){W.wp[yo]=(W.wp[yo]||[]).concat([[t1,pas[0],pas[1],[go[0]*4.800,go[1]*4.800]]]);if(D0)W.estira.push({i:D0.i,t:t1-.020,p:[...mas(pas,uni(pas,W.wp[D0.i][0].slice(1,3)),.500),0]});const P0=pr?pp:antes(F,yo,t1);
    if(F.enc&&F.et<2){const l=P0[P0.length-1],lj=hy(xy[0],xy[1])>25,u=uni(pas,[-7,pas[1]*.350]),t2=t1+(lj?.950:.620),z=mas(pas,u,lj?5.200:Math.min(3.800,Math.max(1.500,hy(...pas)-9)));W.wp[yo].push([t2,z[0],z[1],[u[0]*(lj?5:3.800),u[1]*(lj?5:3.800)]],[t2+1.100,...mas(z,u,Math.min(4.500,hy(...z)*.350))]);if(l&&l.lleva===yo)l.t1=t2+1.300;else P0.push({t0:P0.length?P0[P0.length-1].t1:0,t1:t2+1.300,lleva:yo});
      return{cad:{t:t2,pas:o.r},g:cierre(F,W,P0,{dura:t2+1.200,fin:'sigue'}),r:RES(F,i,true,{tit:D0?`Dejaste en el camino a ${N(D0)||'tu marcador'}`:'Te fuiste solo',tx:'Quedaste bien parado',ic:'bien',nota:.350,tec:1,hin:4})};}
    const lejos=hy(xy[0],xy[1])>25||!o.g;if(lejos){const t2=t1+1.900,u=uni(pas,[-8,pas[1]*.600]);W.wp[yo].push([t1+.900,...mas(pas,u,5)],[t2,...mas(pas,u,10.500)]);const l=P0[P0.length-1];if(l&&l.lleva===yo)l.t1=t2;else P0.push({t0:P0.length?P0[P0.length-1].t1:0,t1:t2,lleva:yo});return{g:cierre(F,W,P0,{dura:t2-.100,fin:'sigue'}),r:RES(F,i,true,{tit:D0?`Dejaste en el camino a ${N(D0)||'tu marcador'}`:'Te fuiste solo',tx:'Tu equipo queda muy bien parado',ic:'bien',nota:.450,tec:2,hin:4})};}
    const l=P0[P0.length-1];if(l&&l.lleva===yo)P0.pop();const t9=P0.length?P0[P0.length-1].t1:0;W.wp[yo].push([t1+.550,xy[0],xy[1]]);const m=define(F,W,yo,xy,t1+.550,o.g||.300,P0,.650);const ls=ultimo(P0,s=>s.lleva===yo);P0[ls].t0=t9;const go2=m.fin==='gol';
    return{g:cierre(F,W,P0,{dura:m.t+(go2?2.600:1.900),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,true,go2?{gol:1,autor:'yo',tit:`¡Gol de ${Y.nom}!`,tx:D0?`Dejaste atrás a ${N(D0)||'tu marcador'} y definiste`:'Te fuiste solo y definiste',ic:'gol',nota:1.500,tec:4,hin:8}:{tit:'Qué jugada',tx:m.fin==='atajado'?'Pasaste, pero la sacó el arquero':m.fin==='tapado'?'Pasaste y te la taparon al final':'Pasaste y la tiraste afuera',ic:'bien',nota:.350,tec:1,hin:4})};}
  const c=D0||F.riv.slice().sort((a,b)=>tarda(a,pas)-tarda(b,pas))[0];let te=t1-.080,q=mas(pas,uni(pas,ini),.900);for(let k=0;k<30&&tarda(c,mas(q,go,1.150))>te-T;k++){te+=.080;q=mas(q,go,.300);}const P0=pr?pp:antes(F,yo,te);W.wp[yo]=(W.wp[yo]||[]).concat([[te,q[0],q[1],[go[0]*2.500,go[1]*2.500]],[te+.900,...mas(q,go,1.300)]]);const u=uni([0,0],pas),cq=mas(q,go,1.150);if(cq[0]>-1.400)cq[0]=-1.400;W.wp[c.i]=[[te,cq[0],cq[1],[0,0]],[te+.500,...mas(cq,u,1)],[te+2,...mas(cq,u,7)]];
  if(pr)P0.push({t0:P0[P0.length-1].t1,t1:te,lleva:yo});P0.push({t0:te,t1:te+.420,a:[...mas(cq,u,2),0],alto:0,fr:1.300},{t0:te+.420,t1:te+2,lleva:c.i});W.estira.push({i:c.i,t:te,p:[...mas(q,go,.800),0]});
  return{g:cierre(F,W,P0,{dura:te+1.900,ev:te,fin:'quite'}),r:RES(F,i,false,{tit:'Te la sacó'+(N(c)?' '+N(c):' el defensa'),tx:'Quisiste pasar y no pudiste',ic:'mal',nota:-.250,tec:-2,hin:-1})};
}

/* ===== defendiendo ===== */
function opDef(F){
  const{A,yo}=F,c=dueno(F),C=A[c],Y=A[yo];F.c=c;const p=C.p,d=dis(Y.p,p),L=[],x=xg(p);F.xc=x;
  const X=F.riv.filter(r=>r.i!==c).map(m=>({m,v:xg(mas(m.p,uni(m.p,[-6,0]),4))*1.500-Math.max(0,dis(m.p,p)-24)*.020})).sort((a,b)=>b.v-a.v)[0];F.pel=X?X.m:null;
  L.push(op('traba',C.nom?'Trabar a '+C.nom:'Salirle a trabar','def',F.pro('def',(F.et?.700:.350)-Math.max(0,d-3)*.050),{ic:'trabar',c:'#FF8A80',qn:'quite',gc:.360}));
  if(X)L.push(op('tapa',X.m.nom?'Tapar el pase a '+X.m.nom:'Tapar el pase','def',F.pro('def',.700,(F.Q('vel')-F.Q('def'))*.250),{ic:'tapar',c:'#F7D259',m:X.m.i,qn:'marca',gc:.420}));
  if(F.et||d<9&&F.R()<.750)L.push(op('barre','Tirarte al piso','fis',F.pro('fis',.050,(F.Q('def')-F.Q('fis'))*.500),{ic:'barrida',c:'#7CCBF7',ama:1,gc:.200}));else L.push(op('espera','Aguantarlo sin entrar','fis',F.pro('fis',.550,(F.Q('def')-F.Q('fis'))*.500),{ic:'linea',c:'#7CCBF7',gc:.360}));
  while(L.length<3)L.push(op('espera','Aguantarlo sin entrar','fis',F.pro('fis',.550),{ic:'linea',c:'#7CCBF7',gc:.360}));return L.slice(0,3);
}
// el rival siguió: termina en remate suyo. gana: si entra
function peligro(F,W,i,q,t,pel,xw,cont){const m=define(F,W,i,q,t,xw,pel,cont);return m;}
function sigueDef(F,i,sale){
  const o=F.op[i],{A,T,yo,R,c}=F,W=nuevo(),Y=A[yo],C=A[c],po=posee(F,c),t0=Math.max(T,po.t),dv=C.v,go=uni(C.p,[-5,C.p[1]*.350]),n=N(C)||'el rival';
  let fre=1;const camina=t=>{const v=hy(...dv),k=fre*Math.min(4.800,Math.max(3,v)),h=t-T,w=[dv[0]*.500+go[0]*k*.500,dv[1]*.500+go[1]*k*.500];return[C.p[0]+w[0]*h,C.p[1]+w[1]*h];};
  const contra=(tq,q,xx)=>{ // el rival quedó con ventaja
    const D=hy(q[0],q[1]),P0=antes(F,c,tq);const l=P0[P0.length-1];if(l&&l.lleva===c)P0.pop();const t9=P0.length?P0[P0.length-1].t1:0;const u=uni(q,[-5,q[1]*.300]),av=cl(D-17,1.500,9),z=mas(q,u,av),t2=tq+Math.max(.500,av/5.600);W.wp[c].push([t2,z[0],z[1]]);const m=define(F,W,c,z,t2,xx,P0,.600),k=ultimo(P0,s=>s.lleva===c);P0[k].t0=t9;return{m,P0};};
  const malo=(m,extra)=>m.fin==='gol'?{gol:-1,autor:c,tit:`Gol de ${n}`,ic:'gol-',nota:-.700,tec:-4,hin:-4,...extra}:{tit:m.fin==='atajado'?'Te salvó el arquero':m.fin==='tapado'?'La taparon justo':'Se salvaron',ic:'mal',nota:-.300,tec:-2,hin:-2,...extra};
  const salgo=(q,t)=>{const s=q[1]>=0?1:-1,u=uni(q,[-30,s*18]);return[[t+.900,...mas(q,u,3.600)],[t+2.100,...mas(q,u,9)]];};
  if(o.k==='traba'||o.k==='barre'){const bar=o.k==='barre',tq=(()=>{for(;;){let t=t0+(bar?.750:.600);while(t<t0+1.600&&tarda(Y,mas(camina(t),uni(camina(t),Y.p),1))>t-T)t+=.050;if(t<t0+1.590||fre<.350)return t;fre-=.150;}})();
    if(sale){const q=camina(tq),b=mas(q,go,.950),z=mas(b,uni(b,Y.p),bar?1.500:.950),y=alc(Y,z,tq-T);W.wp[c]=[[tq,q[0],q[1],[go[0]*3,go[1]*3]],[tq+.800,...(bar?mas(mas(q,go,.250),uni(b,q),.200):mas(q,go,1.700))]];const P0=antes(F,c,tq);
      if(bar){W.wp[yo]=[[tq,y[0],y[1]]];W.vic=c;W.extra.push({i:yo,k:'barre',t:tq,a:b});const s=b[1]>=0?1:-1,a=[Math.min(-1.500,b[0]-1),b[1]+s*9,0],M=F.mios.slice().sort((p,r)=>dis(p.p,a)-dis(r.p,a))[0];P0.push({t0:tq,t1:tq+1.500,a,alto:.150,fr:1.600});W.wp[M.i]=[[tq+1.700,...alc(M,mas(a,uni(a,M.p),.700),tq+1.700-T)]];return{g:cierre(F,W,P0,{dura:tq+2.400,ev:tq+.300,fin:'quite'}),r:RES(F,i,true,{tit:'¡Qué barrida!',tx:`Le sacaste la pelota limpia a ${n}`,ic:'bien',nota:.650,tec:4,hin:6,pier:-5})};}
      W.wp[yo]=[[tq,y[0],y[1],[0,0]],...salgo(y,tq+.300)];const u=uni(y,[-30,(y[1]>=0?1:-1)*18]);P0.push({t0:tq,t1:tq+.450,a:[...mas(b,u,2.200),0],alto:0,fr:1.300},{t0:tq+.450,t1:tq+2.300,lleva:yo});W.estira.push({i:yo,t:tq,p:[...b,0]});return{g:cierre(F,W,P0,{dura:tq+2.200,ev:tq,fin:'quite'}),r:RES(F,i,true,{tit:'¡Se la sacaste!',tx:`Le ganaste a ${n} y salís jugando`,ic:'bien',nota:.550,tec:4,hin:4})};}
    const lad=(Y.p[1]>C.p[1]?-1:1),q0=camina(tq),pa=mas(q0,[-go[1]*lad,go[0]*lad],1.300),b=mas(q0,go,.500);
    if(bar&&R()<.550){ // falta: llega tarde y lo baja
      const y=mas(q0,uni(q0,Y.p),.950);W.wp[c]=[[tq,q0[0],q0[1],[go[0]*4,go[1]*4]]];W.wp[yo]=[[tq,...alc(Y,y,tq-T)]];const P0=antes(F,c,tq);W.extra.push({i:yo,k:'barre',t:tq,a:q0},{i:c,k:'cae',t:tq+.030});P0.push({t0:tq,t1:tq+1.300,a:[...mas(q0,go,5),0],alto:0,fr:1.700},{t0:tq+1.300,t1:tq+2.700,a:[...mas(q0,go,5.050),0],alto:0,fr:1});
      const am=R()<.800,gf=cierre(F,W,P0,{dura:tq+2.500,ev:tq,fin:'falta'});for(const q of gf.pel)if(q.a&&q.t1>tq&&q.a[0]>-.9)q.a=[-.9,...q.a.slice(1)]; // con la falta cobrada, la pelota suelta no llega a entrar
      return{g:gf,r:RES(F,i,false,{tit:am?'Falta y amarilla':'Falta',tx:`Llegaste tarde y bajaste a ${n}`,ic:'mal',nota:-.350,tec:-2,hin:-1,tarjeta:am?'am':null,pier:-5})};}
    const y=mas(pa,uni(pa,Y.p),1.200),yy=alc(Y,y,tq-T);W.wp[c]=[[tq,pa[0],pa[1],[go[0]*4.600,go[1]*4.600]]];W.wp[yo]=[[tq,yy[0],yy[1],[0,0]],[tq+1.600,...mas(yy,uni(yy,[-4,0]),4)]];if(bar)W.extra.push({i:yo,k:'barre',t:tq,a:b});else W.estira.push({i:yo,t:tq-.020,p:[...mas(pa,uni(pa,yy),.450),0]});
    const{m,P0}=contra(tq,pa,o.k==='barre'?.420:o.gc);return{g:cierre(F,W,P0,{dura:m.t+(m.fin==='gol'?2.300:1.700),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,false,malo(m,{tx:bar?`Pasaste de largo y ${n} siguió`:`${n[0].toUpperCase()+n.slice(1)} te dejó en el camino`}))};}
  if(o.k==='tapa'){const M=A[o.m],tk=Math.max(T+.700,t0+.600),Rr=recibe(F,C.p,M,'pase');W.wp[c]=[];const u=uni(C.p,Rr),h=tk-T,p=[C.p[0]+(dv[0]*.450+u[0]*1.900)*h,C.p[1]+(dv[1]*.450+u[1]*1.900)*h];W.wp[c]=[[tk,p[0],p[1],[u[0]*3.400,u[1]*3.400]],[tk+.450,...mas(p,u,1)]];const P0=antes(F,c,tk),d=dis(p,Rr),v=cl(9.500+d*.300,10.500,18);
    if(sale){const k=cl((Y.p[0]-p[0])*u[0]+(Y.p[1]-p[1])*u[1],Math.min(3.500,d*.400),d*.900);let q=mas(p,u,k),t=tk+k/v;if(tarda(Y,q)>t-T){let m=null;for(let e=.350;e<.930;e+=.050){const z=mas(p,u,d*e),s=Math.max(0,tarda(Y,z)-(tk+d*e/v-T))+e*.050;if(!m||s<m[0])m=[s,z,e];}q=m[1];t=Math.max(tk+d*m[2]/v,T+tarda(Y,q));}W.wp[yo]=[[t,q[0],q[1]],...salgo(q,t)];P0.push({t0:tk,t1:t,pie:c,a:[q[0],q[1],0],alto:0},{t0:t,t1:t+2.200,lleva:yo});return{g:cierre(F,W,P0,{dura:t+2.100,ev:t,fin:'quite'}),r:RES(F,i,true,{tit:'La leíste antes que nadie',tx:`Le cortaste el pase a ${N(M)||'su compañero'}`,ic:'bien',nota:.550,tec:5,hin:3})};}
    const t1=tk+Math.max(.400,d/v),y=mas(med(p,Rr,.600),[-u[1],u[0]],1.700*(((Y.p[0]-p[0])*-u[1]+(Y.p[1]-p[1])*u[0])>=0?1:-1));W.wp[yo]=[[tk+.550,...alc(Y,y,tk+.550-T),[0,0]]];W.wp[M.i]=[[t1,...alc(M,Rr,t1-T)]];P0.push({t0:tk,t1,pie:c,a:[W.wp[M.i][0][1],W.wp[M.i][0][2],0],alto:0});
    const q=[W.wp[M.i][0][1],W.wp[M.i][0][2]],D=hy(...q),av=cl(D-17,0,8);let tz=t1,z=q;if(av>1){z=mas(q,uni(q,[-5,q[1]*.300]),av);tz=t1+.250+av/5;W.wp[M.i].push([tz,z[0],z[1]]);}const m=define(F,W,M.i,z,tz,o.gc,P0,.700);const k=ultimo(P0,s=>s.lleva===M.i);P0[k].t0=t1;
    const mn=N(M)||'su compañero';return{g:cierre(F,W,P0,{dura:m.t+(m.fin==='gol'?2.300:1.700),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,false,{...malo(m,{tx:`El pase le llegó a ${mn}`}),...(m.fin==='gol'?{autor:M.i,tit:`Gol de ${mn}`}:{})})};}
  // aguantarlo: retrocede de frente, sin entrar
  let tq=t0+1.250;while(tq<t0+2.600&&tarda(Y,mas(camina(tq),uni(camina(tq),[0,0]),2.100))>tq-T)tq+=.050;const q=camina(tq),y=mas(q,uni(q,[0,0]),2.100);W.wp[c]=[[tq,q[0],q[1]]];W.wp[yo]=[[tq,...alc(Y,y,tq-T),[go[0]*1.500,go[1]*1.500]]];
  if(sale&&F.enc&&!F.et&&R()<.650){const P0=antes(F,c,tq+2.200),u=uni(q,[-6,q[1]*.500]);W.wp[c].push([tq+.700,...mas(q,u,1.200)],[tq+1.700,...mas(q,u,3)]);W.wp[yo].push([tq+.700,...mas(y,u,.900)],[tq+1.700,...mas(y,u,2.400)]);
    return{cad:{t:tq+.550},g:cierre(F,W,P0,{dura:tq+1.700,fin:'sigue'}),r:RES(F,i,true,{tit:'No lo dejaste pasar',tx:`Frenaste a ${n}`,ic:'bien',nota:.250,tec:2,hin:1})};}
  if(sale){const M=F.riv.filter(r=>r.i!==c).sort((a,b)=>a.p[0]-b.p[0])[0],P0=antes(F,c,tq+.250),z=M?M.p:mas(q,go,-9),t1=tq+.250+Math.max(.400,dis(q,z)/12);W.wp[c].push([tq+.700,...mas(q,uni(q,z),.800)]);W.wp[yo].push([tq+1.500,...mas(y,uni(y,q),.900)]);if(M)W.wp[M.i]=[[t1,z[0],z[1],[0,0]]];P0.push({t0:tq+.250,t1,pie:c,a:[z[0],z[1],0],alto:0});if(M)P0.push({t0:t1,t1:t1+1.300,lleva:M.i});return{g:cierre(F,W,P0,{dura:t1+1.200,fin:'sigue'}),r:RES(F,i,true,{tit:'No lo dejaste pasar',tx:`${n[0].toUpperCase()+n.slice(1)} tuvo que volver para atrás`,ic:'bien',nota:.350,tec:4,hin:1})};}
  const{m,P0}=contra(tq,q,o.gc);return{g:cierre(F,W,P0,{dura:m.t+(m.fin==='gol'?2.300:1.700),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,false,malo(m,{tx:`Le diste espacio a ${n} y le pegó`}))};
}

/* ===== en el arco ===== */
function opArq(F){
  const{A,yo}=F,c=dueno(F),C=A[c],p=C.p,D=hy(...p);F.c=c;const P=F.g.pel,s=P.find(s=>s.t0>=F.T-.050&&s.pie!=null),cen=s&&(s.alto||0)>1.200&&Math.abs(p[1])>9||Math.abs(p[1])>13&&p[0]>-19,L=[];F.cen=cen;
  const solo=F.mios.filter(m=>m.p[0]>p[0]+.500&&Math.abs(m.p[1]-p[1]*m.p[0]/p[0])<3).length<1&&D<21;F.solo=solo;
  if(cen){const M=F.riv.filter(r=>r.i!==c).sort((a,b)=>hy(...a.p)-hy(...b.p))[0];F.m=M?M.i:null;
    L.push(op('descuelga','Salir a descolgarla','sal',F.pro('sal',.350),{ic:'achicar',c:'#FF8A80'}),op('punos','Sacarla de puños','fis',F.pro('fis',.550,(F.Q('sal')-F.Q('fis'))*.500),{ic:'palo',c:'#7CCBF7'}),op('linea','Quedarte en el arco','ref',F.pro('ref',.200),{ic:'linea',c:'#F7D259'}));return L;}
  const x=xg(p),b=-Math.log(x/(1-x))*.420+.450;
  L.push(op('achica',solo?'Salir a achicar':'Adelantarte','sal',F.pro('sal',b+(solo?.250:-.150)),{ic:'achicar',c:'#FF8A80'}),op('linea','Aguantar en la línea','ref',F.pro('ref',b),{ic:'linea',c:'#F7D259'}),op('palo','Jugártela a un palo','ref',F.pro('ref',b-.450),{ic:'palo',c:'#7CCBF7',lado:p[1]>=0?-1:1}));return L;
}
function sigueArq(F,i,sale){
  const o=F.op[i],{A,T,yo,R,c}=F,W=nuevo(),Y=A[yo],C=A[c],po=posee(F,c),n=N(C)||'el rival',cap=s=>s[0].toUpperCase()+s.slice(1);W.gkFijo=1;
  if(F.cen){const tk=po.prim?po.t:Math.max(T+.620,po.t+.560),M=F.m!=null?A[F.m]:F.riv.find(r=>r.i!==c),u0=uni(C.p,[-7,0]),h=tk-T,p=po.prim?enR(C.r,tk):[C.p[0]+(C.v[0]*.450+u0[0]*1.900)*h,C.p[1]+(C.v[1]*.450+u0[1]*1.900)*h],P0=antes(F,c,tk);W.wp[c]=[[tk,p[0],p[1],[u0[0]*3,u0[1]*3]],[tk+.450,...mas(p,u0,.900)]];
    const sal=o.k!=='linea',Z=sal&&sale?[-5.200,cl(p[1]*.080,-3,3)]:[cl(M.p[0]+1.500,-9.500,-5.500),cl(M.p[1]*.700,-4.500,4.500)],d=dis(p,Z),t1=tk+Math.max(.950,d/17),al=1.230*(t1-tk)**2;
    if(sal&&sale){const pu=o.k==='punos',zp=mas(Z,uni(Z,Y.p),.300);W.wp[yo]=[[t1-.050,...alc(Y,zp,t1-T-.050),[0,0]],[t1+1.500,...zp]];W.wp[M.i]=[[t1,...mas(Z,uni(Z,M.p),1.900)]];P0.push({t0:tk,t1,pie:c,a:[Z[0],Z[1],2.620],alto:al});W.extra.push({i:yo,k:'salta',t:t1});W.extra.push({i:yo,k:'manos',t:t1,p:[Z[0],Z[1],2.620]});if(pu){const s=p[1]>=0?-1:1;P0.push({t0:t1,t1:t1+1.300,a:[-23,s*12,0],alto:1.800},{t0:t1+1.300,t1:t1+2.100,a:[-29,s*15,0],fr:1.500});}else P0.push({t0:t1,t1:t1+2.300,lleva:yo});
      return{g:cierre(F,W,P0,{dura:t1+2,ev:t1,fin:'despeje'}),r:RES(F,i,true,pu?{tit:'¡De puños, bien lejos!',tx:'Te hiciste dueño del área',ic:'bien',nota:.450,tec:3,hin:4}:{tit:'¡La descolgaste!',tx:'Saliste y te quedaste con el centro',ic:'bien',nota:.550,tec:4,hin:4})};}
    const q=alc(M,Z,t1-T);W.wp[M.i]=[[t1,q[0],q[1]],[t1+.450,...mas(q,uni(q,[0,0]),.800)]];P0.push({t0:tk,t1,pie:c,a:[q[0],q[1],2.200],alto:al});
    const g0=alc(Y,sal?[-4.500,q[1]*.500+1.500]:[-.900,cl(q[1]*.250,-1.500,1.500)],t1-T-.050);W.gk=g0;W.wp[yo]=[[t1-.050,g0[0],g0[1],[0,0]]];const que=sale?'ataja':R()<o.gc?'gol':'afuera',m=remate(F,W,M.i,q,t1,que,1);P0.push(...m.pel);if(que==='gol')festejo(F,W,M.i,q,m.t);const mn=N(M)||'el rival';
    return{g:cierre(F,W,P0,{dura:m.t+(que==='gol'?2.300:1.800),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,sale,sale?{tit:'¡Qué atajada!',tx:`Le sacaste el cabezazo a ${mn}`,ic:'bien',nota:.800,tec:4,hin:6}:que==='gol'?{gol:-1,autor:M.i,tit:`Gol de ${mn}`,tx:sal?'Saliste y no llegaste':'Cabeceó solo en el área',ic:'gol-',nota:-.500,tec:-3,hin:-3}:{tit:'Se salvaron',tx:sal?'Saliste mal y la cabeceó afuera':`${cap(mn)} la cabeceó afuera`,ic:'mal',nota:-.150,tec:-1,hin:-1})};}
  const tk=po.prim?po.t:Math.max(T+(F.solo?.950:.680),po.t+.580),u0=uni(C.p,[0,0]),h=tk-T,k0=F.solo?3.600:2.200,p=po.prim?enR(C.r,tk):[C.p[0]+(C.v[0]*.350+u0[0]*k0)*h,C.p[1]+(C.v[1]*.350+u0[1]*k0)*h],P0=antes(F,c,tk),D=hy(...p),v=uni([0,0],p);W.wp[c]=[[tk,p[0],p[1],[u0[0]*3.400,u0[1]*3.400]],[tk+.450,...mas(p,u0,.900)]];
  const gd=o.k==='achica'?Math.max(1.200,Math.min(D-3.400,D*.550,7.500)):o.k==='palo'?1.100:.900;let G=alc(Y,mas([0,0],v,gd),tk-T-.050);W.gk=G;W.wp[yo]=[[tk-.050,G[0],G[1],[0,0]]];
  const que=sale?'ataja':R()<o.gc?'gol':'afuera',m=remate(F,W,c,p,tk,que,po.prim&&po.z>1.300?1:0);P0.push(...m.pel);if(que==='gol')festejo(F,W,c,p,m.t);
  return{g:cierre(F,W,P0,{dura:m.t+(que==='gol'?2.300:1.900),ev:m.t,fin:m.fin,golero:m.golero}),r:RES(F,i,sale,sale?{tit:o.k==='achica'?'¡Le achicaste el arco!':o.k==='palo'?'¡Adivinaste!':'¡Qué atajada!',tx:`Le sacaste el gol a ${n}`,ic:'bien',nota:.850,tec:4,hin:6}:que==='gol'?{gol:-1,autor:c,tit:`Gol de ${n}`,tx:o.k==='achica'?'Saliste y definió antes':o.k==='palo'?'Te la jugaste a un palo y fue al otro':'Fue imposible',ic:'gol-',nota:o.k==='linea'?-.300:-.450,tec:-2,hin:-2}:{tit:'La tiró afuera',tx:`${cap(n)} se apuró y te salvaste`,ic:'bien',nota:.050,tec:0,hin:0})};
}
function sigue(F,i,sale,enc){F.enc=enc?1:0;const o=F.R;const x=(F.ata?sigueAta:F.arq?sigueArq:sigueDef)(F,i,!!sale);F.R=o;const n=v=>typeof v==='number'?{nom:F.A[v].nom,num:F.A[v].num,i:v}:v;x.r.autor=n(x.r.autor);x.r.asist=n(x.r.asist);x.r.id=F.g.id;if(F.arq&&!sale&&x.g.fin==='atajado'){x.r.tit='La sacaste igual';x.r.tx='No salió como querías, pero llegaste';x.r.ic='bien';}
  // la que viene: la misma jugada, congelada un rato después
  if(x.cad){x.cad.g={...x.g,t0:x.cad.t,golero:null,et:F.et+1,noms:F.A.map(a=>[a.nom,a.num]),pas:[...(F.g.pas||[]),...(x.cad.pas!=null?[x.cad.pas]:[])]};}return x;}
// la misma jugada real vista desde el otro lado: el que la lleva decide atacando; el que marca o el arquero, defendiendo
function gira(g,a){
  const at=g.puesto==='defensa'||g.puesto==='golero',T=g.t0||1;if(a==='a'?!at:at&&a!=='g')return null;const cam=a==='a'||!at,act=g.act.map(q=>({...q,eq:cam?(q.eq==='n'?'r':'n'):q.eq,yo:0})),F={g,T};let yo=null;const c=dueno(F);if(c==null)return null;const P=act.map(q=>enR(q.r,T)),C=P[c];
  if(a==='a'){yo=c;}
  else if(a==='g'){yo=act.findIndex(q=>q.arq);if(yo<0||hy(...C)>27)return null;}
  else{const L=act.map((q,i)=>({i,q,d:dis(P[i],C)})).filter(q=>!q.q.arq&&q.q.eq==='n'&&P[q.i][0]>C[0]-1.500).sort((x,y)=>x.d-y.d)[0];if(!L||L.d>8||hy(...C)>42)return null;yo=L.i;}
  act[yo].yo=1;return{...g,id:g.id+a,puesto:a==='a'?(hy(...C)<30?'delantero':'volante'):a==='g'?'golero':'defensa',act};
}
window.mjDecide={mira,sigue,xg,gira};
})()
;
const mjCss=".jg::before{display:none}.jg{background:#0E1A36;overflow:hidden}.jg .pt-cab{align-self:stretch;width:100%}.jg .pt-m{z-index:1}.jg text{font-family:system-ui,sans-serif}\n.jg-op{align-self:stretch;margin-top:auto;display:flex;gap:14px;padding:0 6px;transition:transform .2s cubic-bezier(.2,.8,.2,1),opacity .18s ease-out}\n.jg-op .btn{flex:1 1 0;min-width:0;display:grid;grid-template-columns:46px minmax(0,1fr);align-items:center;gap:9px;min-height:58px;margin:0!important;padding:0 12px 0 16px;text-align:left;white-space:nowrap}\n.jg-op .btn::before{border-color:var(--c);background:linear-gradient(#263B6D 50%,#192950 50%)}.jg-op svg{display:block;width:46px;height:30px;color:var(--c)}\n.jg-op b{display:block;font:800 20px/1.05 var(--tit);color:var(--texto);overflow:hidden;text-overflow:ellipsis}.jg-op b.l{font-size:18px}.jg-op b.xl{font-size:16px}\n.jg-op small{display:block;margin-top:4px;font:500 13px/1.1 system-ui,sans-serif;color:#C9D3E6}.jg-op small em{font-style:normal;font-weight:700;color:var(--texto)}\n.jg-op small.l{font-size:12px;letter-spacing:-.01em}\n.pr-li{position:absolute;inset:0;z-index:-2;width:100%;height:100%;display:block}.pr-ge{position:absolute;inset:0;z-index:-1;width:100%;height:100%;pointer-events:none}\n.pr-ge>g{transition:opacity .2s ease-out}.jv-mira .pr-ge>g{opacity:0}.jv-mira .jg-op{transform:translateY(26px);opacity:0;visibility:hidden}\n.jv-va .pr-ge>g,.jv-fin .pr-ge>g{opacity:0}.jv-va .jg-op,.jv-fin .jg-op{transform:translateY(26px);opacity:0;visibility:hidden;pointer-events:none;transition:transform .16s cubic-bezier(.4,0,1,1),opacity .14s ease-in,visibility 0s .16s}\n.jg-fr{position:absolute;left:0;right:0;bottom:calc(66px + var(--sab,0px));height:96px;isolation:isolate;display:flex;align-items:center;border-block:3px solid transparent;visibility:hidden}\n.jg-fr>.jg-fo{position:absolute;inset:0;z-index:-1;overflow:hidden;background:#192950;transform:scaleX(0);transform-origin:0 50%}\n.jg-fr .jg-f1,.jg-fr .jg-f2{position:absolute;top:0;bottom:0;transform:skewX(-14deg);background:repeating-linear-gradient(90deg,var(--c1) 0 26px,var(--c2) 26px 52px)}.jg-fr .jg-f1{left:-6%;width:19%;border-right:3px solid var(--texto)}.jg-fr .jg-f2{right:-6%;width:19%;border-left:3px solid var(--texto)}\n.jg-fr .jg-tx{margin:0 auto;padding:0 15%;text-align:center;opacity:0;transform:translateX(-14px)}\n.jg-fr strong{display:block;font:800 46px/.95 var(--tit);letter-spacing:-.01em;color:var(--lima);white-space:nowrap}.jg-fr strong.l{font-size:36px}.jg-fr p{margin:6px 0 0;font:700 18px/1.05 var(--tit);color:var(--texto)}\n.jv-fin .jg-fr{visibility:visible;border-color:var(--texto)}.jv-fin .jg-fr .jg-fo{transform:none;transition:transform .28s cubic-bezier(.2,.8,.2,1)}.jv-fin .jg-fr .jg-tx{opacity:1;transform:none;transition:opacity .2s ease-out .14s,transform .24s cubic-bezier(.2,.8,.2,1) .14s}\n.jv-sin .jg-fr,.jv-con .jg-fr{height:74px}.jv-sin .jg-fr strong,.jv-con .jg-fr strong{font-size:33px;color:var(--texto)}.jv-sin .jg-f1,.jv-sin .jg-f2{width:12%}.jv-con .jg-fr strong{color:#FFB0A8}\n.jg-ga{position:absolute;left:0;right:0;bottom:calc(16px + var(--sab,0px));display:flex;justify-content:center;gap:14px;opacity:0;pointer-events:none}\n.jg-ga span{position:relative;isolation:isolate;display:flex;align-items:baseline;gap:9px;padding:8px 16px;font-size:14px;line-height:1.1;color:#C9D3E6}.jg-ga span::before{content:\"\";position:absolute;inset:0;z-index:-1;transform:skewX(-14deg);border:1.5px solid var(--bd);border-radius:6px;background:linear-gradient(#263B6D 50%,#192950 50%)}\n.jg-ga b{font:800 18px/1 var(--tit);font-variant-numeric:tabular-nums;color:#90E6A2}.jg-ga b.me{color:#FFB0A8}.jg-ga .tj{align-self:center;width:10px;height:14px;border-radius:2px;background:#F7D259}.jg-ga .tj.ro{background:#FF6B5E}\n.jg .pr-sig{position:absolute;right:calc(18px + var(--sar,0px));bottom:calc(10px + var(--sab,0px));margin:0!important;min-height:46px;padding:0 26px;opacity:0;visibility:hidden}\n.jv-fin .jg-ga{opacity:1;transition:opacity .2s ease-out .4s}.jv-fin .pr-sig{opacity:1;visibility:visible;transition:opacity .2s ease-out .4s}\n@media(max-width:790px){.jg-op{gap:10px;padding:0 4px}.jg-op .btn{grid-template-columns:36px minmax(0,1fr);gap:7px;min-height:54px;padding:0 8px 0 11px}.jg-op svg{width:36px;height:24px}.jg-op b{font-size:17px}.jg-op b.l{font-size:16px}.jg-op b.xl{font-size:14px}.jg-op small{font-size:11.500px;letter-spacing:-.01em}.jg-op small.l{font-size:10.500px}.jg-fr{height:86px}.jg-fr strong{font-size:40px}.jg-ga{justify-content:flex-start;padding-left:20px}}\n@media(min-width:1000px) and (min-height:600px){.jg-op{gap:20px}.jg-op .btn{min-height:76px;grid-template-columns:62px minmax(0,1fr);padding:0 18px 0 24px}.jg-op svg{width:62px;height:40px}.jg-op b{font-size:26px}.jg-op b.l{font-size:23px}.jg-op b.xl{font-size:20px}.jg-op small,.jg-op small.l{font-size:16px}.jg-fr{height:130px;bottom:96px}.jg-fr strong{font-size:62px}.jg-fr p{font-size:24px}.jv-sin .jg-fr,.jv-con .jg-fr{height:104px}.jv-sin .jg-fr strong,.jv-con .jg-fr strong{font-size:44px}.jg-ga{bottom:34px}.jg-ga span{font-size:17px;padding:11px 20px}.jg .pr-sig{bottom:26px;min-height:54px}}\n@media(prefers-reduced-motion:reduce){.jg-op,.pr-ge>g,.jg-fr>.jg-fo,.jg-tx{transition:none!important}}\n";
/* Mi jugador: la jugada en pantalla. window.Jugadas (ver CONTRATO-mijugador.md): baja la lista, arma la decisión, la muestra, la anima y dice qué pasó */
(()=>{
const{mira,sigue,gira}=mjDecide,{lista,camara,voltea}=mjGuion,{arma}=mjMueve,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),su=v=>{v=cl(v);return v*v*(3-2*v);},mz=(a,b,t)=>a+(b-a)*t,hy=Math.hypot,esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);
const W=844,HM=700,JC=mjCampo;
let G=null,E=null;const PD=JC.mira([-50,-54,37],[-18,1,0],828,694,216),PI=(x,y,z=0)=>{const[a,b,e]=PD(x,y,z);return[W-a,b,e];};
const dibujos={};const campoDe=iz=>dibujos[iz?1:0]??={P:iz?PI:PD,cancha:JC.cancha(iz?PI:PD,HM)};
/* --- las camisetas --- */
const rgb=c=>{c=String(c||'#888').replace('#','');if(c.length===3)c=[...c].map(x=>x+x).join('');return[0,2,4].map(i=>parseInt(c.slice(i,i+2),16)||0);},lum=c=>{const[r,g,b]=rgb(c);return(r*.3+g*.59+b*.11)/255;},dif=(a,b)=>{const x=rgb(a),y=rgb(b);return hy((x[0]-y[0])*.8,x[1]-y[1],(x[2]-y[2])*.8)/255;};
const TT=document.createElement('canvas').getContext('2d'),hex=c=>{if(!c)return c;TT.fillStyle='#888888';TT.fillStyle=c;return TT.fillStyle;};
const kit=(k,alt)=>{let[a,b]=(k.col||[]).map(hex);a=a||'#F2F4F8';b=b||'#26324A';const ra=k.pat==='rayas';if(alt){return lum(a)>.5?{a:'#1B2A4E',b:'#F2F4F8',sh:'#1B2A4E',me:'#1B2A4E',mv:'#F2F4F8',bo:'#F2F4F8'}:{a:'#F4F6FA',b:a,sh:lum(a)>.8?'#26324A':a,me:'#F4F6FA',mv:a,bo:'#1B2230'};}if(k.kit){const q=k.kit,sh=hex(q.sh),me=hex(q.so);return{a,b,c:hex(q.c),fr:q.e!=='l'?1:0,pa:q.pa,ma:q.ma,sh:dif(sh,'#1F6B45')<.12?'#14263A':sh,me,mv:dif(me,b)>.2?b:a,bo:lum(sh)>.6?'#1B2230':'#F2F4F8'};}const sh=ra?(lum(a)<.3?a:lum(b)<.3?b:'#14263A'):dif(a,b)<.25?'#26324A':b;return{a,b,fr:ra?1:0,sh,me:ra?(lum(b)>.85?a:b):a,mv:ra?a:b,bo:lum(sh)>.6?'#1B2230':'#F2F4F8'};};
const ARQK=['#E79A45','#8F7AD6','#7FCB6A','#F2D24B','#5FB6E8'].map((a,i)=>({a,b:['#A8641C','#6E59B8','#4E9A3C','#B99516','#3585B5'][i],sh:'#26324A',me:a,mv:['#A8641C','#6E59B8','#4E9A3C','#B99516','#3585B5'][i],bo:'#F2F4F8',gu:'#F2F4F8'}));
function camisetas(o){const A=kit(o.mio||{}),B0=kit(o.riv||{}),B=dif(A.a,B0.a)<.42||A.fr&&B0.fr&&dif(A.b,B0.a)<.3?kit(o.riv||{},1):B0,li=ARQK.filter(k=>Math.min(dif(k.a,A.a),dif(k.a,B.a),dif(k.a,'#1F6B45'))>.33);return{BR:A,NA:B,AQ:li[0]||ARQK[1],AR:li[1]||ARQK[0]};}
/* --- lista y decisión --- */
const PU={ARQ:['golero'],DFC:['defensa'],LD:['defensa','defensa','defensa','volante'],LI:['defensa','defensa','defensa','volante'],MCD:['defensa','volante'],MC:['volante','volante','volante','defensa'],MCO:['volante','delantero'],ED:['volante','delantero','delantero'],EI:['volante','delantero','delantero'],DC:['delantero','delantero','delantero','volante']};
const base=id=>String(id).slice(0,3);
const cual=J=>voltea(G.find(g=>g.id===J.id)||G[0]);
// la foto en la que se decide. J.h: lo que ya elegiste en esta misma jugada ([opción, si salió]); sin: cuántas de esas saltear
const mirar=(J,g,n)=>mira(g,{...J.o,semilla:J.sem+n*7919});
function foto(J){let F=mirar(J,cual(J),0);(J.h||[]).forEach(([i,s],n)=>{if(!F)return;const x=sigue(F,i,s,1);F=x.cad?mirar(J,x.cad.g,n+1):null;});return F;}
// si la jugada ya terminó (se cerró el juego después de elegir), qué pasó; si no, null
function queda(J){let F=mirar(J,cual(J),0),A=[];for(const[n,[i,s]]of(J.h||[]).entries()){const x=sigue(F,i,s,1);if(!x.cad)return junta(x.r,A);A.push(x.r);F=mirar(J,x.cad.g,n+1);}return null;}
// lo que sumaste en los pasos de antes
function junta(r,A){if(!A.length)return r;const s=k=>A.reduce((t,x)=>t+(x[k]||0),0);return{...r,nota:+((r.nota||0)+s('nota')*.700).toFixed(2),tec:(r.tec||0)+Math.min(3,s('tec')),hin:(r.hin||0)+Math.min(6,s('hin')),pier:(r.pier||0)+s('pier'),pasos:A.length+1};}
async function trae(){if(!G){const r=await fetch('jugadas.json'),l=await r.json();G=l.concat(l.flatMap(g=>['a','m','g'].map(m=>gira(g,m)).filter(Boolean)));}return G.length;}
function armaJ(o){
  const l=o.tipo==='defensa'?(o.puesto==='ARQ'?['golero']:['defensa']):o.tipo==='ataque'?(PU[o.puesto]||['volante']).filter(p=>p!=='defensa'):PU[o.puesto]||['volante'],pu=(l.length?l:['volante'])[Math.floor(Math.random()*Math.max(1,l.length))],T=G.filter(g=>g.puesto===pu),ev=(o.evita||[]).map(base),L=T.filter(g=>!ev.includes(base(g.id)));
  // si ya salieron todas, una de las que salieron hace más tiempo: nunca la última
  const g=L.length?L[Math.floor(Math.random()*L.length)]:T.slice().sort((a,b)=>ev.lastIndexOf(base(a.id))-ev.lastIndexOf(base(b.id)))[Math.floor(Math.random()*Math.min(3,T.length))],s=l=>(l||[]).map(({nom,num,pos,nv})=>({nom,num,pos,nv}));
  const J={id:g.id,pu,sem:Math.floor(Math.random()*2147483647),o:{yo:o.yo,mio:o.mio,riv:o.riv,comp:s(o.comp),rivs:s(o.rivs),dif:o.dif||0,piernas:o.piernas??1}};
  J.op=ops(foto(J));return J;
}
const ops=F=>F.op.map(({t,q,qn,v,p,dif,ic,c,g,gc,k})=>({t,q,qn,v,p:+p.toFixed(3),dif,ic:`<svg viewBox="0 0 52 34" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${JC.IC[ic]||''}</svg>`,c,g:g||0,gc:gc||0,k}));
const resuelve=(J,i,sale)=>sigue(mirar(J,cual(J),0),i,sale).r;
/* --- lo que se dibuja sobre el pasto mientras elegís --- */
function trazos(F,P){
  const{A,yo,op}=F,Y=A[yo].p,o=[],t=(ps,c,k)=>JC.trazo(P,ps,c,k),m=(ps,c,k)=>JC.marca(P,ps,c,k),am=ps=>JC.amenaza(P,ps),u=(a,b)=>{const d=hy(b[0]-a[0],b[1]-a[1])||1;return[(b[0]-a[0])/d,(b[1]-a[1])/d];},al=(a,b,k)=>{const v=u(a,b);return[a[0]+v[0]*k,a[1]+v[1]*k];},cur=(a,b,k)=>{const v=u(a,b),n=[-v[1],v[0]],c=[(a[0]+b[0])/2+n[0]*k,(a[1]+b[1])/2+n[1]*k];return JC.bez(a,c,b);};
  const c=F.c!=null?A[F.c].p:null,pr=F.po&&F.po.prim?F.py:Y;let fondo='';
  if(c){fondo+=am([al(c,[0,0],1.300),al([0,0],c,F.arq?3:9)]);const X=F.pel||(F.m!=null?A[F.m]:null);if(X)fondo+=am(cur(al(c,X.p,1.300),al(X.p,c,1.300),1.500));}
  for(const x of op){let h='';const ini=q=>al(pr,q,1.900);
    if(x.k==='tiro'){const b=[-.100,x.a[1]];h=t(cur(ini(b),b,hy(...pr)*.080*(pr[1]>0?-1:1)),x.c,x.pica?'aire':'tiro');}
    else if(x.R){const b=[x.R[0],x.R[1]],air=x.k==='centro'||x.k==='cambio',d=hy(b[0]-pr[0],b[1]-pr[1]);h=t(air?cur(ini(b),b,d*.140*(pr[1]>0?-1:1)):[ini(b),al(pr,b,(1.900+d)/2),b],x.c,air?'aire':'pase');}
    else if(['encara','pica','para','arq'].includes(x.k)){const ar=x.k==='arq',g=ar?[2,pr[1]*.200]:[-5,pr[1]*.350],v=u(pr,g),r=x.r!=null?A[x.r].p:al(pr,g,4),s=((r[0]-pr[0])*-v[1]+(r[1]-pr[1])*v[0])>0?-1:1,pa=[r[0]-v[1]*s*2,r[1]+v[0]*s*2],f=ar?[Math.min(-.4,pa[0]+2.200),pa[1]*.850]:al(pa,[-5,pa[1]*.300],4.500);h=t([al(pr,pa,1.900),pa,f],x.c,'encara');}
    else if(x.k==='aguanta'){const v=u([0,0],pr),n=[-v[1],v[0]];h=m([[pr[0]-v[0]*1.800-n[0]*1.500,pr[1]-v[1]*1.800-n[1]*1.500],[pr[0]-v[0]*1.800+n[0]*1.500,pr[1]-v[1]*1.800+n[1]*1.500]],x.c,'linea');}
    else if(x.k==='traba')h=t(cur(al(Y,c,1.600),al(c,Y,1.500),.700),x.c,'tiro');
    else if(x.k==='barre')h=t(cur(al(Y,c,1.600),al(c,Y,1.500),-1.600),x.c,'barrida');
    else if(x.k==='tapa'){const M=A[x.m].p,q=[c[0]+(M[0]-c[0])*.500,c[1]+(M[1]-c[1])*.500];h=m([al(Y,q,1.600),[(Y[0]+q[0])/2,(Y[1]+q[1])/2],q],x.c,'muro');}
    else if(x.k==='espera'){const v=u(c,[0,0]),q=[c[0]+v[0]*5.500,c[1]+v[1]*5.500],n=[-v[1],v[0]];h=m([[q[0]-n[0]*1.900,q[1]-n[1]*1.900],[q[0]+n[0]*1.900,q[1]+n[1]*1.900]],x.c,'linea');}
    else if(x.k==='achica')h=m([al(Y,c,1.700),al(Y,c,Math.min(8,hy(c[0]-Y[0],c[1]-Y[1])*.550))],x.c,'pasos');
    else if(x.k==='descuelga'){const q=[-6,cl(c[1]*.150,-4,4)];h=m([al(Y,q,1.700),al(Y,q,6)],x.c,'pasos');}
    else if(x.k==='punos')h=t(cur([-3,Y[1]+(c[1]>0?-1:1)*1.500],[-11,(c[1]>0?-1:1)*5],.600),x.c,'pase');
    else if(x.k==='palo'){const s=x.lado;h=t(cur([Y[0]*.700,Y[1]+s*1.500],[-.700,s*3.500],.600),x.c,'pase');}
    else if(x.k==='linea')h=m([[-.700,-2.900],[-.700,2.900]],x.c,'linea');
    o.push(h);}
  return{fondo,o};
}
const letra=(x,y,t,k)=>`<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" text-anchor="middle" font-size="${(14*k).toFixed(2)}" font-weight="700" fill="#fff" stroke="#0B2A1E" stroke-width="${(3.200*k).toFixed(2)}" stroke-linejoin="round" paint-order="stroke">${esc(t)}</text>`;
const botones=O=>O.map((x,i)=>`<button class="btn" data-jug="${i}" style="--c:${x.c}">${x.ic}<span><b class="${x.t.length>21?'xl':x.t.length>16?'l':''}">${esc(x.t)}</b><small${(x.dif+x.qn).length>17?' class="l"':''}><em>${x.dif}</em>, ${x.q==='ref'?'tus reflejos son':'tu '+x.qn+' es'} ${x.v}</small></span></button>`).join('');
/* --- en pantalla --- */
function monta(el,J,c={}){
  saca();J.h=J.h||[];let F=foto(J),T=F.T,O=ops(F);const iz=!F.ata,D=campoDe(iz),P=D.P,K=camisetas(J.o),q0=J.o.mio?.col?.map(hex)||['#C6F04D','#172548'],q1=J.o.riv?.col?.map(hex)||['#F2F4F8','#26324A'];
  el.innerHTML=`<div class="ptd jg jgviva jv-mira"><canvas class="pr-li" role="img" aria-label="Tu jugada en la cancha"></canvas><svg class="pr-ge" aria-hidden="true"></svg>${c.cab||''}<div class="jg-op an">${botones(O)}</div><div class="jg-fr" role="status"><div class="jg-fo"><i class="jg-f1"></i><i class="jg-f2"></i></div><div class="jg-tx"></div></div><div class="jg-ga"></div><button class="btn prim pr-sig" data-jug="sigue">Seguir</button></div>`;
  const R=el.firstChild,$=s=>R.querySelector(s),cv=$('.pr-li'),sv=$('.pr-ge'),L=mjLienzo(cv,{P,cancha:D.cancha,red:JC.red,palos:JC.palos,W,H:390,HM});L.mide();
  const viste=j=>{j.actores.forEach((a,i)=>{const q=F.A[i];if(q.num)a.base.num=q.num;if(a.yo){const c=(J.o.yo?.cara||0)%16,x=j.actores.find(b=>b!==a&&b.base.car===c);if(x)x.base.car=a.base.car;a.base.car=c;}});return j;};
  const CAM=()=>({H:HM,asp:L.asp,z0:2.750,z1:3.400});
  // la primera parte: lo que pasó de verdad hasta que te toca
  const g=F.g,g0={...g,dura:Math.min(g.dura,T+.900),pel:g.pel.filter(s=>s.t0<T+.900).map(s=>({...s})),golero:null,toques:[],fin:'sigue'};let base=arma(viste(lista(g0,K)));base.C=camara(base,P,CAM());
  // la cámara de decidir: entra todo lo que importa, entre el marcador y los botones
  const fija=()=>{const cw=cv.getBoundingClientRect(),k=cw.width/W||1,ar=(R.querySelector('.pt-m')?.getBoundingClientRect().bottom||60)-cw.top+24,ab=cw.bottom-$('.jg-op').getBoundingClientRect().top+24,pts=[];const pon=(q,z=0)=>{const p=P(q[0],q[1],z);pts.push(p);};const Y=F.A[F.yo].p;pon(Y);pon(Y,3.400);if(F.c!=null){pon(F.A[F.c].p,2.800);pon(F.A[F.c].p);}
      for(const x of F.op){if(x.m!=null){pon(F.A[x.m].p,3.600);pon(F.A[x.m].p);}if(x.R)pon(x.R);if(x.r!=null)pon(F.A[x.r].p,3.200);if(x.k==='tiro'){pon([0,-3.700],0);pon([0,3.700],2.500);}}if(F.c!=null&&hy(...F.A[F.c].p)<27||F.arq){pon([0,-3.700]);pon([0,3.700],2.500);}
      const x0=Math.min(...pts.map(p=>p[0]))-26,x1=Math.max(...pts.map(p=>p[0]))+26,y0=Math.min(...pts.map(p=>p[1]))-8,y1=Math.max(...pts.map(p=>p[1]))+20,hv=W*L.asp,z=cl(Math.min(W/(x1-x0),(hv-(ar+ab)/k)/(y1-y0)),Math.max(1,hv/HM),3),w=W/z,h=hv/z,cy=(y0+y1)/2+((ab-ar)/k/2)/z;return[cl((x0+x1)/2,w/2,W-w/2),cl(cy,h/2,Math.max(h/2,HM-h/2)),z];};
  let fj=fija();const caja=v=>{const w=W/v[2],h=W*L.asp/v[2];return`${(v[0]-w/2).toFixed(2)} ${(v[1]-h/2).toFixed(2)} ${w.toFixed(2)} ${h.toFixed(2)}`;};
  // los trazos se pintan en el pasto, por debajo de los futbolistas
  const cinta=(h,c)=>{const l=[...h.matchAll(/ d="([^"]*)"/g)].map(m=>m[1]),n=l.length>1?l.length/2:0;return{p:new Path2D(l.slice(n).join('')),c,s:n>0,a:0};},pinceles=()=>{const z=trazos(F,P);return[z.o.map((h,i)=>cinta(h,F.op[i].c)),(z.fondo.match(/<path[^>]*>/g)||[]).map(h=>({...cinta(h,'#fff'),o:.720}))];};let[TZ,AM]=pinceles();
  const antes=g=>{for(const q of[...AM,...TZ]){const a=q.a*(q.o||1);if(a<.010)continue;if(q.s){g.save();g.translate(0,1.600);g.globalAlpha=a*.350;g.fillStyle='#06140E';g.fill(q.p);g.restore();}g.globalAlpha=a;g.fillStyle=q.c;g.fill(q.p);}g.globalAlpha=1;};
  const nombres=()=>{const b=cv.getBoundingClientRect(),k=(W/fj[2])/(b.width||W)*(b.width>1000?1.250:1),o=[],caj=[],ya=new Set(),pon=(i,ab)=>{if(i==null||ya.has(i)||!F.A[i].nom)return;ya.add(i);const p=P(...F.A[i].p,ab?0:2.350),an=F.A[i].nom.length*4*k;let x=p[0],y=ab?p[1]+p[2]*.560+13*k:p[1]-3*k;for(let n=0;n<4;n++){const c=caj.find(c=>Math.abs(c[0]-x)<c[2]+an&&Math.abs(c[1]-y)<14*k);if(!c)break;y=c[1]-15*k;}caj.push([x,y,an]);o.push(letra(x,y,F.A[i].nom,k));};pon(F.yo,1);for(const x of F.op){pon(x.m);pon(x.r);}pon(F.c);sv.innerHTML=`<g class="pr-le">${o.join('')}</g>`;};
  nombres();
  const anillo=(g,j)=>{const[x,y,e]=P(j.x,j.y);g.beginPath();g.ellipse(x,y,e*1.050,e*.560,0,0,7);g.fillStyle='rgba(255,255,255,.120)';g.fill();g.strokeStyle='rgba(255,255,255,'+(X.fase==='elige'||X.fase==='mira'?1:.620)+')';g.lineWidth=X.fase==='va'?1.500:2.200;g.stroke();};
  const X=E={R,fase:'mira',vivo:1,L};let t=Math.max(0,T-.950),an=0,Jv=base,sg=null,prom=16,cua=0,dada=0,tel=0,ca0=null,ult=null,sF=null;const PAS=[];(J.h||[]).reduce((f,[i,s],n)=>{const x=sigue(f,i,s,1);PAS.push(x.r);return x.cad&&mirar(J,x.cad.g,n+1);},J.h.length?mirar(J,cual(J),0):null);
  const C=(j,t)=>{const n=cl(t*60,0,j.N-1.001),a=j.C[Math.floor(n)],b=j.C[Math.min(j.N-1,Math.floor(n)+1)],u=n%1;return a.map((v,k)=>v+(b[k]-v)*u);},mezC=(a,b,w)=>a.map((v,k)=>v+(b[k]-v)*w);
  const pinta=()=>{let v=X.fase==='mira'?mezC(C(base,t),fj,su((t-T+.900)/.900)):X.fase==='elige'?fj:mezC(fj,C(Jv,t),su((t-T-.050)/1.100));if(Jv!==base&&X.fase!=='mira'&&X.fase!=='elige'&&!(sg&&sg.cad))v[1]+=W*L.asp/v[2]*.085*su((t-X.tf+.600)/.900);if(ca0&&X.fase==='mira')v=mezC(ca0.v,v,su((t-ca0.t)/.750));ult=v;L.pinta(Jv,t,v,{anillo,antes});if(X.fase!=='fin'&&(X.fase!=='va'||t<T+1))sv.setAttribute('viewBox',caja(v));};
  const clase=k=>{R.className='ptd jg jgviva '+k;};
  // te salió y la jugada sigue: se vuelve a frenar con otras tres opciones
  const otra=()=>{PAS.push(sg.r);F=sF;T=F.T;base=Jv;ca0={v:ult,t};O=ops(F);JE={...J,h:J.h.slice()};[TZ,AM]=pinceles();$('.jg-op').innerHTML=botones(O);sel=-1;tE=-1;for(const k in PRE)delete PRE[k];sg=null;fj=fija();sv.innerHTML='';X.fase='mira';clase('jv-mira');};
  let tE=0,sel=-1,tV=0;const elige=()=>{X.fase='elige';t=T;clase('jv-elige');fj=fija();nombres();tE=performance.now();if(c.quieto){for(const q of[...AM,...TZ])q.a=1;tE=-1;}pinta();if(!c.quieto)setTimeout(()=>prepara(0),420);};
  // aparecen y se van suave; el que elegiste queda un ratito más
  const luz=n=>{if(X.fase==='elige'){const a=su((n-tE)/220);for(const q of[...AM,...TZ])q.a=a;return n-tE<260;}if(sel>=0){for(const q of AM)q.a=Math.min(q.a,1-su((n-tV)/160));TZ.forEach((q,i)=>q.a=Math.min(q.a,1-su((n-tV-(i===sel?420:0))/(i===sel?300:160))));}return true;};
  const entro=()=>{tel=1;const m=sg.r.gol;if(!m)return;c.suena&&c.suena(m>0?'gol':'contra');if(c.marca){const M=R.querySelector('.pt-m'),d=document.createElement('div');d.innerHTML=c.marca(m);const n=d.querySelector('.pt-m');if(M&&n)M.replaceWith(n);}};
  const fin=()=>{X.fase='fin';if(!tel)entro();dada=1;X.r=junta(sg.r,PAS);const r=X.r,go=r.gol===1,en=r.gol===-1,q=en?q1:q0;const fr=$('.jg-fr');fr.style.setProperty('--c1',q[0]);fr.style.setProperty('--c2',q[1]||q[0]);$('.jg-tx').innerHTML=`<strong class="${r.tit.length>24?'l':''}">${esc(r.tit)}</strong><p>${esc(r.tx)}</p>`;const ch=(n,v)=>v?`<span>${n} <b class="${v<0?'me':''}">${v>0?'+'+v:'−'+-v}</b></span>`:'';$('.jg-ga').innerHTML=ch('El técnico',r.tec)+ch('La hinchada',r.hin)+(r.tarjeta?`<span>${r.tarjeta==='ro'?'Roja':'Amarilla'} <i class="tj ${r.tarjeta}"></i></span>`:'');clase('jv-fin '+(go?'jv-gol':en?'jv-con':'jv-sin'));};
  // lo que se escucha: cada toque a la pelota según lo fuerte que sale, el "uh" cuando no entra y el pito en la falta
  let tO=t;const oye=()=>{if(!c.suena||c.quieto)return;const a=tO,b=t;tO=t;if(b<=a||b-a>.300)return;const en=q=>q>a&&q<=b;
    for(const s of Jv.pelota)if(s.pie!=null&&s.a&&en(s.t0)){const A=Jv.actores[s.pie],q=Jv.pelota.find(z=>z.t0<s.t0&&Math.abs(z.t1-s.t0)<.060&&z.a),d=q?hy(s.a[0]-q.a[0],s.a[1]-q.a[1]):0,v=s.vel||(d||12)/Math.max(.100,s.t1-s.t0);c.suena(v>13?'patea':'toca',{v:v>13?cl(v/22,.700,1):.900,vel:.940+(s.t0*7%1)*.120});}
    if(sg&&!sg.cad&&X.fase!=='mira'){const f=sg.g.fin,e=sg.g.ev;if(e!=null&&en(e+.120)){if(f==='falta')c.suena('falta');else if(/^(atajado|afuera|tapado|palo)$/.test(f))c.suena('uh',{riv:!F.ata,ya:1});}}};
  const paso=n=>{if(!X.vivo)return;const re=tE>=0&&X.fase!=='mira'&&luz(n);if(an&&X.fase!=='elige'){const d=Math.min(n-an,60);prom+=(d-prom)*.100;let k=1;if(X.fase==='mira')k=cl(.120+(T-t)/.320,.120,1);else if(X.fase==='va')k=cl(.250+(t-T)/.260,.250,1);t+=d/1000*k;oye();
      if(++cua>25&&prom>22){L.baja();prom=16;cua=0;}
      if(X.fase==='mira'&&t>=T)elige();
      else if(X.fase==='va'&&sg.cad){if(t>=Math.max(T+.800,sg.cad.t-1.050))otra();}
      else if(X.fase==='va'||X.fase==='fin'){if(!tel&&Jv.gol!=null&&t>=Jv.gol)entro();
        if(!dada&&t>=X.tf)fin();}}
    an=n;if(X.fase==='elige'?re:(t<=Jv.dura+.050||X.fase==='va'))pinta();if(X.fase==='fin'&&t>Jv.dura)return;requestAnimationFrame(paso);};
  // mientras pensás se van preparando las seis continuaciones, de a una: así al tocar arranca enseguida
  let JE={...J,h:J.h.slice()};const PRE={},lista6=(i,s)=>PRE[i+(s?'s':'n')]??=(()=>{const q=sigue(foto(JE),i,s,1);return{s:q,f:q.cad?mirar(J,q.cad.g,JE.h.length+1):null,j:arma(viste(lista(q.g,K)))};})();
  const prepara=n=>{if(!X.vivo||X.fase!=='elige'||n>5)return;lista6(n%3,n<3);setTimeout(()=>prepara(n+1),90);};
  const juega=i=>{if(X.fase!=='elige')return;sel=i;tV=performance.now();const sale=c.suerte?!!c.suerte(i,O[i].p,J.h.length):Math.random()<O[i].p;J.h.push([i,sale?1:0]);X.fase='pre';clase('jv-va jv-va'+i);c.elige&&c.elige(i);
    setTimeout(()=>{if(!X.vivo)return;const z=lista6(i,sale);sg=z.s;sF=z.f;if(c.quieto){if(sg.cad){Jv=z.j;Jv.C=camara(Jv,P,CAM());t=sg.cad.t;ult=C(Jv,t);otra();elige();return;}Jv=z.j;Jv.C=camara(Jv,P,CAM());t=Math.min(Jv.dura,(Jv.gol??Jv.dura-1)+.500);X.fase='va';X.tf=t;L.pinta(Jv,t,C(Jv,t),{anillo});fin();return;}
      Jv=z.j;Jv.de={J:base,t:T};Jv.C=camara(Jv,P,CAM());const ev=sg.g.golero?sg.g.golero.t:0;X.tf=Math.min(Jv.dura-.500,Math.max(Jv.gol!=null?Jv.gol+.550:0,ev+.650,Jv.dura-1.450));t=T;an=0;X.fase='va';},130);};
  R.addEventListener('click',e=>{const b=e.target.closest('[data-jug]');if(!b)return;e.stopPropagation();if(b.dataset.jug==='sigue'){if(X.fase==='fin'){const r=X.r;c.fin&&c.fin(r);}return;}juega(+b.dataset.jug);});
  X.re=()=>{L.mide();base.C=camara(base,P,CAM());if(Jv!==base)Jv.C=camara(Jv,P,CAM());fj=fija();nombres();pinta();};addEventListener('resize',X.re);
  try{document.fonts.load('800 17px "Saira Condensed"','0123456789').then(()=>{mj2d.CIF&&Object.keys(mj2d.CIF).forEach(k=>delete mj2d.CIF[k]);});}catch(e){}
  if(c.quieto){t=T;elige();}else requestAnimationFrame(paso);
  X.pr={ir:(q,fa)=>{t=q;if(fa)X.fase=fa;pinta();},juega,F,base:()=>base,Jv:()=>Jv,sg:()=>sg,elige};return X;
}
function saca(){if(!E)return;E.vivo=0;removeEventListener('resize',E.re);const p=E.R.parentNode;if(p)p.innerHTML='';E=null;}
const css=document.createElement('style');css.textContent=mjCss;document.head.appendChild(css);
window.Jugadas={lista:trae,arma:armaJ,monta,resuelve,queda,saca,_foto:foto,_G:()=>G,_K:camisetas,_P:iz=>campoDe(iz).P};
})();

/* La tanda de penales, vista desde atrás del que patea. window.Jugadas.tanda(el,{mio,riv,pen,sem,quieto,suena,cambia,fin}).
   Quién gana y por cuánto ya viene decidido (pen:[los míos, los de ellos]); acá solo se arma un orden de tiros que dé justo eso, y se dibuja con el mismo motor de las jugadas.
   mio/riv: {kit, pat:[{nom,num,car}], arq:{nom,car}} */
(()=>{
const{lista}=mjGuion,{arma,cl,su}=mjMueve,JC=mjCampo,W=844,H=390,HM=640;
const dado=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
const R1=n=>Math.round(n*10)/10,mz=(a,b,t)=>a+(b-a)*t;
/* el orden: se sortea una tanda de verdad hasta que da el resultado. Cada tiro: [quién (0 yo, 1 ellos), si entró] */
function orden(pen,R){
  const[p,q]=pen;
  for(let v=0;v<6000;v++){const g=[0,0],n=[0,0],L=[],x=R()<.5?0:1;let fin=0;
    for(let i=0;i<24&&!fin;i++){const e=i%2?1-x:x,s=R()<.74;n[e]++;if(s)g[e]++;L.push([e,s?1:0]);if(g[0]>p||g[1]>q)break;
      if(n[0]<=5&&n[1]<=5&&(n[0]<5||n[1]<5))fin=g[0]>g[1]+5-n[1]||g[1]>g[0]+5-n[0];else if(n[0]===n[1])fin=g[0]!==g[1];else if(n[0]===5||n[1]===5)fin=n[0]<=5&&n[1]<=5&&(g[0]>g[1]+5-n[1]||g[1]>g[0]+5-n[0]);}
    if(fin&&g[0]===p&&g[1]===q)return L;}
  const L=[];for(let i=0;i<Math.max(5,p,q);i++){L.push([0,i<p?1:0],[1,i<q?1:0]);}return L; // un resultado imposible: se muestran igual
}
/* --- la cancha desde acá: el arco de frente, la tribuna de atrás y el pasto --- */
const FX=8.500;
const P0=JC.mira([-29.500,-3.300,6.100],[0,-.300,1],1460,452,314),PB=(x,y,z=0)=>{const q=P0(x,y,Math.max(0,z-.070));return[q[0],q[1],q[2]*.680];};let FO=null;
function fondo(P){
  const pol=l=>'M'+l.map(q=>{const[a,b]=P(...q);return R1(a)+' '+R1(b);}).join('L')+'Z',ci=(l,w=.120)=>{const A=[],B=[];l.forEach((p,i)=>{const a=l[Math.max(0,i-1)],b=l[Math.min(l.length-1,i+1)],h=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/h*w/2,ny=(b[0]-a[0])/h*w/2;A.push([p[0]+nx,p[1]+ny]);B.unshift([p[0]-nx,p[1]-ny]);});return pol(A.concat(B));},arc=(cx,r,a,b,n=30)=>Array.from({length:n+1},(_,i)=>{const t=(a+(b-a)*i/n)*Math.PI/180;return[cx+r*Math.cos(t),r*Math.sin(t)];});
  let h=`<rect x="-60" y="-60" width="980" height="800" fill="#101D3D"/>`;const Y=24,q=(o,k,z)=>[FX+o,k,z];
  for(let i=0;i<17;i++){const z=1.900+i*.620,o=i*.950;h+=`<path d="${pol([q(o,-Y,z),q(o,Y,z),q(o+.950,Y,z),q(o+.950,-Y,z)])}" fill="#1B2C58"/><path d="${pol([q(o+.950,-Y,z),q(o+.950,Y,z),q(o+.950,Y,z+.620),q(o+.950,-Y,z+.620)])}" fill="#14234A"/>`;}
  // la hinchada, apagada: lo que se mira es el arco
  const col=['#34498A','#2B3E74','#40558F','#2B3E74','#34498A','#5A3352','#2C5560'];
  for(let i=16;i>=0;i--){const g={};let ca='';for(let k=-Y+.4,n=0;k<Y;k+=.740,n++){const v=(n*7+i*13+n*n*3)%17;if(v<2||n%22===21)continue;const[x,y,e]=P(...q(i*.950+.5,k+(v%3)*.090,1.900+i*.620+.250));if(x<-20||x>865||y<-30)continue;const w=R1(e*.270),t=R1(e*.400),r=R1(e*.150);(g[col[(n*5+i*3+v)%7]]??=[]).push(`M${R1(x-w)} ${R1(y+3)}v${R1(-t)}q0 ${-w} ${w} ${-w}t${w} ${w}v${t}z`);ca+=`M${R1(x-r)} ${R1(y-t-w-r*.4)}a${r} ${r} 0 1 0 ${2*r} 0a${r} ${r} 0 1 0 ${-2*r} 0`;}
    for(const c in g)h+=`<path d="${g[c].join('')}" fill="${c}"/>`;h+=`<path d="${ca}" fill="#5D6D9B"/>`;}
  const mu=(a,b,c)=>`<path d="${pol([q(-.1,-Y-9,a),q(-.1,Y+9,a),q(-.1,Y+9,b),q(-.1,-Y-9,b)])}" fill="${c}"/>`;h+=mu(0,1,'#1C2F60')+mu(1,2,'#294078')+mu(1.880,2,'#4C7FC4');
  h+=`<path d="${pol([[-26,-9],[FX,-44],[FX,44],[-26,9]])}" fill="#164F38"/>`;
  const an=x=>9+(x+26)*.90;for(let i=0;i<5;i++)h+=`<path d="${(([a,b])=>pol([[a,-an(a)],[a,an(a)],[b,an(b)],[b,-an(b)]]))([-5.5*i,Math.max(-26,-5.5*(i+1))])}" fill="${i%2?'#1F6B45':'#1B5F40'}"/>`;
  h+=`<path d="${ci([[0,34],[0,-34]])}${ci([[0,20.160],[-9,20.160]])}${ci([[0,-20.160],[-9,-20.160]])}${ci([[-16.500,17],[-16.500,-17]])}${ci([[0,9.160],[-5.500,9.160],[-5.500,9.100]])}${ci([[-5.500,9.160],[-5.500,-9.160]])}${ci([[-5.500,-9.160],[0,-9.160]])}${ci(arc(-11,9.150,127,233))}${pol(arc(-11,.150,0,360,14))}" fill="#E4F1E8" opacity=".7"/>`;
  return h;
}
/* --- un tiro. Todo sale de acá en segundos y metros: el arco es x=0, de y=-3,66 a y=3,66 --- */
// cada grabación de la patada (pen1..pen4) trae su propia carrera: cuánto falta para el golpe cuando arranca
const CARR=[1.750,1.750,1.750,1.150];
/* los números de un tiro. que: gol, ataja, afuera, palo; lado: 1 izquierda, -1 derecha, 0 medio (como se ve); alto; gk: para qué lado se tira el golero; q: si se la queda */
function planea(R,{que,lado:l,alto,gk,q}){
  const p={que,lado:l,gk,to:Math.floor(R()*4),m:R()<.5?1:-1,v:mz(20,25,R()),q:q??R()<.350,c:R(),e:R(),h:R()};let y,z;
  if(que==='gol'){y=l?l*mz(2.050,3.150,R()):mz(-.6,.6,R());z=alto?mz(1.250,1.950,R()):mz(.150,.550,R());}
  else if(que==='ataja'){y=l?l*mz(1.650,2.750,R()):mz(-.350,.350,R());z=alto?mz(.900,1.500,R()):l?mz(.200,.550,R()):mz(.5,1,R());p.v=mz(19,22,R());p.gk=l;}
  else if(que==='afuera'){p.alt=!l||alto;y=p.alt?l?l*mz(1,2.800,R()):mz(-1,1,R()):l*mz(4.350,5.200,R());z=p.alt?mz(3.050,3.700,R()):mz(.300,1.500,R());p.v=p.alt?24:23;}
  else{p.tr=!l||alto&&R()<.6;y=p.tr?l?l*mz(.8,2.700,R()):mz(-.8,.8,R()):l*3.660;z=p.tr?2.440:mz(.300,1.900,R());p.v=24;}
  p.y=y;p.z=z;p.D=mz(1.900,2.500,R());p.Z=mz(.200,1.100,R());return p;
}
// uno cualquiera, para la tanda que solo se mira
function alAzar(entra,R){
  const w=R(),que=entra?'gol':w<.620?'ataja':w<.840?'afuera':'palo',l=R()<(que==='gol'?.080:que==='ataja'?.120:0)?0:R()<.5?1:-1,x=R();
  return planea(R,{que,lado:l,alto:R()<(que==='gol'?.4:.45),gk:que==='gol'?!l?(x<.5?1:-1):x<.560?-l:x<.930?l:0:x<.6?-l||1:l||-1});
}
function tiro(e,p,n,esp=0){
  const TK=CARR[p.to]+esp,A=[-11,0,0],{que,y,z,m}=p,l=Math.sign(y)||1,D=Math.min(2.500,p.D),pel=[];let gk,fin,t1;
  const sal=a1=>{t1=TK+Math.hypot(a1[0]+11,a1[1])/p.v;pel.push({t0:TK,t1,pie:0,a:a1,alto:0,pen:p.to+1,yk:p.yk??Math.atan2(a1[1],a1[0]+11)*.700-(p.to===2?.240:0)});},tira=(s,D,Z,t,o)=>s?({hace:'tira',lado:s,D,Z,t,...o}):{hace:'nada',t};
  if(que==='gol'){sal([1.700,y,z]);pel.push({t0:t1,t1:t1+.260,a:[1.450,y*.960,0]},{t0:t1+.260,t1:t1+1.200,a:[1,y*.880,0],fr:2});
    gk=p.lado&&p.gk===p.lado?tira(p.gk,Math.max(1.500,Math.abs(y)-.450),cl(z+(z>.7?-.350:.350),.150,1.600),t1+.040):tira(p.gk,D,p.Z,t1+mz(-.060,.060,p.h));fin='gol';}
  else if(que==='ataja'){const me=!p.lado,q=me||p.q;sal([-.600,y,z]);if(q)pel.push({t0:t1,t1:t1+2.400,lleva:1});else pel.push({t0:t1,t1:t1+1.200,a:[-4.200,l*mz(6.500,9,p.e),0],alto:.500,fr:1.500});gk=me?{t:t1,lado:l,alto:cl(z/2),hace:'ataja parado',saca:1}:tira(p.lado,Math.abs(y),z,t1,{saca:1,queda:q});fin='atajado';}
  else if(que==='afuera'){const k=(11+FX-.600)/11;sal([FX-.600,y*k,p.alt?.200+(z-.200)*k:Math.max(.150,z-.300)]);pel.push({t0:t1,t1:t1+1,a:[FX-2.500,y*k*1.050,0],alto:.300,fr:1.500});gk=tira(p.gk,D,p.Z,TK+.500);fin='afuera';}
  else{sal([-.120,y,z]);pel.push({t0:t1,t1:t1+1.100,a:p.tr?[-6,y*1.200,0]:[-5.500,l*mz(5.500,8,p.e),0],alto:p.tr?1.300:.600,fr:1.300});gk=tira(p.gk,D,p.Z,t1+.020);fin='afuera';}
  const d=t1+1.700;
  const g={id:'pen'+n,puesto:e?'golero':'delantero',tipo:'Penal',dura:d,t0:.1,fin,act:[{eq:e?'r':'n',r:[[0,-13,1.500],[d,-13,1.500]]},{eq:e?'n':'r',arq:1,r:esp?[[0,-.300,-m*.320],[esp,-.300,m*.320],[TK-.950,-.300,0],[TK-.550,-.450,0],[d,-.500,0]]:[[0,-.300,-m*.120],[TK-1.150,-.300,m*.200],[TK-.550,-.450,0],[d,-.500,0]]}],
    pel:[{t0:0,t1:TK,a:A},...pel],golero:{i:1,alto:0,lado:1,...gk,saca:!!gk.saca,lado:(gk.lado||1)<0?'izq':'der'}};
  return{g,que,t1,dura:d,tk:TK,plan:p,s:que==='gol'?1:0};
}
let V=null;const saca=()=>{if(!V)return;V.vivo=0;removeEventListener('resize',V.re);V=null;};
/* cambia({k,i,L,g,...}) avisa cada cosa que pasa, para que la pantalla ponga los puntitos y el cartel.
   Con o.vivo la tanda se decide a medida que se juega: sig(L) da el próximo {e, yo} o null si terminó; plan(i,e) los datos de un tiro de otro;
   cuando te toca, o.pide(tipo) muestra las zonas y X.elige(zona) sigue; arq(i) da el tiro que viene y cuándo aparece la pista; hecho(L) guarda. */
const ESP=1.150;
function tanda(el,o){
  saca();mj2d.liviano=false;FO??=fondo(P0);const R=dado((o.sem||7)+(o.vivo?o.vivo.L.length*131:0)),vi=o.vivo,L=vi?vi.L:orden(o.pen,R),K=Jugadas._K({mio:o.mio.kit,riv:o.riv.kit}),cv=el.querySelector('canvas'),li=mjLienzo(cv,{P:P0,cancha:FO,red:JC.red,palos:JC.palos,W,H,HM,PB});
  const cu=[0,0],T=[],nom=(e)=>{const q=(e?o.riv:o.mio).pat;return q[cu[e]++%q.length];},ident=i=>(o.sem||7)%997+'-'+i;
  const pon=(i,e,s,p,yo)=>T[i]={e,s,quien:nom(e),arq:(e?o.mio:o.riv).arq,n:i,...tiro(e,p,ident(i),yo?ESP:0),yo};
  if(!vi)L.forEach(([e,s],i)=>pon(i,e,s,alAzar(s,R)));else L.forEach(([e,s],i)=>{nom(e);T[i]={e,s,ya:1};});
  const J={},haz=i=>{if(!T[i]||T[i].ya)return null;if(J[i])return J[i];const x=T[i],l=lista(x.g,K);[x.quien,x.arq].forEach((q,k)=>{if(q.num)l.actores[k].base.num=q.num;if(q.car!=null)l.actores[k].base.car=q.car%16;});const j=arma(l);mj2d.acomoda(j,P0);return J[i]=j;};
  // el teléfono más alto o más largo que 844x390: se llena sin deformar, con el arco siempre entero
  const mide=()=>{const b=cv.getBoundingClientRect();if(!b.width)return;li.mide(b.width/W);};
  const X=V={vivo:1,i:0,t:0,L,T};mide();
  const C=()=>{const x=T[X.i],w=su((X.t-x.tk+.100)/.750),z=1+.140*w;return[mz(430,452,w),mz(311,292,w),z];};
  const pinta=()=>{const j=haz(X.i);if(j)li.pinta(j,X.t,C());};
  // dónde quedó el arco en la pantalla, para poner las zonas encima
  X.arco=()=>{const b=cv.getBoundingClientRect(),k=b.width/W,h=b.height/k,x=0,y=cl(311-h/2,0,HM-h),p=[P0(0,3.660,2.440),P0(0,-3.660,2.440),P0(0,3.660,0),P0(0,-3.660,0)],l=(p[0][0]+p[2][0])/2,r=(p[1][0]+p[3][0])/2,a=(p[0][1]+p[1][1])/2,c=(p[2][1]+p[3][1])/2;return{x:(l-x)*k,y:(a-y)*k,w:(r-l)*k,h:(c-a)*k};};
  const di=k=>{const x=T[X.i],g=[0,0];T.slice(0,X.i+(k==='tiro'?0:1)).forEach(q=>g[q.e]+=q.s);o.cambia&&o.cambia({k,i:X.i,L:T.map(q=>[q.e,q.s]),g,e:x.e,s:x.s,quien:x.quien,arq:x.arq,que:x.que,yo:x.yo});};
  const prox=i=>{ // el próximo tiro en la tanda que se juega
    const q=vi.sig(T.slice(0,i).map(x=>[x.e,x.s]));if(!q)return false;
    if(!q.yo){const p=planea(R,vi.plan(i,q.e));T[i]=null;pon(i,q.e,p.que==='gol'?1:0,p,q.esp);if(q.esp)T[i].yo=null;}
    else if(q.yo==='pat'){const to=R()<.5?0:2;pon(i,q.e,0,{...planea(R,{que:'gol',lado:1,alto:0,gk:0}),to,yk:to?-.300:-.040},'pat');}
    else{const a=vi.arq(i),p=planea(R,{que:a.que||'gol',lado:a.lado,alto:a.alto,gk:0});if(p.que==='gol'&&a.lado)p.y=a.lado*mz(2,2.650,p.c);pon(i,q.e,p.que==='gol'?1:0,p,'arq');T[i].pista=a.pista;}
    return true;};
  const pone=i=>{if(vi&&!T[i]&&!prox(i))return false;delete J[i-1];X.i=i;X.t=0;X.d=0;X.p=0;X.f=0;X.w=0;X.fa=T[i].yo||'';X.ps=0;di('tiro');if(X.fa)o.pide(X.fa);if(!vi)setTimeout(()=>V===X&&haz(i+1),350);if(o.quieto)quieto();return true;};
  const cierra=()=>{if(X.f)return;X.f=1;o.fin&&o.fin(T.map(q=>[q.e,q.s]));};
  const sigue=()=>{if(vi?!pone(X.i+1):X.i>=T.length-1||!pone(X.i+1))cierra();};
  /* elegiste: se rearma el tiro con lo que pasó. zona: {lado, alto}; vi.elige devuelve {que, gk} */
  X.elige=z=>{const x=T[X.i];if(!X.fa||X.d)return;const q=vi.elige(X.fa,X.i,z,x.plan),p0=x.plan,p=x.yo==='pat'?{...planea(R,{que:q.que,lado:z.lado,alto:z.alto,gk:q.gk}),to:p0.to,m:p0.m,yk:p0.yk}:{...p0,que:q.que,gk:q.gk,q:q.q};
    if(x.yo==='arq'&&q.que==='ataja'){p.gk=p0.lado;p.v=Math.min(p0.v,22);if(p0.lado&&p0.z>1.5)p.z=1.5;}
    const v=J[X.i];Object.assign(x,tiro(x.e,p,ident(X.i),ESP));delete J[X.i];const j=haz(X.i);if(x.yo==='arq'&&v)j.de={J:v,t:X.t};X.fa='';X.el=1;if(o.quieto)quieto();};
  const fue=()=>{const x=T[X.i];X.d=1;vi&&vi.hecho&&vi.hecho(T.slice(0,X.i+1).map(q=>[q.e,q.s]),x);di('fue');o.suena&&o.suena(x.s?'gol':x.que,x.e);};
  // sin animaciones: se ve quieto cómo terminó cada tiro
  const quieto=()=>{const x=T[X.i];if(X.fa){X.t=.300;pinta();if(X.fa==='arq'&&x.pista!=null)o.pista&&o.pista();return;}X.t=Math.min(x.dura-.05,x.t1+.350);pinta();fue();if(o.quieto!==1)return;setTimeout(()=>V===X&&!X.f&&sigue(),1100);};
  X.toca=()=>{if(X.f||X.fa||o.quieto)return;if(!X.d){const x=T[X.i];X.t=Math.max(X.t,x.yo?Math.min(x.tk-.150,x.t1):x.t1);return;}sigue();};
  X.re=()=>{mide();pinta();o.mueve&&o.mueve();};addEventListener('resize',X.re);
  let an=0,pr=16,cua=0;const paso=n=>{if(!X.vivo||!cv.isConnected){if(V===X)saca();return;}const d=an?Math.min(n-an,50):0;an=n;pr+=(d-pr)*.1;if(++cua>25&&pr>24){li.baja();pr=16;cua=0;}
    const x=T[X.i];if(!X.f){
      if(X.fa==='pat'){X.w+=d/1000;X.t=ESP/2*(1-Math.cos(X.w*1.500));} // esperando que elijas: el golero se mueve sobre la línea
      else{const lento=X.fa==='arq'?X.t<ESP-.450?1:.400:x.yo==='pat'&&X.t<ESP-.100?2:1;X.t+=d/1000*lento;
        if(X.fa==='arq'){if(!X.ps&&x.pista!=null&&X.t>=ESP+(x.tk-ESP)*x.pista){X.ps=1;o.pista&&o.pista();}if(X.t>=x.tk-.030)X.elige({lado:0,tarde:1});}}
      if(!X.p&&X.t>=T[X.i].tk&&!X.fa){X.p=1;o.suena&&o.suena('patea');}if(!X.d&&!X.fa&&X.t>=T[X.i].t1)fue();}
    if(X.t<=T[X.i].dura)pinta();if(X.t>T[X.i].dura-.250&&!X.f)sigue();requestAnimationFrame(paso);};
  X.ve=(i,t)=>{X.vivo=0;X.i=i;X.t=t;pinta();};X.haz=haz;
  if(!pone(vi?L.length:0)){cierra();return X;}pinta();if(!o.quieto)requestAnimationFrame(paso);return X;
}
Object.assign(window.Jugadas,{tanda,tandaSaca:saca,_orden:orden,_dado:dado});
})();
