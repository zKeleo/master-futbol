/* La prueba que se toca: corre en la página, con mj3d y mjMueve. K: camisetas y colores de piel; P: la cámara */
(async()=>{
const{K,PC,P,red,palos,cancha,W,H}=window.mjV,{BR,NA,AR}=K,{arma,su,cl}=mjMueve,rad=Math.PI/180,$=q=>document.querySelector(q);
const hacia=(a,b)=>Math.atan2(b[1]-a[1],b[0]-a[0]);
const act=(base,x,y,m,f0,r,o={})=>({base:{...base},ya0:hacia([x,y],m),f0,r:[[0,x,y],...r],...o});
const Yo=(r,o)=>act({k:BR,num:5,...PC.p3},-30.800,6.900,[-16,5],0,r,o),Bo=(r,o)=>act({k:BR,num:9,...PC.p2},-8.300,7.200,[-1,2],0,r,o),Ex=(r,o)=>act({k:BR,num:11,...PC.p1},-18.200,18.200,[-7,15],.5,r,o),
  D1=(r,o)=>act({k:NA,num:3,...PC.p4},-14.900,11.800,[-29,7],.2,r,o),D2=(r,o)=>act({k:NA,num:2,...PC.p5},-18.600,0,[-29,6.800],0,r,o),D3=(r,o)=>act({k:NA,num:6,...PC.p1},-5.200,2.200,[-14,4],.5,r,o),Go=(r,o)=>act({k:AR,num:1},-1.200,.4,[-29,6.800],.4,r,{arq:1,...o});
const J={
  filtrar:{dura:6.6,foco:[[0,-20,5],[.9,-18,5],[1.900,-8,3.500],[2.900,-4,1],[4.200,-7.500,-1.600],[6.400,-8.500,-2.600]],zoom:[[0,1],[.6,1.120],[2.100,1.600],[3.200,1.650],[4.300,1.480],[6.400,1.480]],
    actores:[
      Yo([[.9,-27.500,6.700],[1.600,-24.900,6.400],[3,-19.500,5.600],[4.600,-14,1.600],[6.400,-13,-1.500]],{gestos:[{k:'pega',t:.900,a:[-5.500,5.500],toma:2},{k:'festeja',t:3.350}]}),
      Bo([[.8,-8.200,7.500],[1.400,-7.600,7.100],[2.200,-5.700,6.200],[2.800,-4.300,5],[3.600,-4.300,2.600],[4.600,-7.300,-1.600],[6.400,-10.600,-3.800]],{gestos:[{k:'pega',t:2.820,a:[1.700,-2.700],toma:1},{k:'festeja',t:3.300}]}),
      Ex([[1,-14.300,17],[2.600,-8.500,13.500],[3.900,-7.200,8.500],[5.300,-8.400,3],[6.400,-9.100,.4]],{gestos:[{k:'festeja',t:3.500}]}),
      D1([[.9,-14.300,11.400],[2,-10.800,9.700],[2.900,-8.800,8.500],[3.700,-8.100,8.200],[6.400,-8,8.200]],{gestos:[{k:'lamenta',t:3.500}]}),
      D2([[.9,-18,1.500],[2,-14.300,4.500],[3,-11.600,6.600],[4,-10.500,7.500],[6.400,-10.400,7.600]],{gestos:[{k:'lamenta',t:3.900}]}),
      D3([[.8,-6.200,2.700],[1.700,-7.500,4],[2.800,-7.200,5],[3.600,-6.500,4.900],[6.400,-6.300,4.800]],{marca:[[0,1.900]],gestos:[{k:'lamenta',t:3.500}]}),
      Go([[1.300,-1.300,1.300],[2.500,-1.800,2],[3,-1.800,1.800],[6.400,-1.800,1.700]],{gestos:[{k:'vuela',t:2.960,s:1,fz:.8}]})],
    pelota:[{t0:0,t1:.900,lleva:0},{t0:.900,t1:2.240,pie:0},{t0:2.240,t1:2.820,lleva:1},{t0:2.820,t1:3.200,pie:1,a:[1.750,-2.600,.55]},{t0:3.200,t1:3.450,de:[1.750,-2.600,.55],a:[1.450,-2.500,0],cae:1},{t0:3.450,t1:4.250,de:[1.450,-2.500],a:[.95,-2.200],fr:2}],
    red:{t:3.200,y:-2.600,z:.55},fin:3.650,gol:1,tx:['¡Qué pase, Pereyra!','<span class="num">Minuto 34</span>, gol de Bonfiglio'],ga:[['La hinchada','+5'],['El técnico','+6']]},
  banda:{dura:5,foco:[[0,-20,5],[.8,-22,9],[2.300,-15,11],[5,-9.500,7.500]],zoom:[[0,1],[.6,1.100],[2.300,1.400],[5,1.450]],
    actores:[
      Yo([[.9,-28,7.500],[1.800,-25.700,8.200],[3.300,-20.500,7],[5,-15,4.800]],{gestos:[{k:'pega',t:.900,a:[-12,17.200],toma:3}]}),
      Bo([[1.500,-9.500,5.500],[3,-8,3.200],[5,-5,1.800]],{marca:[[1,5]]}),
      Ex([[.8,-16.200,18.200],[1.700,-14.200,17.900],[2.300,-12.300,17.300],[3.500,-8,15.500],[4.600,-4.600,13.100],[5.400,-3.200,11.700]]),
      D1([[.9,-14.500,12],[2.200,-10.600,13.300],[3.500,-7.300,12.500],[5,-4.900,9.700]],{marca:[[0,5]]}),
      D2([[1.200,-18.200,1.500],[2.800,-14.300,4],[5,-9.500,4.500]]),
      D3([[1.500,-5,3],[3,-4.500,4.200],[5,-3.300,4.600]],{marca:[[0,5]]}),
      Go([[2,-1,1.200],[3.500,-.9,2.200],[5,-.9,2.700]])],
    pelota:[{t0:0,t1:.900,lleva:0},{t0:.900,t1:2.180,pie:0,a:[-13.600,17.100,0],alto:2.900},{t0:2.180,t1:2.660,de:[-13.600,17.100,0],a:[-9.500,16.300,0],alto:.420},{t0:2.660,t1:5,lleva:2}],
    fin:3.900,tx:['Muy bien abierta','Tu compañero encara por la banda'],ga:[['El técnico','+2']]},
  afuera:{dura:5.2,foco:[[0,-20,5],[.9,-19,3],[1.900,-5,-1],[5,-4,-1.500]],zoom:[[0,1],[.6,1.100],[1.900,1.550],[5,1.600]],
    actores:[
      Yo([[.95,-27.900,6.400],[1.700,-25.800,5.700],[2.600,-24.700,5.300],[5,-24.500,5.200]],{gestos:[{k:'pega',t:.950,a:[-14,-1],toma:2},{k:'lamenta',t:2.500}]}),
      Bo([[1.500,-6.800,5],[2.500,-5,3.200],[3.700,-4.600,2.800],[5,-4.600,2.800]],{gestos:[{k:'lamenta',t:2.600}]}),
      Ex([[1.500,-14.500,16],[3,-11.500,13],[5,-10.500,12]]),
      D1([[1,-15.500,10.500],[2.500,-13,8.500],[5,-12.300,8]],{marca:[[0,5]]}),
      D2([[.8,-19,1.200],[1.500,-18.700,2],[2.700,-16.500,1.500],[5,-15,1.200]],{marca:[[0,1.500]]}),
      D3([[1.500,-5.600,1],[3,-5,-.2],[5,-4.900,-.4]],{marca:[[0,5]]}),
      Go([[1.250,-1,.4],[1.700,-.95,-.1],[5,-.95,-.1]],{gestos:[{k:'vuela',t:1.720,s:1,alto:1.300}]})],
    pelota:[{t0:0,t1:.950,lleva:0},{t0:.950,t1:2.010,pie:0,a:[-.85,-3,1.050],cur:[-1,-3.600],alto:1.100},{t0:2.010,t1:2.650,de:[-.85,-3,1.050],a:[1.900,-6.300,0],alto:.5},{t0:2.650,t1:4,de:[1.900,-6.300],a:[4.300,-8.600],fr:2}],
    fin:2.900,tx:['La sacó el golero','<span class="num">Minuto 34</span>, al córner'],ga:[['La hinchada','+1']]}};
for(const k in J)J[k]=arma(J[k]);
const lin=(l,t)=>{if(t<=l[0][0])return l[0].slice(1);for(let i=0;i<l.length-1;i++)if(t<l[i+1][0]){const u=su((t-l[i][0])/(l[i+1][0]-l[i][0]));return l[i].slice(1).map((v,k)=>v+(l[i+1][k+1]-v)*u);}return l[l.length-1].slice(1);};
try{await document.fonts.load('800 17px "Saira Condensed"','0123456789');}catch(e){}
const caja=$('.jgviva'),svg=$('.pr-ge'),L=mjLienzo($('.pr-li'),{P,red,palos,cancha,W,H});
addEventListener('message',e=>{if(e.data&&e.data.esc)L.mide(e.data.esc);});try{parent.postMessage({lista:1},'*');}catch(e){}
let quien=null;
function pinta(k,t){const j=J[k],[fx,fy]=lin(j.foco,t),[z]=lin(j.zoom,t),[a,b]=P(fx,fy),w=W/z,h=H/z,x=cl(a-w/2,0,W-w),y=cl(b-h*.52,0,H-h);L.pinta(j,t,[x+w/2,y+h/2,z],{antes:quien?null:g=>{const[a,b,e]=P(j.A[0].T[0].x,j.A[0].T[0].y);g.beginPath();g.ellipse(a,b,e*1.150,e*.620,0,0,7);g.fillStyle='rgba(255,255,255,.120)';g.fill();g.strokeStyle='#fff';g.lineWidth=2.400;g.stroke();}});if(t<1.200)svg.setAttribute('viewBox',`${x} ${y} ${w} ${h}`);}
let vivo=0,ini=0,k=null;
const est=(...c)=>{caja.className='ptd jg jgviva '+c.map(x=>'jv-'+x).join(' ');};
function deja(){k=quien=null;est('elige');pinta('filtrar',0);$('.pt-r b').textContent='0 - 0';}
function sale(q){if(k)return;k=quien=q;const j=J[q];est('va','va-'+q);
  $('.jg-tx').innerHTML=`<strong>${j.tx[0]}</strong><p>${j.tx[1]}</p>`;$('.jg-ga').innerHTML=j.ga.map(g=>`<span>${g[0]} <b>${g[1]}</b></span>`).join('');
  ini=performance.now()+180;const yo=++vivo;let fin=0;
  const paso=n=>{if(yo!==vivo)return;const t=Math.max(0,(n-ini)/1000);pinta(q,Math.min(t,j.dura));if(j.gol&&t>j.red.t)$('.pt-r b').textContent='1 - 0';if(t>j.fin&&!fin){fin=1;est('fin',j.gol?'gol':'sin');}if(t<j.dura)requestAnimationFrame(paso);};requestAnimationFrame(paso);}
document.querySelectorAll('.jg-op .btn').forEach((b,i)=>b.addEventListener('click',()=>sale(['filtrar','banda','afuera'][i])));
$('.pr-otra').addEventListener('click',()=>{vivo++;deja();});
window.mjPr={pinta,J,P,est,deja,L};
deja();
})()
