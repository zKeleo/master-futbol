/* ---------- los puestos ----------
   Cada jugador tiene su línea (j[2]: P, D, M o A, la que usan los pases y los niveles) y su puesto exacto en j[12]: una o dos cifras, el principal y
   el segundo. Cada lugar de la cancha pide un puesto, y cuanto más lejos esté el del jugador, menos rinde. */
const PUS=[['ARQ','Arquero'],['LD','Lateral derecho'],['DFC','Defensa central'],['LI','Lateral izquierdo'],['MCD','Medio centro defensivo'],['MC','Medio centro'],['MCO','Medio centro ofensivo'],['ED','Extremo derecho'],['EI','Extremo izquierdo'],['DC','Delantero centro']];
const PU_L=c=>'PDDDMMMAAA'[c],PU_DE={P:[[0,1]],D:[[2,.5],[1,.25],[3,.25]],M:[[5,.45],[4,.32],[6,.23]],A:[[9,.44],[7,.28],[8,.28]]};
//           ARQ LD DFC LI MCD MC MCO ED EI DC
const PU_X=[[ 0,34,34,34,34,34,34,34,34,34],[34, 0, 6, 4, 8, 8,12, 5, 8,14],[34, 6, 0, 6, 5, 9,13,14,14,14],[34, 4, 6, 0, 8, 8,12, 8, 5,14],[34, 8, 5, 8, 0, 2, 6,10,10,14],[34, 8, 9, 8, 2, 0, 3, 6, 6,10],[34,12,13,12, 6, 3, 0, 3, 3, 6],[34, 5,14, 8,10, 6, 3, 0, 2, 4],[34, 8,14, 5,10, 6, 3, 2, 0, 4],[34,14,14,14,14,10, 6, 4, 4, 0]];
function puDe(j){if(!j[12]){let h=hash(j[0]+j[4])%1000/1000;for(const[c,w]of PU_DE[j[2]])if((h-=w)<0){j[12]=''+c;break;}if(!j[12])j[12]=''+PU_DE[j[2]][0][0];}return j[12];}
const puLejos=(j,c)=>{const q=puDe(j),a=PU_X[+q[0]][c];return q[1]?Math.min(a,PU_X[+q[1]][c]+1):a;};
const puj=j=>{const c=+puDe(j)[0];return`<span class="pu p${PU_L(c)}">${PUS[c][0]}</span>`;},puTx=j=>PUS[+puDe(j)[0]][1],puTx2=j=>{const q=puDe(j);return PUS[+q[0]][1]+(q[1]?`<small>También ${PUS[+q[1]][1].toLowerCase()}</small>`:'');};
// a un plantel inventado se le reparten los puestos que va necesitando
function puReparte(L){const n=Array(10).fill(0);for(const j of L)if(j[12])n[+j[12][0]]++;for(const j of L)if(!j[12]){const c=PU_DE[j[2]].slice().sort((a,b)=>(n[a[0]]+.5)/a[1]-(n[b[0]]+.5)/b[1])[0][0];j[12]=''+c;n[c]++;}}
// el puesto que pide cada lugar de la cancha
function puLugar(f,i,p,x,y){const iz=y<20,de=y>80;if(p==='P')return 0;if(p==='D')return f==='3-5-2'||!iz&&!de?2:iz?3:1;if(p==='A')return iz?8:de?7:9;
  if(f==='4-3-3'||f==='5-3-2')return y===50?4:5;if(f==='3-5-2')return iz?3:de?1:x>55?6:y<50?4:5;if(iz)return 8;if(de)return 7;return x>55?6:y<50?4:5;}
// los mejores once para esos lugares: arma uno y lo va mejorando de a cambios. vale(j,c): cuánto rinde en ese puesto
function puArma(L,C,vale,fijos=[]){
  const V=new Map(),v=(j,i)=>{if(!j)return-60;let a=V.get(j);if(!a)V.set(j,a=[]);return a[i]==null?a[i]=vale(j,C[i]):a[i];},on=C.map((_,i)=>fijos[i]||null),usa=new Set(on.filter(Boolean)),lib=on.map((j,i)=>j?-1:i).filter(i=>i>=0);
  for(const i of lib){let b=null,bv=-1e9;for(const j of L)if(!usa.has(j)){const q=v(j,i);if(q>bv){bv=q;b=j;}}if(b){on[i]=b;usa.add(b);}}
  for(let k=0,si=true;si&&k<8;k++){si=false;for(const i of lib){for(const j of L)if(!usa.has(j)&&v(j,i)>v(on[i],i)+.01){usa.delete(on[i]);on[i]=j;usa.add(j);si=true;}
    for(const q of lib)if(q!==i&&v(on[q],i)+v(on[i],q)>v(on[i],i)+v(on[q],q)+.01){[on[i],on[q]]=[on[q],on[i]];si=true;}
    for(const q of lib)if(q!==i)for(const j of L)if(!usa.has(j)&&v(on[q],i)+v(j,q)>v(on[i],i)+v(on[q],q)+.01){usa.delete(on[i]);on[i]=on[q];on[q]=j;usa.add(j);si=true;}}}
  return on;
}
// a las partidas empezadas se les pone una vez el puesto revisado (arma_datos30.py), por nombre y año. S.puV: 1 el del paquete, 3 el revisado (2 fue la v58)
async function puPone(){
  const st=S;if(!S||!S.jug||(S.puV||0)>2||S.sinElegir)return;
  try{const r=await fetch('puestos.txt');if(!r.ok)return;const t=await r.text(),M=new Map();for(let i=0;i<t.length;i+=8)M.set(t.slice(i,i+6),t.slice(i+6,i+8).trim());if(S!==st)return;
    const pon=j=>{if(j[13])return;const q=M.get(hash(j[0]+'|'+j[4]).toString(36).padStart(6,'0'));if(!q||(q==='0')!==(j[2]==='P'))return;j[12]=q;const l=PU_L(+q[0]);if((l==='D')!==(j[2]==='D'))j[2]=l;};for(const k in S.jug)S.jug[k].forEach(pon);if(S.mc)(S.mc.can||[]).forEach(c=>pon(c.j));
    puCorrige(S.jug);for(const k in S.jug)puReparte(S.jug[k]);S.puV=3;guardar();if(!pvA())render();}catch(e){}
}
