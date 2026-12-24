/* --- la tanda de penales ---
   Si tu partido se definió por penales, antes de la pantalla del final se ve la tanda, tanto si lo jugaste como si lo salteaste.
   El resultado ya lo decidió penales() (o ciPen en la selección): acá no se cambia nada, solo se muestra. La dibuja jugadas.js (mj_penal.js). */
let TN_EL=null;
function pvTanda(p){ // [los nuestros, los de ellos], o null si no hubo
  if(p.c==='sel')return p.sx&&p.sx.pen||null;
  const c=S.se.copas[p.c],t=S.mc&&S.mc.club;if(!c||p.gm!==p.gr&&!p.ida)return null;
  for(const R of(c.ko||[]).slice().reverse())if(R)for(const x of R.ties)if(!x.bye&&(x.a===t&&x.b===p.r||x.b===t&&x.a===p.r)){const q=x.pen||p.gm===p.gr&&x.pu;return q?x.a===t?q.slice():[q[1],q[0]]:null;}
  return null;
}
function tnAbre(){const p=ui.pvf,q=p&&pvTanda(p);if(q)p.tn={pen:q,sem:hash(p.h+p.a+p.f+S.year+q),ok:reduceMov()?1:0};}
const tnVa=()=>{const p=ui.pvf;return!!(p&&p.tn&&!p.tn.ok);};
// los que patean: primero el elegido, después los de arriba. Solo los que terminaron en la cancha
function tnPat(p){
  const sl=mcSlots(p.fo),y=S.mj?mjK():null,car=n=>hash(n)%16,no=k=>p.ro.some(r=>r[0]===k)||p.les.includes(k),pt=(S.mc.tac||{}).pen,ps={A:0,M:12,D:24};
  const L=p.on.map((k,i)=>({k,g:sl[i]&&sl[i][3]===0,j:k&&mcJ(k)})).filter(x=>x.j),A=L.filter(x=>!x.g&&!no(x.k)).sort((a,b)=>(b.k===pt)-(a.k===pt)||(ps[a.j[2]]??30)-a.j[5]*.6-(ps[b.j[2]]??30)+b.j[5]*.6);
  const i=A.findIndex(x=>x.k===y);if(i>3)A.splice(3,0,A.splice(i,1)[0]);
  const f=x=>({nom:pvAp(x.k),num:x.j[1],car:x.k===y?S.mj.c%16:car(x.j[0])}),g=L.find(x=>x.g)||L[0];
  const r=j=>({nom:apellidoJ(j[0],j[3]),num:j[1],car:car(j[0])}),B=p.ri.on.map(o=>o.j),h=B.find(j=>j[2]==='P')||B[0];
  return[{pat:A.length?A.map(f):[f(g)],arq:f(g)},{pat:B.filter(j=>j!==h).sort((a,b)=>(ps[a[2]]??30)-a[5]*.6-(ps[b[2]]??30)+b[5]*.6).map(r),arq:r(h)}];
}
// los puntitos: cinco por lado; en la muerte súbita se ven los últimos cinco
function tnPts(L,e,n){const v=L.slice(0,n).filter(x=>x[0]===e).map(x=>x[1]),a=Math.max(0,v.length-5,Math.floor((n-1)/2)+1-5);return`<div class="tn-p" role="img" aria-label="${v.map(x=>x?'gol':'errado').join(', ')||'todavía no patearon'}">${[0,1,2,3,4].map(i=>{const q=v[a+i];return`<i class="${q==null?'':q?'g':'x'}">${q==null?'':q?'':'<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M2.6 2.6l4.8 4.8M7.4 2.6l-4.8 4.8"/></svg>'}</i>`;}).join('')}</div>`;}
function tnCab(p,L,n,g){ // el de local a la izquierda, como en todo el partido
  const t=S.mc.club,lado=(q,e,d)=>{const N=nombre(q),x=`<div><b class="${N.length>15?'xl':N.length>10?'l':''}">${esc(N)}</b>${tnPts(L,e,n)}</div>`;return`<div class="pt-e${d?' d':''}">${d?x+dot(q):dot(q)+x}</div>`;},r=p.loc?g:[g[1],g[0]];
  return`<div class="pt-m">${p.loc?lado(t,0,0):lado(p.r,1,0)}<div class="pt-r"><b class="num">${r[0]} - ${r[1]}</b><small>Penales</small></div>${p.loc?lado(p.r,1,1):lado(t,0,1)}</div>`;
}
const vTanda=p=>`<div class="ptd jg tnd" id="tnj"><canvas class="pr-li" role="img" aria-label="La tanda de penales"></canvas>${pvCab('',`<span class="tn-r">Terminó ${pvRes(p)}</span>`,'<button class="btn" data-act="pvTn">Saltear</button>')}<div class="tn-c">${tnCab(p,[],0,[0,0])}</div><div class="tn-q" aria-live="polite"></div><div class="jg-fr" role="status"><div class="jg-fo"><i class="jg-f1"></i><i class="jg-f2"></i></div><div class="jg-tx"></div></div><button class="btn prim pr-sig" data-act="pvTn">Seguir</button></div>`;
const TN_NO={ataja:'La atajó',afuera:'Afuera',palo:'Al palo'};
function tnMonta(){
  const V=$('#tnj'),p=ui.pvf;if(!V||!tnVa()){if(TN_EL){try{Jugadas.tandaSaca();}catch(e){}TN_EL=null;}return;}
  if(TN_EL&&TN_EL.p===p){if(V!==TN_EL)V.replaceWith(TN_EL);return;}
  const nada=()=>{if(ui.pvf===p&&tnVa()){p.tn.ok=1;render();}};
  if(!mjHay()||!Jugadas.tanda){if(!V.dataset.e){V.dataset.e=1;mjCarga().then(()=>{if(mjHay()&&Jugadas.tanda)tnMonta();else nada();});}return;}
  TN_EL=V;V.p=p;const[A,B]=tnPat(p),q=p.tn.pen,C=V.querySelector('.tn-c'),Q=V.querySelector('.tn-q');
  try{const X=Jugadas.tanda(V,{mio:{kit:mjKit(S.mc.club),...A},riv:{kit:mjKit(p.r),...B},pen:q,sem:p.tn.sem,
    suena:(k,e)=>k==='patea'?son('patea',{v:.9,vel:1}):k==='gol'?sonPasa(e?'contra':'gol'):e?sonPasa('gol'):sonPasa('uh',{ya:1}),
    cambia:x=>{const fue=x.k==='fue',n=x.i+(fue?1:0);C.innerHTML=tnCab(p,x.L,n,x.g);
      Q.className='tn-q'+(x.e?' d':'')+(fue?x.s!==x.e?' si':' no2':'');Q.innerHTML=`<b>${fue?x.s?'¡Gol!':TN_NO[x.que]+(x.que==='ataja'?' '+esc(x.arq.nom):''):esc(x.quien.nom)}</b><small>${fue?esc(x.quien.nom):esc(nombre(x.e?p.r:S.mc.club))}</small>`;},
    fin:()=>{const g=q[0]>q[1],co=/^¡Campeones/.test(pvCopa(p)),[a,b]=colores(S.teams[g?S.mc.club:p.r]),F=V.querySelector('.jg-fr');F.style.setProperty('--c1',a);F.style.setProperty('--c2',b);
      V.querySelector('.jg-tx').innerHTML=`<strong>${co?'¡Campeones!':g?'¡Pasaron!':'Quedaron afuera'}</strong><p>${q[0]} a ${q[1]} en los penales</p>`;V.className='ptd jg tnd jv-fin '+(g?'jv-gol':'jv-con');Q.className='tn-q no';
      if(co)setTimeout(()=>{son('campeon');sonCalla(10);},400);p.tn.so=1;}});
    V.x=X;V.addEventListener('click',e=>{if(!e.target.closest('button'))X.toca();});
  }catch(e){console.error(e);nada();}
}
