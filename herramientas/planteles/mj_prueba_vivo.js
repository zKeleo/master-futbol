/* La prueba que se toca: corre en la página, con mj3d y mjMueve. K: camisetas y colores de piel; P: la cámara */
(()=>{
const{K,PC,P,red,W,H}=window.mjV,{BR,NA,AR}=K,{arma,cuadro,su,cl}=mjMueve,rad=Math.PI/180,$=q=>document.querySelector(q);
const hacia=(a,b)=>Math.atan2(b[1]-a[1],b[0]-a[0]);
const act=(base,x,y,m,po0,f0,r,o={})=>({base:{...base},ya0:hacia([x,y],m),po0,f0,r:[[0,x,y],...r],...o});
const Yo=(r,o)=>act({k:BR,num:5,...PC.p3},-30.800,6.900,[-16,5],'lleva',0,r,o),Bo=(r,o)=>act({k:BR,num:9,...PC.p2},-8.300,7.200,[-1,2],'corre',0,r,o),Ex=(r,o)=>act({k:BR,num:11,...PC.p1},-18.200,18.200,[-7,15],'corre2',.5,r,o),
  D1=(r,o)=>act({k:NA,num:3,...PC.p4},-14.900,11.800,[-29,7],'parado',.2,r,o),D2=(r,o)=>act({k:NA,num:2,...PC.p5},-18.600,0,[-29,6.800],'marca',0,r,o),D3=(r,o)=>act({k:NA,num:6,...PC.p1},-5.200,2.200,[-14,4],'trota2',.5,r,o),Go=(r,o)=>act({k:AR,num:1},-1.200,.4,[-29,6.800],'ataja',.4,r,{arq:1,...o});
const J={
  filtrar:{dura:6.2,foco:[[0,-20,5],[.7,-18,5],[1.700,-8,3.500],[2.600,-4,1],[3.900,-7.500,-1.600],[6,-8.500,-2.600]],zoom:[[0,1],[.5,1.100],[1.900,1.550],[2.900,1.600],[4,1.450],[6,1.450]],
    actores:[
      Yo([[.6,-28,6.700],[1.300,-25.600,6.500],[2.700,-20,6],[4.300,-14.300,2],[6.200,-12.900,-2]],{gestos:[{k:'patea',t:.6},{k:'festeja',t:3.100}]}),
      Bo([[.7,-7.900,7.300],[1.300,-6.900,6.900],[1.950,-5.300,5.800],[2.450,-4.400,4.800],[2.900,-4.100,3.900],[3.700,-5.800,.6],[4.800,-9.300,-3.200],[6.200,-10.900,-4]],{gestos:[{k:'patea',t:2.450},{k:'festeja',t:3}]}),
      Ex([[1,-14.500,17],[2.400,-8.500,13.500],[3.600,-7.400,8.500],[5,-8.600,2.600],[6.200,-9.300,-.8]],{gestos:[{k:'festeja',t:3.300}]}),
      D1([[.7,-14.200,11.400],[1.700,-11.400,9.900],[2.500,-9.400,8.900],[3.300,-8.500,8.500],[6.200,-8.300,8.400]],{gestos:[{k:'lamenta',t:3.200}]}),
      D2([[.7,-18.200,1.500],[1.700,-15,4.200],[2.700,-11.800,6.500],[3.800,-10.500,7.700],[6.200,-10.400,7.800]],{gestos:[{k:'lamenta',t:3.900}]}),
      D3([[.8,-6.200,3],[1.500,-7.700,4.400],[2.450,-7.400,5.300],[3.200,-6.500,5],[6.200,-6.200,4.900]],{gestos:[{k:'lamenta',t:3.200}]}),
      Go([[1.200,-1.400,1.200],[2.300,-2,2],[2.900,-1.900,1.100],[6.200,-1.900,1]],{gestos:[{k:'vuela',t:2.540,s:1,alto:.55}],mira:[[2.150,9,-20,3]]})],
    pelota:[{t0:0,t1:.6,lleva:0},{t0:.6,t1:1.750,de:[-27.100,6.600],a:[-5.100,5.300],fr:1.350},{t0:1.750,t1:2.450,lleva:1,de:[-5.100,5.300,0]},{t0:2.450,t1:2.850,de:[-3.700,4.100],a:[1.750,-2.500,.55]},{t0:2.850,t1:3.100,de:[1.750,-2.500,.55],a:[1.450,-2.400,0]},{t0:3.100,t1:3.900,de:[1.450,-2.400],a:[.95,-2.100],fr:2}],
    red:{t:2.850,y:-2.500,z:.55},fin:3.250,gol:1,tx:['¡Qué pase, Pereyra!','<span class="num">Minuto 34</span>, gol de Bonfiglio'],ga:[['La hinchada','+5'],['El técnico','+6']]},
  banda:{dura:4.700,foco:[[0,-20,5],[.6,-22,9],[2,-15,11],[4.700,-9.500,7.500]],zoom:[[0,1],[.5,1.080],[2,1.350],[4.700,1.400]],
    actores:[
      Yo([[.62,-28.300,7.100],[1.500,-26,7.400],[3,-20.500,6.500],[4.700,-15,4.500]],{gestos:[{k:'patea',t:.62}],mira:[[.25,.75,-14,17]]}),
      Bo([[1.500,-9.500,5.500],[3,-8,3.200],[4.700,-5,1.800]]),
      Ex([[.7,-16.600,18.100],[1.500,-14.300,17.800],[2.100,-12.300,17.300],[3.200,-8.200,15.700],[4.300,-4.600,13.300],[4.700,-3.700,12.500]]),
      D1([[.8,-14.500,12],[2,-10.500,13.400],[3.200,-7.600,12.600],[4.700,-5,10]]),
      D2([[1,-18.300,1.500],[2.500,-14.500,4],[4.700,-9.500,4.500]]),
      D3([[1.500,-5,3],[3,-4.500,4.200],[4.700,-3.300,4.600]]),
      Go([[2,-1,1.200],[3.500,-.9,2.200],[4.700,-.9,2.700]])],
    pelota:[{t0:0,t1:.62,lleva:0},{t0:.62,t1:1.980,de:[-27.700,7.700],a:[-11.900,17.150],alto:3.200},{t0:1.980,t1:4.700,lleva:2,de:[-11.900,17.150,0]}],
    fin:3.600,tx:['Muy bien abierta','Tu compañero encara por la banda'],ga:[['El técnico','+2']]},
  afuera:{dura:4.800,foco:[[0,-20,5],[.7,-19,3],[1.600,-5,-1],[4.800,-4,-1.500]],zoom:[[0,1],[.5,1.080],[1.600,1.500],[4.800,1.550]],
    actores:[
      Yo([[.66,-28.200,6.500],[1.300,-26.300,5.900],[2.200,-24.900,5.500],[4.800,-24.700,5.400]],{gestos:[{k:'patea',t:.66},{k:'lamenta',t:2.050}]}),
      Bo([[1.500,-6.500,5],[2.300,-5,3.200],[3.500,-4.600,2.800],[4.800,-4.600,2.800]],{gestos:[{k:'lamenta',t:2.300}]}),
      Ex([[1.500,-14.500,16],[3,-11.500,13],[4.800,-10.500,12]]),
      D1([[1,-15.500,10.500],[2.500,-13,8.500],[4.800,-12.300,8]]),
      D2([[.6,-19,.8],[1.300,-18.800,1.600],[2.500,-16.500,1.500],[4.800,-15,1.200]]),
      D3([[1.500,-5.600,1],[3,-5,-.2],[4.800,-4.900,-.4]]),
      Go([[1.250,-1,-.1],[1.600,-.95,-.7],[1.950,-.9,-1.100],[4.800,-.9,-1.150]],{gestos:[{k:'vuela',t:1.480,s:1,alto:.9,du:.24}]})],
    pelota:[{t0:0,t1:.66,lleva:0},{t0:.66,t1:1.720,de:[-27.200,6.200],a:[-.95,-3.100,1.150],cur:[-1,-3.600],alto:1.100},{t0:1.720,t1:2.350,de:[-.95,-3.100,1.150],a:[1.900,-6.300,0],alto:.5},{t0:2.350,t1:3.700,de:[1.900,-6.300],a:[4.300,-8.600],fr:2}],
    fin:2.500,tx:['La sacó el golero','<span class="num">Minuto 34</span>, al córner'],ga:[['La hinchada','+1']]}};
for(const k in J)J[k]=arma(J[k]);
const lin=(l,t)=>{if(t<=l[0][0])return l[0].slice(1);for(let i=0;i<l.length-1;i++)if(t<l[i+1][0]){const u=su((t-l[i][0])/(l[i+1][0]-l[i][0]));return l[i].slice(1).map((v,k)=>v+(l[i+1][k+1]-v)*u);}return l[l.length-1].slice(1);};
const caja=$('.jgviva'),fondo=$('.pr-fo'),svg=$('.pr-ge'),gG=$('#pr-g'),gR=$('#pr-r'),gD=$('#pr-d'),red0=gR.innerHTML;
let foc=null;
function pinta(k,t){
  const j=J[k],c=cuadro(j,P,t),[fx,fy]=lin(j.foco,t),[z]=lin(j.zoom,t),[a,b]=P(fx,fy),w=W/z,h=H/z,x=cl(a-w/2,0,W-w),y=cl(b-h*.52,0,H-h);
  fondo.style.transform=`translate(${-x*z}px,${-y*z}px) scale(${z/1.6})`;svg.setAttribute('viewBox',`${x} ${y} ${w} ${h}`);
  gG.innerHTML=c.gente;gD.innerHTML=c.red;
  const r=j.red,d=r?t-r.t:-1;gR.innerHTML=d>0&&d<1.400?red(P,{y:r.y,z:r.z,a:.85*Math.exp(-d*3.200)*Math.cos(d*9)*cl(d/.05)}):red0;
}
let vivo=0,ini=0,k=null;
const est=(...c)=>{caja.className='ptd jg jgviva '+c.map(x=>'jv-'+x).join(' ');};
function deja(){k=null;est('elige');pinta('filtrar',0);$('.pt-r b').textContent='0 - 0';}
function sale(q){if(k)return;k=q;const j=J[q];est('va','va-'+q);
  $('.jg-tx').innerHTML=`<strong>${j.tx[0]}</strong><p>${j.tx[1]}</p>`;$('.jg-ga').innerHTML=j.ga.map(g=>`<span>${g[0]} <b>${g[1]}</b></span>`).join('');
  ini=performance.now()+180;const yo=++vivo;let fin=0;
  const paso=n=>{if(yo!==vivo)return;const t=Math.max(0,(n-ini)/1000);pinta(q,Math.min(t,j.dura));if(j.gol&&t>j.red.t)$('.pt-r b').textContent='1 - 0';if(t>j.fin&&!fin){fin=1;est('fin',j.gol?'gol':'sin');}if(t<j.dura)requestAnimationFrame(paso);};requestAnimationFrame(paso);}
document.querySelectorAll('.jg-op .btn').forEach((b,i)=>b.addEventListener('click',()=>sale(['filtrar','banda','afuera'][i])));
$('.pr-otra').addEventListener('click',()=>{vivo++;deja();});
window.mjPr={pinta,J,P,est,deja};
deja();
})()
