/* --- la tanda de penales ---
   Si tu partido se definió por penales, antes de la pantalla del final se ve la tanda, tanto si lo jugaste como si lo salteaste.
   El resultado ya lo decidió penales() (o ciPen en la selección): acá no se cambia nada, solo se muestra. La dibuja jugadas.js (mj_penal.js). */
let TN_EL=null;
// todos los cruces de una competición, abiertos o cerrados: copas clásicas, copas por etapas y playoffs de liga. n: partidos de cada cruce
function pvCruces(id){
  const c=S.se.copas[id],l=S.se.ligas[id],o=[],et=L=>(L&&L.etapas||[]).forEach(e=>{if(e.cup)(e.cup.ko||[]).forEach(R=>R&&R.ties.forEach(t=>o.push({t,n:R.n||1,gv:e.golVis})));if(e.cup&&e.cup.ter)o.push({t:e.cup.ter,n:1});});
  if(c){et(c.L);(c.ko||[]).forEach((R,r)=>{if(!R)return;const s=((c.plan||{}).slots||[]).find(s=>s.k!=='g'&&s.r===r);R.ties.forEach(t=>o.push({t,n:s?s.legs:1}));});}et(l);return o;
}
const pvLlave=p=>pvCruces(p.c).filter(({t})=>!t.bye&&(t.a===S.mc.club&&t.b===p.r||t.b===S.mc.club&&t.a===p.r)).pop();
function pvTanda(p){ // cómo salieron: [los nuestros, los de ellos], o null si no hubo
  if(p.c==='sel')return p.sx&&p.sx.pen||null;if(!S.mc)return null;
  const x=pvLlave(p);if(!x)return null;const q=x.n>2?p.gm===p.gr&&x.t.pu:x.t.w&&x.t.pen&&x.t.pen;return q?x.t.a===S.mc.club?q.slice():[q[1],q[0]]:null;
}
// terminado el partido y antes de anotarlo: ¿se define por penales?
function pvVaPen(p){
  if(p.c==='sel'){const s=S.mj&&S.mj.sl,ci=S.mj&&S.mj.ci;if(!s||!ci||!s.k||s.k==='am'||s.k==='el')return false;if(s.k==='rep'){const q=ci.rp.res[0];return s.i===1&&!!q&&q[0]+p.gm===q[1]+p.gr;}return ci[s.k].st>=3&&p.gm===p.gr;}
  const x=pvLlave(p);if(!x||x.t.w)return false;if(x.n!==2)return p.gm===p.gr;
  const t=x.t,l=t.legs[0];if(!l||t.legs[1])return false;const y=t.a===S.mc.club?[p.gm,p.gr]:[p.gr,p.gm];return l[0]+y[0]===l[1]+y[1]&&!(x.gv&&l[0]!==y[1]);
}
const pvVp=p=>{if(!pvVaPen(p))return 0;const x=p.c!=='sel'&&pvLlave(p);return x?x.n:1;}; // cuántos partidos tiene la llave, si se va a penales
const tnTx=p=>{const[a,b]=p.tn.pen,g=a>b;return`${p.tn.se?g?'Se lo llevaron':'Lo perdieron':g?'Pasaron':'Quedaron afuera'}, ${a} a ${b} en los penales.`;};
/* --- la tanda que se juega (Mi jugador) ---
   Se juega antes de anotar el partido: el resultado queda en p.tp y penales() (o la selección) usa ese. p.tj guarda lo que va saliendo, así cerrar el juego no la reinicia.
   Los de los demás entran 74 de cada 100, un poco más o menos según el nivel. Los tuyos dependen de dónde le pegues, de tu remate y de si el golero adivina;
   si sos golero, de que adivines el lado y de tus reflejos. Medido con t_tanbal.py. */
const TJ_P=.740,tjDif=p=>Math.max(-25,Math.min(25,S.teams[S.mc.club].lv-S.teams[p.r].lv))*.0013;
const tjToca=p=>!!(S.mj&&p&&p.mj&&!p.mj.no&&p.st==='fin'&&p.on.includes(p.mj.k)&&!p.vac.includes(p.on.indexOf(p.mj.k))&&!p.les.includes(p.mj.k)&&!p.ro.some(r=>r[0]===p.mj.k)&&pvVaPen(p));
const tjArq=()=>S.mj.pu===0;
function tjSig(L,x){ // a quién le toca, o null si ya se definió
  const g=[0,0],n=[0,0];for(const[e,s]of L){g[e]+=s;n[e]++;}
  if(n[0]<=5&&n[1]<=5&&!(n[0]===5&&n[1]===5)){for(const e of[0,1])if(g[e]>g[1-e]+5-n[1-e])return null;}else if(n[0]===n[1]&&g[0]!==g[1])return null;
  return{e:L.length%2?1-x:x,n:n[L.length%2?1-x:x]};
}
const tjLado=r=>r<.4?1:r<.8?-1:0,tjQ=k=>mjLim((S.mj.q[k]||50)-(p=>p?Math.max(0,40-pvPiernas(p,p.mj.k))*.15:0)(pvA()),10,99);
/* patear: [chance de errar el arco, chance de que la ataje si el golero va para ahí] */
function tjTiro(z,r){return!z.lado?z.alto?[.120-r*.0007,.750]:[.015,.950]:z.alto?[mjLim(.420-r*.0036,.05,.4),.140]:[mjLim(.180-r*.0016,.02,.17),mjLim(.620-r*.0034,.25,.6)];}
const tjTx=z=>{const m=tjTiro(z,tjQ('rem'))[0];return m<.040?'Fácil':m<.110?'Parejo':m<.250?'Difícil':'Muy difícil';};
function tjNuevo(p){return{x:Math.random()<.5?0:1,L:[],sem:hash(p.h+p.a+p.f+S.year+Math.random()),pre:Math.random()<.5?1:-1,u:[]};}
function tjRes(q,gk){ // lo que pasa cuando pateás: q = zona
  const[m,s]=tjTiro(q,tjQ('rem'));if(Math.random()<m)return{que:Math.random()<.35?'palo':'afuera',gk};if(gk===q.lado&&Math.random()<s)return{que:'ataja',gk};return{que:'gol',gk};
}
// el golero rival tiene un lado preferido, y se avisa
const tjGk=tj=>{const r=Math.random();return r<.500?tj.pre:r<.720?0:-tj.pre;};
function tjPlan(p,e){ // un tiro de otro
  const g=Math.random()<TJ_P+(e?-1:1)*tjDif(p),r=Math.random(),l=tjLado(Math.random()),que=g?'gol':r<.620?'ataja':r<.840?'afuera':'palo',x=Math.random();
  return{que,lado:l,alto:Math.random()<.4,gk:que==='ataja'?l:que==='gol'?!l?(x<.5?1:-1):x<.560?-l:x<.930?l:0:x<.6?-l||1:l||-1};
}
/* atajar: el que patea ya eligió; la pista acierta más y llega antes cuanto mejores son tus reflejos */
function tjArqTiro(p,tj){const r=tjQ('ref'),l=tjLado(Math.random()),ok=Math.random()<mjLim(.400+r*.0025,.4,.66),o=[1,0,-1].filter(x=>x!==l);tj.pi=ok?l:o[Math.random()<.5?0:1];return{lado:l,alto:Math.random()<.35,que:Math.random()<.080?(Math.random()<.3?'palo':'afuera'):'gol',pista:mjLim(.780-r*.0058,.18,.6)};}
function tjAtaja(p,z,plan){const r=tjQ('ref');if(plan.que!=='gol')return{que:plan.que,gk:z.lado};const s=!plan.lado?.880:mjLim(.200+r*.0045-(plan.alto||plan.z>.9?.10:0)+tjDif(p)*2,.1,.75);return z.lado===plan.lado&&Math.random()<s?{que:'ataja',gk:z.lado,q:Math.random()<.4}:{que:'gol',gk:z.lado};}
function tjVivo(p){
  const tj=p.tj;return{L:tj.L,sig:L=>{const q=tjSig(L,tj.x);if(!q)return null;const N=p.tnA[0].pat.length;return{e:q.e,yo:tjArq()?q.e===1?'arq':null:q.e===0&&q.n%N===p.tnA[0].yo?'pat':null};},plan:(i,e)=>tjPlan(p,e),arq:()=>tjArqTiro(p,tj),
    elige:(k,i,z,plan)=>k==='pat'?tjRes(z,tjGk(tj)):tjAtaja(p,z,plan),
    hecho:(L,x)=>{tj.L=L;if(x.yo){tj.u.push([x.yo,x.que]);const b=p.mj,bien=x.yo==='pat'?x.s:x.que==='ataja';if(x.yo==='pat'){b.t+=bien?1.5:-2.5;b.h+=bien?3:-6;}else if(bien){b.t+=2.5;b.h+=6;}}guardarYa();}};
}
// si la salteás, lo que falta se sortea; los tuyos también, con tus números y una zona cualquiera
function tjResto(p){const tj=p.tj;for(let i=0;i<80;i++){const q=tjSig(tj.L,tj.x);if(!q)break;const N=p.tnA?p.tnA[0].pat.length:10,yo=tjArq()?q.e===1:q.e===0&&q.n%N===(p.tnA?p.tnA[0].yo:-1);let s;
  if(!yo)s=tjPlan(p,q.e).que==='gol';else if(tjArq()){const a=tjArqTiro(p,tj);s=tjAtaja(p,{lado:tjLado(Math.random())},{...a,z:a.alto?1.2:.3}).que==='gol';}else s=tjRes({lado:tjLado(Math.random()),alto:Math.random()<.4},tjGk(tj)).que==='gol';
  tj.L=[...tj.L,[q.e,s?1:0]];}}
function tjCierra(p){ // terminó: queda el resultado y sigue todo como siempre
  if(!p.tj||p.tp)return;tjResto(p);p.tp=[0,1].map(e=>p.tj.L.filter(x=>x[0]===e&&x[1]).length);
  const u=p.tj.u;if(u.length){const pa=u[0][0]==='pat',n=u.filter(x=>x[1]===(pa?'gol':'ataja')).length,tx=pa?n===u.length?'Tu penal, adentro':n?`Metiste ${n} de ${u.length} penales`:{ataja:'Te atajaron el penal',afuera:'Tu penal se fue afuera',palo:'Tu penal dio en el palo'}[u[0][1]]:n?`Atajaste ${n===1?'un penal':n+' penales'}`:'No atajaste ninguno';
    p.mj.j.push([pvM(p),tx,'En la tanda',n?pa?'bien':'bien':'mal']);if(p.no&&p.no[p.mj.k])p.no[p.mj.k]=+mjLim(p.no[p.mj.k]+(pa?n===u.length?.2:-.4:n*.4-.1),2.5,10).toFixed(1);}
  p.vp=pvVp(p);ui.pvf=pvCierra();p.tn={pen:p.tp,se:p.vp>2,sem:p.tj.sem,ok:0,vi:1};
}
// terminó el partido: si te toca, primero se juega la tanda; si no, se anota y se mira
function pvTermina(){
  const p=pvA();if(p.tj||tjToca(p)){if(!p.tj){p.tj=tjNuevo(p);son('pito3');guardarYa();}return;}
  p.vp=pvVp(p);ui.pvf=pvCierra();tnAbre();sonFinal();
}
function tnAbre(){const p=ui.pvf,q=p&&p.vp&&pvTanda(p);if(q)p.tn={pen:q,se:p.vp>2,sem:hash(p.h+p.a+p.f+S.year+q),ok:reduceMov()?1:0};}
const tnP=()=>{const p=ui.pvf||pvA();return p&&(p.tn&&!p.tn.ok||p.tj&&!p.tp)?p:null;},tnVa=()=>!!tnP();
// los que patean: primero el elegido, después los de arriba. Solo los que terminaron en la cancha
function tnPat(p){
  const sl=mcSlots(p.fo),y=S.mj?mjK():null,car=n=>hash(n)%16,no=k=>p.ro.some(r=>r[0]===k)||p.les.includes(k),pt=(S.mc.tac||{}).pen,ps={A:0,M:12,D:24};
  const L=p.on.map((k,i)=>({k,g:sl[i]&&sl[i][3]===0,j:k&&mcJ(k)})).filter(x=>x.j),A=L.filter(x=>!x.g&&!no(x.k)).sort((a,b)=>(b.k===pt)-(a.k===pt)||(ps[a.j[2]]??30)-a.j[5]*.6-(ps[b.j[2]]??30)+b.j[5]*.6);
  const i=A.findIndex(x=>x.k===y);if(i>2)A.splice(2,0,A.splice(i,1)[0]);
  const f=x=>({nom:pvAp(x.k),num:x.j[1],car:x.k===y?S.mj.c%16:car(x.j[0])}),g=L.find(x=>x.g)||L[0];
  const r=j=>({nom:apellidoJ(j[0],j[3]),num:j[1],car:car(j[0])}),B=p.ri.on.map(o=>o.j),h=B.find(j=>j[2]==='P')||B[0];
  return[{pat:A.length?A.map(f):[f(g)],arq:f(g),yo:A.findIndex(x=>x.k===y)},{pat:B.filter(j=>j!==h).sort((a,b)=>(ps[a[2]]??30)-a[5]*.6-(ps[b[2]]??30)+b[5]*.6).map(r),arq:r(h)}];
}
// los puntitos: cinco por lado; en la muerte súbita se ven los últimos cinco
function tnPts(L,e,n){const v=L.slice(0,n).filter(x=>x[0]===e).map(x=>x[1]),a=Math.max(0,v.length-5,Math.floor((n-1)/2)+1-5);return`<div class="tn-p" role="img" aria-label="${v.map(x=>x?'gol':'errado').join(', ')||'todavía no patearon'}">${[0,1,2,3,4].map(i=>{const q=v[a+i];return`<i class="${q==null?'':q?'pt-si':'pt-no'}"></i>`;}).join('')}</div>`;}
function tnCab(p,L,n,g){ // el de local a la izquierda, como en todo el partido
  const t=S.mc.club,lado=(q,e,d)=>{const N=nombre(q),x=`<div><b class="${N.length>15?'xl':N.length>10?'l':''}">${esc(N)}</b>${tnPts(L,e,n)}</div>`;return`<div class="pt-e${d?' d':''}">${d?x+dot(q):dot(q)+x}</div>`;},r=p.loc?g:[g[1],g[0]];
  return`<div class="pt-m">${p.loc?lado(t,0,0):lado(p.r,1,0)}<div class="pt-r"><b class="num">${r[0]} - ${r[1]}</b><small>Penales</small></div>${p.loc?lado(p.r,1,1):lado(t,0,1)}</div>`;
}
const vTanda=p=>`<div class="ptd jg tnd" id="tnj"><canvas class="pr-li" role="img" aria-label="La tanda de penales"></canvas>${pvCab('',`<span class="tn-r">Terminó ${pvRes(p)}</span>`,'<button class="btn" data-act="pvTn">Saltear</button>')}<div class="tn-c">${tnCab(p,[],0,[0,0])}</div><div class="tn-z"></div><div class="tn-q" aria-live="polite"></div><div class="jg-fr" role="status"><div class="jg-fo"><i class="jg-f1"></i><i class="jg-f2"></i></div><div class="jg-tx"></div></div><button class="btn prim pr-sig" data-act="pvTn">Seguir</button></div>`;
const TN_NO={ataja:'La atajó',afuera:'Afuera',palo:'Al palo'};
function tnMonta(){
  const V=$('#tnj'),p=tnP();if(!V||!p){if(TN_EL){try{Jugadas.tandaSaca();}catch(e){}TN_EL=null;}return;}
  if(TN_EL&&TN_EL.p===p){if(V!==TN_EL)V.replaceWith(TN_EL);return;}
  const nada=()=>{if(tnP()===p){tjCierra(p);p.tn.ok=1;render();}};
  if(!mjHay()||!Jugadas.tanda){if(!V.dataset.e){V.dataset.e=1;mjCarga().then(()=>{if(mjHay()&&Jugadas.tanda)tnMonta();else nada();});}return;}
  TN_EL=V;V.p=p;const[A,B]=tnPat(p),vi=!!p.tj&&!p.tp,q=vi?null:p.tn.pen,C=V.querySelector('.tn-c'),Q=V.querySelector('.tn-q'),Z=V.querySelector('.tn-z');p.tnA=[A,B];Object.defineProperty(p,'tnA',{enumerable:false});
  try{const X=Jugadas.tanda(V,{mio:{kit:mjKit(S.mc.club),...A},riv:{kit:mjKit(p.r),...B},...(vi?{vivo:tjVivo(p)}:{pen:q}),sem:vi?p.tj.sem:p.tn.sem,quieto:reduceMov()?1:0,
    pide:k=>tjZonas(V,Z,p,k),pista:()=>{const b=Z.querySelector(`[data-l="${p.tj.pi}"]`);b&&b.classList.add('pis');const m=Q.querySelector('small');if(m)m.textContent=`Parece que va ${p.tj.pi?p.tj.pi>0?'a la izquierda':'a la derecha':'al medio'}`;},mueve:()=>tjPone(V,Z),
    suena:(k,e)=>k==='patea'?(Z.innerHTML='',son('patea',{v:.9,vel:1})):k==='gol'?sonPasa(e?'contra':'gol'):e?sonPasa('gol'):sonPasa('uh',{ya:1}),
    cambia:x=>{const fue=x.k==='fue',n=x.i+(fue?1:0);C.innerHTML=tnCab(p,x.L,n,x.g);
      if(!x.yo||fue)Z.innerHTML='';const tuyo=x.yo&&!fue;Q.className='tn-q'+(x.e?' d':'')+(fue?x.s!==x.e?' si':' no2':'');Q.innerHTML=tuyo?x.yo==='pat'?`<b>Te toca patear</b><small>El golero suele ir a la ${p.tj.pre>0?'izquierda':'derecha'}</small>`:`<b>Te toca atajar</b><small>Patea ${esc(x.quien.nom)}. Elegí antes de que le pegue</small>`:`<b>${fue?x.s?'¡Gol!':x.yo==='arq'&&x.que==='ataja'?'¡La atajaste!':TN_NO[x.que]+(x.que==='ataja'?' '+esc(x.arq.nom):''):esc(x.quien.nom)}</b><small>${fue?esc(x.quien.nom):esc(nombre(x.e?p.r:S.mc.club))}</small>`;},
    fin:()=>{if(vi)tjCierra(p);const q=p.tn.pen,g=q[0]>q[1],co=/^¡Campeones/.test(pvCopa(p)),[a,b]=colores(S.teams[g?S.mc.club:p.r]),F=V.querySelector('.jg-fr');F.style.setProperty('--c1',a);F.style.setProperty('--c2',b);
      V.querySelector('.jg-tx').innerHTML=`<strong>${co?'¡Campeones!':p.tn.se?g?'¡Se lo llevaron!':'Lo perdieron':g?'¡Pasaron!':'Quedaron afuera'}</strong><p>${q[0]} a ${q[1]} en los penales</p>`;V.className='ptd jg tnd jv-fin '+(g?'jv-gol':'jv-con');Q.className='tn-q no';
      if(co)setTimeout(()=>{son('campeon');sonCalla(10);},400);p.tn.so=1;}});
    V.x=X;V.addEventListener('click',e=>{const b=e.target.closest('.tn-z button');if(b){e.stopPropagation();const z={lado:+b.dataset.l,alto:b.dataset.a==='1'};Z.querySelectorAll('button').forEach(q=>q.classList.toggle('eli',q===b));Z.classList.add('ya');son('toca',{v:.8});X.elige(z);return;}if(!e.target.closest('button'))X.toca();});
  }catch(e){console.error(e);nada();}
}
// las zonas del arco para tocar: seis para patear, tres para atajar
function tjZonas(V,Z,p,k){
  const L=[[1,'izquierda'],[0,'medio'],[-1,'derecha']],b=(l,n,a)=>`<button data-l="${l}" data-a="${a}" aria-label="${k==='pat'?`${a?'Arriba':'Abajo'}, ${n}`:n[0].toUpperCase()+n.slice(1)}"><span>${k==='pat'?tjTx({lado:l,alto:!!a}):n[0].toUpperCase()+n.slice(1)}</span></button>`;
  Z.className='tn-z '+k;Z.innerHTML=k==='pat'?[1,0].flatMap(a=>L.map(([l,n])=>b(l,n,a))).join(''):L.map(([l,n])=>b(l,n,0)).join('');requestAnimationFrame(()=>tjPone(V,Z));
}
function tjPone(V,Z){const X=V.x;if(!X||!Z.firstChild)return;const a=X.arco();Object.assign(Z.style,{left:a.x+'px',top:a.y+'px',width:a.w+'px',height:a.h+'px'});}
