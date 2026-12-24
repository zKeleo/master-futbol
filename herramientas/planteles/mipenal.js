/* --- un penal en medio del partido ---
   No agrega goles: uno de cada diez goles es de penal, y algunos de los tiros atajados o errados también (cerca de uno cada tres partidos, entran tres de cada cuatro).
   Si nadie está mirando se anota y listo. Si lo estás mirando, queda en p.pe, se ve (o se juega, en Mi jugador, si te toca) y recién ahí se anota.
   El sorteo es aparte del azar del partido. */
let PE_GOL=.10,PE_AT=.010,PE_TI=.0025;
function peSale(p,e,tipo,x){ // x: [jugador, lugar] nuestro, o el rival
  if(p.pe||!x||p.ag>0&&p.xt>=p.ag||p.min<2)return false;
  const R=(s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;})(hash(p.h+p.a+p.f+S.year+'|'+pvM(p)+'|'+e+p.ti+p.po.toFixed(4)));
  if(R()>=(tipo==='gol'?PE_GOL:tipo==='at'?PE_AT:PE_TI))return false;
  const que=tipo==='gol'?'gol':tipo==='at'?'ataja':R()<.55?'afuera':'palo',mk=p.mj?p.mj.k:null,en=mk&&p.on.includes(mk)&&!p.les.includes(mk),sl=mcSlots(p.fo),uno=l=>l.length?l[Math.floor(R()*l.length)]:null,ap=j=>apellidoJ(j[0],j[3]);let q;
  if(!e){let[k,i]=x;const T=(S.mc.tac||{}).pen,z=p.on.indexOf(T);if(!S.mj&&T&&z>=0&&!p.les.includes(T)){k=T;i=z;}
    const yo=p.mira&&en&&S.mj.pu&&R()<Math.max(.12,Math.min(.75,.300+((S.mj.q.rem||50)-60)*.008));if(yo){k=mk;i=p.on.indexOf(mk);}
    const v=uno(p.on.filter((o,n)=>o&&o!==k&&sl[n]&&sl[n][3]>0)),f=uno(p.ri.on.filter(o=>o.j[2]==='D'||o.j[2]==='M'));q={e,que,k,i,yo:yo?'pat':null,fa:f?ap(f.j):'',a:v?pvAp(v):''};}
  else{const v=uno(p.ri.on.filter(o=>o!==x&&o.j[2]!=='P')),f=uno(p.on.filter((o,n)=>o&&sl[n]&&sl[n][3]>0&&!(S.mj&&o===mk)));q={e,que,x:Math.max(0,x.x),nom:ap(x.j),num:x.j[1],car:hash(x.j[0])%16,yo:p.mira&&en&&!S.mj.pu?'arq':null,fa:f?pvAp(f):'',a:v?ap(v.j):''};}
  q.m=pvM(p);q.sem=Math.floor(R()*1e9);if(p.mira)p.pe=q;else{p.pe=q;peAnota(p);}return true;
}
function peAnota(p){ // lo que pasó con el penal, al partido
  const q=p.pe,g=q.que==='gol',e=q.e,mk=p.mj&&p.mj.k,kr=(p.ri.on.find(o=>o.j[2]==='P')||{}).j,di=(t,h)=>p.ev.push([q.m,t,e,h]),err=q.que==='palo'?'lo tiró al palo':'lo tiró afuera';delete p.pe;
  p.ti[e]++;if(g||q.que==='ataja')p.ar[e]++;p.y=50;p.x=e?10:90;
  if(!e){const n=pvAp(q.k);if(g){p.gm++;p.go.push([0,q.k,q.i,q.m]);di('gol',`¡Gol de <b>${n}</b>, de penal!`);}else if(q.que==='ataja')di('at',`${kr?esc(apellidoJ(kr[0],kr[3])):'El arquero'} le ataja el penal a <b>${n}</b>`);else di('ti',`<b>${n}</b> tuvo un penal y ${err}`);}
  else{const n=esc(q.nom);if(g){p.gr++;p.go.push([1,q.x,0,q.m]);di('gol',`Gol de ${n}, de penal, para ${esc(nombre(p.r))}`);}else if(q.que==='ataja'){p.at=(p.at||0)+1;di('at',`¡${p.on[0]?pvAp(p.on[0]):'El arquero'} le ataja el penal a <b>${n}</b>!`);}else di('ti',`<b>${n}</b> tuvo un penal y ${err}`);}
  if(q.yo){const b=p.mj,pa=q.yo==='pat',ok=pa?g:q.que==='ataja';b.r+=pa?ok?.9:-1:ok?1.1:q.que==='gol'?-.05:.1;b.t+=pa?ok?3:-3:ok?4:0;b.h+=pa?ok?5:-5:ok?7:0;
    b.j.push([q.m,pa?'Penal':'Te patearon un penal',{gol:pa?'Gol tuyo':`Gol de ${q.nom}`,ataja:pa?'Te lo atajaron':'Lo atajaste',afuera:pa?'Se fue afuera':'Se fue afuera',palo:'Dio en el palo'}[q.que],pa&&ok?'gol':ok?'bien':!pa&&q.que!=='gol'?'afuera':'mal']);}
}
let PE_X=null;
const peEn=()=>!!(PE_X&&PE_X.el.isConnected);
function peVe(p,sigue){ // se muestra encima del partido. sigue: lo que falta hacer de ese minuto
  if(peEn())return;const q=p.pe,V0=$('.ptd.viv');if(!q||!V0)return;clearTimeout(tPv);
  const fin=()=>{if(PE_X&&PE_X.p===p&&PE_X.ya)return;if(PE_X)PE_X.ya=1;pvCon(()=>peAnota(p));try{Jugadas.tandaSaca();}catch(e){}if(el)el.remove();PE_X=null;guardarYa();sigue?sigue():render();};let el=null;
  if(reduceMov()&&!q.yo)return fin();
  if(!mjHay()||!Jugadas.tanda){if(MJ_NO)return fin();mjCarga().then(()=>{if(pvA()===p&&p.pe)mjHay()?peVe(p,sigue):fin();});return;}
  if(q.yo&&q.el)q.yo2=1; // ya había elegido cuando se cerró el juego: se ve lo que pasó
  const t=S.mc.club,de=q.e?p.r:t,G=pvCon(()=>tnPat(p)),yo=q.yo&&!q.el?q.yo:null;
  const pat=q.e?{nom:q.nom,num:q.num,car:q.car}:(j=>({nom:pvAp(q.k),num:j[1],car:p.mj&&q.k===p.mj.k?S.mj.c%16:hash(j[0])%16}))(mcJ(q.k));
  el=document.createElement('div');el.className='ptd jg tnd pnl';el.id='pnl';
  el.innerHTML=`<canvas class="pr-li" role="img" aria-label="Penal para ${esc(nombre(de))}"></canvas>${pvCab('','<span></span>','<button class="btn" type="button" data-pnl="1">Saltear</button>')}${pvCon(()=>pvMarca(p))}<div class="tn-z"></div><div class="tn-q" aria-live="polite"></div>`;V0.parentNode.append(el);
  const Q=el.querySelector('.tn-q'),Z=el.querySelector('.tn-z'),falta=q.fa?`Falta de ${esc(q.fa)}${q.a?' a '+esc(q.a):''}`:'',po=(c,b,s)=>{Q.className='tn-q'+c;Q.innerHTML=`<b>${b}</b><small>${s}</small>`;};
  p.tj=null;const pi={pi:0},decide=(k,z,plan)=>{const r=k==='pat'?tjRes(z,tjGk()):tjAtaja(p,z,plan);q.que=r.que;q.el=1;guardarYa();return r;};
  const X=Jugadas.tanda(el,{mio:{kit:mjKit(t),pat:[pat],arq:G[0].arq},riv:{kit:mjKit(p.r),pat:[pat],arq:G[1].arq},sem:q.sem,quieto:reduceMov()?1:0,
    vivo:{L:[],sig:L=>L.length?null:{e:q.e,yo,esp:1},plan:()=>{const l=[1,-1,1,-1,0][q.sem%5],x=q.sem%97/97;return{que:q.que,lado:l,alto:q.sem%7<3,gk:q.que==='ataja'?l:q.que==='gol'?!l?1:x<.560?-l:x<.930?l:0:x<.6?-l||1:l||-1};},arq:()=>tjArqTiro(p,pi),elige:(k,i,z,plan)=>decide(k,z,plan)},
    suena:(k,e)=>k==='patea'?(Z.innerHTML='',son('patea',{v:.9,vel:1})):k==='gol'?sonPasa(e?'contra':'gol'):e?sonPasa(q.yo==='arq'&&k==='ataja'?'gol':'uh',{riv:1,ya:1}):sonPasa('uh',{ya:1}),
    pide:k=>tjZonas(el,Z,p,k),pista:()=>{const b=Z.querySelector(`[data-l="${pi.pi}"]`);b&&b.classList.add('pis');const m=Q.querySelector('small');if(m)m.textContent=`Parece que va ${pi.pi?pi.pi>0?'a la izquierda':'a la derecha':'al medio'}`;},mueve:()=>tjPone(el,Z),
    cambia:x=>{if(x.k!=='fue'){if(yo)po('',yo==='pat'?'¡Penal! Te toca patear':'¡Penal! Te toca atajar',yo==='pat'?`${falta?falta+'. ':''}Tocá a dónde le pegás`:`Patea ${esc(pat.nom)}. Elegí antes de que le pegue`);else{po('','¡Penal para '+esc(nombre(de))+'!',falta);setTimeout(()=>{if(PE_X&&PE_X.el===el&&!PE_X.fue)po('',esc(pat.nom),'Patea el penal');},1700);}return;}
      PE_X&&(PE_X.fue=1);Z.innerHTML='';if(x.s){const M=el.querySelector('.pt-m'),d=document.createElement('div');d.innerHTML=pvCon(()=>pvMarca({...p,gm:p.gm+(x.e?0:1),gr:p.gr+(x.e?1:0)}));const n=d.firstChild;n.classList.add(x.e?'golr':'gol');M.replaceWith(n);}const bien=x.s!==x.e;po(bien?' si':' no2',x.s?'¡Gol!':q.yo==='arq'&&x.que==='ataja'?'¡La atajaste!':TN_NO[x.que]+(x.que==='ataja'?' '+esc(x.arq.nom):''),esc(pat.nom));},
    fin});
  el.x=X;PE_X={el,p,x:X};son('pito');
  el.addEventListener('click',e=>{e.stopPropagation();sonCtx();if(e.target.closest('[data-pnl]')){if(yo&&!q.el){const l=tjLado(Math.random());if(yo==='pat')decide(yo,{lado:l,alto:Math.random()<.4},null);else{const a=tjArqTiro(p,pi);decide(yo,{lado:l},{...a,z:a.alto?1.2:.3});}}fin();return;}
    const b=e.target.closest('.tn-z button');if(b){const z={lado:+b.dataset.l,alto:b.dataset.a==='1'};Z.querySelectorAll('button').forEach(q=>q.classList.toggle('eli',q===b));Z.classList.add('ya');X.elige(z);return;}X.toca();});
}
