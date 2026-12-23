/* pasa una jugada real (posiciones cada décima de segundo) al motor: quién la lleva, cuándo le pega y a dónde, y qué hace el golero */
(()=>{
const{K,PC,P,red,W,H,R}=window.mjV,{BR,NA,AR,AQ}=K,{arma,cuadro,su,cl}=mjMueve,$=q=>document.querySelector(q),hy=Math.hypot;
const PI=Object.values(PC);
function pasa(j){
  if(!j.vuelta){j.vuelta=1;const y=j.pel.reduce((s,p)=>s+p[1],0);if(y<0){j.tipo=j.tipo.replace(/izquierda|derecha/g,x=>x==='derecha'?'izquierda':'derecha');for(const p of j.pel)p[1]*=-1;for(const g of j.jug)for(const p of g.xy)if(p)p[1]*=-1;}}
  const N=j.pel.length,F=10,B=j.pel,cerca=[];
  const vb=n=>{const a=B[Math.max(0,n-1)],b=B[Math.min(N-1,n+1)];return hy(b[0]-a[0],b[1]-a[1])*F/2;};
  // quién la tiene en cada cuadro: el que está encima, si la pelota va a su ritmo
  for(let n=0;n<N;n++){let m=1.900,q=-1;j.jug.forEach((g,i)=>{const p=g.xy[n];if(!p)return;const d=hy(p[0]-B[n][0],p[1]-B[n][1]);if(d<m){m=d;q=i;}});if(q>=0){const g=j.jug[q].xy,a=g[Math.max(0,n-1)]||g[n],b=g[Math.min(N-1,n+1)]||g[n],v=hy(b[0]-a[0],b[1]-a[1])*F/2;if(vb(n)>v+5.500||(B[n][2]||0)>1.300)q=-1;}cerca.push(q);}
  // tramos: se borran los de un solo cuadro que se cuelan en el camino de un pase
  let T=[];for(let n=0;n<N;){let m=n;while(m<N&&cerca[m]===cerca[n])m++;T.push({q:cerca[n],a:n,b:m-1});n=m;}
  T=T.filter((t,i)=>t.q<0||t.b>t.a+1||i===0);const U=[];for(const t of T){const u=U[U.length-1];if(u&&u.q===t.q)u.b=t.b;else if(t.q>=0||!u)U.push({...t});}
  const V=U.filter(t=>t.q>=0);if(!V.length)return null;V[0].a=0;let pre=0;
  const G=j.jug.map(()=>[]),pel=[];let gol=null,fin=(N-1)/F;
  V.forEach((t,i)=>{const s=V[i+1],t0=Math.max(pre,t.a/F),ult=!s;let t1=ult?(j.final==='gol'||t.b<N-4?Math.max(t0+.350,t.b/F):fin):Math.max(t0+.350,t.b/F);
    if(ult&&t1>=fin-.050){pel.push({t0,t1:fin,lleva:t.q});return;}
    let de=s?s.a/F:fin;if(de-t1<.200&&s){de=t1+.200;s.a=Math.min(s.b,Math.ceil(de*F));}
    if(!s){for(let n=t.b+1;n<N;n++){const v=vb(n),p=B[n];if(p[0]>.300){de=n/F;break;}if(n>t.b+3&&v<2.500){de=n/F;break;}}}
    const f=B[Math.min(N-1,Math.round(de*F))],a=[f[0],f[1],0],o=j.jug[t.q].xy[t.b],d=hy(f[0]-o[0],f[1]-o[1]),vel=d/(de-t1);t1=Math.max(t1,.450);if(de<t1+.250)de=t1+.250;if(t1>fin-.300){pel.push({t0,t1:fin,lleva:t.q});V.length=i+1;return;}pre=de;
    pel.push({t0,t1,lleva:t.q});G[t.q].push({k:'pega',t:t1,a:[f[0],f[1]],toma:vel>17?2:d<9?3:1,tz:1});
    const mz=Math.max(0,...B.slice(t.b,Math.round(de*F)+1).map(p=>p[2]||0)),alto=mz>1.600?Math.min(4,1.230*(de-t1)**2*1.200):0,enarco=j.final==='gol'?1:j.final!=='afuera'&&f[0]>-.200&&Math.abs(f[1])<3.800;
    if(!s&&enarco){a[0]=1.700;a[1]=cl(f[1],-3,3);a[2]=.500;gol=de;pel.push({t0:t1,t1:de,pie:t.q,a});pel.push({t0:de,t1:de+.260,de:a,a:[1.450,a[1]*.950,0],cae:1});}
    else{pel.push({t0:t1,t1:de,pie:t.q,a,alto});if(!s&&de<fin-.100){const g=B[N-1];pel.push({t0:de,t1:fin,de:a,a:[g[0],g[1],0],fr:1.600});}}
    // el golero: si el remate le pasa lejos del cuerpo, vuela
    j.jug.forEach((g,k)=>{if(!g.arq||t.q===k||vel<11)return;const n=Math.min(N-1,Math.round(de*F)),p=g.xy[n]||g.xy[0];if(p[0]<-14||f[0]<-7)return;const u=cl((p[0]-o[0])/((a[0]-o[0])||1)),y=o[1]+(a[1]-o[1])*u,dy=y-p[1],tp=t1+(de-t1)*u;if(Math.abs(dy)>.700)G[k].push({k:'vuela',t:tp-(gol?.120:.260),s:dy<0?1:-1,alto:.9,fz:cl(Math.abs(dy)/2.200,.400,1)});});});
  const ju=j.jug.map((g,i)=>({g,i})),yo=j.jug[j.yo],cl9={n:0,r:0};
  const nu=q=>q.arq?1:[9,10,7,11,8,5,6,3,2,4,14,15,16,17][cl9[q.eq]++%14];
  const at=j.puesto==='defensa'||j.puesto==='golero'?'r':'n';
  const act=ju.map(({g,i})=>{const r=[];for(let n=0;n<g.xy.length;n+=3)if(g.xy[n])r.push([n/F,...g.xy[n]]);const s=G[i];if(gol){const ta=gol+.200+(i%5)*.060;if(g.eq===at&&!g.arq)s.push({k:'festeja',t:ta});else if(!g.arq&&i%2)s.push({k:'lamenta',t:ta+.300});}
    return{base:{k:g.arq?(g.eq==='n'?AQ:AR):g.eq==='n'?BR:NA,num:nu(g),...PI[(i*5+2)%PI.length]},ya0:Math.atan2(B[0][1]-g.xy[0][1],B[0][0]-g.xy[0][0]),f0:(i*.370)%1,r,gestos:s,arq:g.arq?1:0,marca:g.eq!==at&&!g.arq?[[0,99]]:null,yo:i===j.yo};});
  return{dura:gol?Math.max(fin,gol+1.800):fin,actores:act.map(a=>a.marca?a:(delete a.marca,a)),pelota:pel.sort((a,b)=>a.t0-b.t0),gol};
}
const LJ=window.mjReales,fondo=$('.pr-fo'),svg=$('.pr-ge'),gG=$('#pr-g'),gR=$('#pr-r'),gD=$('#pr-d'),red0=gR.innerHTML,L={};
const da=k=>{if(!L[k]){const j=LJ.find(q=>q.id===k),m=pasa(j);L[k]=arma(m);
    // la cámara sigue a la pelota, suave y mirando un poco hacia el arco
    const B=L[k].B,C=[];let x=null;for(let n=0;n<L[k].N;n++){let a=0,b=0,c=0;for(let i=-20;i<=45;i+=5){const q=B[cl(n+i,0,L[k].N-1)];a+=cl(q.x,-60,0);b+=q.y;c++;}const[p,r]=P(a/c*.860-1.500,b/c*.850);x=x?[x[0]+(p-x[0])*.060,x[1]+(r-x[1])*.060]:[p,r];C.push(x);}L[k].C=C;}return L[k];};
function pinta(k,t){const J=da(k),n=Math.round(cl(t,0,J.dura)*60),[a,b]=J.C[Math.min(J.N-1,n)],z=1.900+.150*su(t/2),w=W/z,h=H/z,x=cl(a-w/2,0,W-w),y=cl(b-h*.500,0,H-h);
  fondo.style.transform=`translate(${-x*z}px,${-y*z}px) scale(${z/1.6})`;svg.setAttribute('viewBox',`${x} ${y} ${w} ${h}`);
  const c=cuadro(J,(p,q,r)=>P(p,q,r),t,[x-14,y-6,x+w+14,y+h+30]);gG.innerHTML=c.gente;gD.innerHTML=c.red;const d=J.gol?t-J.gol:-1,q=J.gol&&J.B[Math.round(J.gol*60)];gR.innerHTML=d>0&&d<1.400?red(P,{y:q.y,z:.5,a:.85*Math.exp(-d*3.200)*Math.cos(d*9)*cl(d/.05)}):red0;$('.pt-r b').textContent=d>0?(LJ.find(q=>q.id===k).puesto.match(/golero|defensa/)?'0 - 1':'1 - 0'):'0 - 0';}
let vivo=0,cu=0;
const caja=$('.jgviva'),ti=$('.re-ti');
function sale(i){cu=i;const k=LJ[i].id,J=da(k),yo=++vivo,ini=performance.now()+700;ti.innerHTML=`<b>${LJ[i].tipo[0].toUpperCase()+LJ[i].tipo.slice(1)}</b>`;caja.classList.remove('jv-fin');pinta(k,0);let f=0;
  const paso=n=>{if(yo!==vivo)return;const t=Math.max(0,(n-ini)/1000);pinta(k,Math.min(t,J.dura));if(t<J.dura)requestAnimationFrame(paso);};requestAnimationFrame(paso);}
$('.re-otra').addEventListener('click',()=>sale((cu+1)%LJ.length));$('.re-rep').addEventListener('click',()=>sale(cu));
window.mjPr={pinta,da,J:new Proxy({},{get:(o,k)=>da(k)}),P,est(){},pasa,sale,para:()=>{vivo++;}};
sale(0);
})()
