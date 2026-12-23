/* la página de jugadas reales: corre sola en el navegador. mjV trae camisetas, cámara y dibujo de la cancha; mjGuiones, las jugadas */
(async()=>{
const{K,P,red,palos,cancha,W,H}=window.mjV,{arma,cl}=mjMueve,{lista,camara,voltea}=mjGuion,$=q=>document.querySelector(q);
try{await document.fonts.load('800 17px "Saira Condensed"','0123456789');}catch(e){}
const L=mjLienzo($('.pr-li'),{P,red,palos,cancha,W,H}),G=window.mjGuiones,J={};
addEventListener('message',e=>{if(e.data&&e.data.esc)L.mide(e.data.esc);});try{parent.postMessage({lista:1},'*');}catch(e){}
const da=i=>{if(!J[i]){const l=lista(voltea(G[i]),K);J[i]=arma(l);J[i].C=camara(J[i],P);}return J[i];};
let vivo=0,cu=0;const gol=$('.pt-r b');
function pinta(i,t){const j=da(i),n=cl(t*60,0,j.N-1.001),a=j.C[Math.floor(n)],b=j.C[Math.floor(n)+1]||a,u=n%1;L.pinta(j,t,a.map((v,k)=>v+(b[k]-v)*u));gol.textContent=j.gol!=null&&t>j.gol?(j.at==='r'?'0 - 1':'1 - 0'):'0 - 0';}
function sale(i){cu=i;const j=da(i),yo=++vivo;$('.re-ti').innerHTML=`<b>${voltea(G[i]).tipo}</b><small>Jugada ${i+1} de ${G.length}, de ${G[i].puesto}</small>`;let t=0,an=0,prom=16,cua=0;pinta(i,0);
  const paso=n=>{if(yo!==vivo)return;if(an){const d=n-an;prom+=(Math.min(d,100)-prom)*.100;t+=Math.min(d,50)/1000;if(++cua>25&&prom>22){L.baja();prom=16;cua=0;}}an=n;pinta(i,Math.max(0,t-.350));if(t-.350<j.dura)requestAnimationFrame(paso);else setTimeout(()=>da((i+1)%G.length),60);};requestAnimationFrame(paso);}
$('.re-otra').addEventListener('click',()=>sale((cu+1)%G.length));$('.re-rep').addEventListener('click',()=>sale(cu));
window.mjPr={pinta,da,P,sale,L,G,para:()=>{vivo++;}};
sale(0);
})()
