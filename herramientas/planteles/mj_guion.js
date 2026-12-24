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
