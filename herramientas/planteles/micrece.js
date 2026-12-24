/* ---------- crecer: el techo no está escrito en piedra ----------
   Hasta los 28 el techo se gana en la cancha: jugar seguido y con buena nota lo corre para arriba, y pasarse el año sin jugar lo frena.
   De grande también puede pasar, muy de vez en cuando: alguno explota a los 28.
   m.nt[k] = [suma de notas, partidos con nota]; m.tc[k] = lo que lleva ganado de techo en el año. */
function creceNota(j,mi,no){
  const m=S.mc,k=jk(j),e=edadJ(j);if(!no)return;const a=(m.nt=m.nt||{})[k]=m.nt[k]||[0,0];a[0]+=no;a[1]++;
  if(e>28||mi<30||j[6]-j[5]>3||j[6]>=94)return;
  const T=m.tc=m.tc||{},t0=Math.floor(T[k]||0),tope=e<=20?5:e<=23?4:e<=26?3:2;
  T[k]=Math.min(tope,(T[k]||0)+Math.max(0,no-CREC_NO)*CREC_F*(e<=23?1:.8)*Math.min(1,mi/80)*(j[6]>=84?.5:1)*32/Math.max(20,S.se.total));
  const d=Math.floor(T[k])-t0;if(d>0){j[6]=Math.min(95,j[6]+d);if(t0<2&&t0+d>=2)m.nov.push({k:'can',t:`${j[0]} viene creciendo: con lo que está jugando, puede llegar más lejos`});}
}
const CREC_NO=6.2,CREC_F=.26;
// una vez por año, alguno pega el estirón y a otro se le corta. Jugar ayuda, y jugar bien más
function canSorpresa(j,pj){
  const e=edadJ(j),q=Math.min(1,pj/20),x=Math.random(),a=((S.mc&&S.mc.nt)||{})[jk(j)],bu=a&&a[1]?Math.max(0,Math.min(1,(a[0]/a[1]-6.2)/.6)):0,t0=j[6];
  if(j[13]||e>31)return 0;
  if(e<=21){const su=.08+.09*q,ba=.13-.08*q;if(j[6]>=95&&x<su)return 0;
    if(x<su)j[6]=Math.min(96,j[6]+3+Math.floor(Math.random()*7));else if(x>1-ba)j[6]=Math.max(j[5]+1,j[6]-3-Math.floor(Math.random()*6));return j[6]-t0;}
  if(e<=28){if(x<(.03+.05*q+.12*q*bu)*(e>26?.6:1))j[6]=Math.min(94,j[6]+2+Math.floor(Math.random()*4));else if(x>.88+.12*q)j[6]=Math.max(j[5],j[6]-1-Math.floor(Math.random()*2));return Math.max(j[6],t0>94?t0:0)-t0;}
  if(j[5]<86&&x<.012+.06*q*(.3+bu)){j[5]+=2+Math.floor(Math.random()*4);j[6]=j[5];}return j[6]-t0;
}
const creceTx=(j,d)=>d<0?`${j[0]} se estancó: ya no promete tanto`:edadJ(j)>28?`${j[0]} explotó a los ${edadJ(j)}: arranca el año mejor que nunca`:`${j[0]} pegó el estirón: puede llegar más alto de lo que se pensaba`;
// en los demás clubes pasa lo mismo, sin mirarlo partido a partido
function creceOtro(j,e,bien){
  const x=Math.random();
  if(e>=22&&e<=26&&x<.09*bien){if(j[6]<92)j[6]+=1+Math.floor(Math.random()*3);}
  else if(e>=24&&e<=31&&x>.985&&j[5]<86){j[5]+=2+Math.floor(Math.random()*(j[5]>=78?3:5));if(j[6]<j[5])j[6]=j[5];}
}
/* Los paquetes traen casi el mismo margen para todos los de una edad. Acá se abre el abanico, una sola vez por partida: la mayoría queda parecida,
   unos cuantos prometen de verdad. Sale del nombre, así que es siempre igual. */
function creceAbre(st){
  if(st.cre||!st.jug)return;st.cre=1;
  for(const t in st.jug)for(const j of st.jug[t]){if(j[13])continue;const e=st.year-j[4];if(e>26||j[6]>=92)continue;
    const h=hash(j[0]+'c'+j[4])%1000/1000,g=hash(j[4]+'m'+j[0])%100/100;let x=h<.35?0:h<.7?1+2*g:h<.92?3+3*g:6+4*g;
    x*=(e<=20?1:e<=23?.85:.45)*(j[6]>=84?.4:j[6]>=76?.7:1);j[6]=Math.min(93,j[6]+Math.round(x));}
}
// los datos que faltaban (partidos, goles, puesto y el nivel que sale de eso), para las partidas empezadas con un paquete anterior. Vienen en entregas, y cada una entra una
// sola vez: S.d26 = cuántas lleva. Las arman arma_datos26.py y arma_datos27.py
const DATOS=['datos26.txt','datos26b.txt','datos26c.txt'];
async function datosPone(){
  const st=S;if(!S||!S.jug||(S.d26||0)>=DATOS.length||S.sinElegir)return;
  try{let toca=0;for(let d=S.d26||0;d<DATOS.length;d++){
      const r=await fetch(DATOS[d]);if(!r.ok)return;const t=await r.text(),M=new Map(),n=x=>parseInt(x,36);for(let i=0;i<t.length;i+=14)M.set(t.slice(i,i+6),t.slice(i+6,i+14));if(S!==st)return;
      const re=S.year<=2028,bus=j=>M.get(hash(j[0]+'|'+j[4]).toString(36).padStart(6,'0'));
      // si la partida ya nació con ese dato adentro, no se suma dos veces
      let si=0,no=0;for(const k in S.jug)for(const j of S.jug[k]){const q=!j[13]&&bus(j),a=q?n(q.slice(2,4)):0;if(a>=(d<2?40:5))j[7]<a?si++:no++;}
      if(si&&si>=no*.3){toca=1;for(const k in S.jug)for(const j of S.jug[k]){if(j[13])continue;const q=bus(j);if(!q)continue;
        j[12]=q.slice(0,2).trim();j[7]+=n(q.slice(2,4));j[8]+=n(q.slice(4,6));if(re){j[5]=Math.min(97,j[5]+n(q[6]));j[6]=Math.max(j[5],Math.min(97,j[6]+n(q[7])));}}}
      S.d26=d+1;}
    if(!toca){guardar();return;}
    puCorrige(S.jug);S.puV=1;PLANT.clear();S.jugN=(S.jugN||0)+1;if(S.mc&&!S.mj)S.teams[S.mc.club].lv=nivelJ(S.mc.club);guardar();if(!pvA())render();}catch(e){}
}
