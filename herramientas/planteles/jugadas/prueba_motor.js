// pasa guiones.json por el motor de verdad y mide: gente encimada, saltos de la pelota, qué tan cerca del guion queda cada uno
global.window=global;const fs=require('fs'),D='/home/claude/guion/';for(const f of['mj_captura.js','mj_fig3d.js','mj_mueve.js'])(0,eval)(fs.readFileSync(D+f,'utf8'));
const hy=Math.hypot;
function conv(g){const P=g.pel,A=g.act.map((a,i)=>({r:a.r,arq:a.arq,base:{},gestos:[],f0:(i*.37)%1,ya0:0,marca:a.eq!==(/defensa|golero/.test(g.puesto)?'r':'n')&&!a.arq?[[0,99]]:null}));
 const b0=P[0].de||(P[0].lleva!=null?g.act[P[0].lleva].r[0].slice(1):[0,0]);
 A.forEach(a=>{if(!a.marca)delete a.marca;const q=a.r[1];a.ya0=Math.atan2(b0[1]-a.r[0][2],b0[0]-a.r[0][1]);});
 P.forEach((z,k)=>{if(z.lleva!=null&&z.t0<.01){const r=A[z.lleva].r;A[z.lleva].ya0=Math.atan2(r[1][2]-r[0][2],r[1][1]-r[0][1]);}});
 const pel=P.map((z,k)=>{const s={...z};delete s.vel;delete s.para;if(z.lleva!=null)return{t0:z.t0,t1:z.t1,lleva:z.lleva};if(z.pie!=null){const G=A[z.pie].gestos;
   if(z.cab){G.push({k:'salta',t:z.t0});s.de=[...(P[k-1]?.a||[0,0,2.2])];delete s.pie;}else{s.cual=G.filter(q=>q.k==='pega').length;G.push({k:'pega',t:z.t0,a:[z.a[0],z.a[1]],toma:z.vel>17?2:z.vel<11?3:1});}}
   if(z.de)s.de=z.de.slice();return s;});
 if(g.golero&&g.golero.hace==='vuela'){A[g.golero.i].gestos.push({k:'vuela',t:g.golero.t-(g.fin==='gol'?0:.2),s:g.golero.lado==='izq'?1:-1,alto:g.golero.alto,fz:.8});}
 return{dura:g.dura,actores:A,pelota:pel};}
module.exports={conv};
if(require.main===module){const L=JSON.parse(fs.readFileSync(D+'guiones.json')),ids=process.argv.slice(2);let nv=0;for(const g of L){if(ids.length&&!ids.includes(g.id))continue;let J;try{J=mjMueve.arma(conv(g));}catch(e){console.log(g.id,'ERROR',e.message);continue;}
 const o=[],n=J.A.length;for(let i=0;i<n;i++)for(let j=0;j<i;j++){let m=9,t=0;for(let k=0;k<J.N;k++){const d=hy(J.A[i].T[k].x-J.A[j].T[k].x,J.A[i].T[k].y-J.A[j].T[k].y);if(d<m){m=d;t=k/60;}}if(m<.9)o.push(`${j}-${i} a ${m.toFixed(2)} en ${t.toFixed(1)}`);}
 // la pelota: salto entre cuadros y cambios bruscos mientras la llevan
 const cor=g.pel.map(z=>z.t0);let pv=null;for(let k=1;k<J.N;k++){const a=J.B[k-1],b=J.B[k],t=k/60,v=[(b.x-a.x)*60,(b.y-a.y)*60],s=hy(...v);if(s>40)o.push(`salto pelota ${(s/60).toFixed(2)} m en ${t.toFixed(2)}`);
  if(pv&&!cor.some(c=>Math.abs(c-t)<.06)&&hy(v[0]-pv[0],v[1]-pv[1])>4)o.push(`tirón pelota ${hy(v[0]-pv[0],v[1]-pv[1]).toFixed(1)} m/s en ${t.toFixed(2)}`);pv=v;}
 // lejos del guion
 J.A.forEach((a,i)=>{if(a.arq)return;let m=0,t=0;const r=a.r;for(let k=0;k<J.N;k+=6){const q=a.T[k];let c=0;while(c<r.length-2&&r[c+1][0]<k/60)c++;const u=Math.min(1,(k/60-r[c][0])/(r[c+1][0]-r[c][0]||1)),x=r[c][1]+(r[c+1][1]-r[c][1])*u,y=r[c][2]+(r[c+1][2]-r[c][2])*u,d=hy(q.x-x,q.y-y);if(d>m){m=d;t=k/60;}}if(m>1.5)o.push(`${i} se aparta ${m.toFixed(1)} m del guion en ${t.toFixed(1)}`);});
 nv+=o.length;if(o.length)console.log(g.id,o.join(' | '));}console.log('avisos',nv);}
