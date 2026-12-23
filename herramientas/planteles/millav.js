/* ---------- las llaves de una copa, enteras en la pantalla ----------
   La final en el medio y cada mitad del cuadro a un costado, como se ve por televisión. Entran las últimas cuatro rondas (desde octavos); las
   anteriores van aparte, en lista. Tocando un cruce se ven abajo sus partidos. Los cruces se ordenan de atrás para adelante con lo que ya se
   sabe; cuando la ronda siguiente se sortea, no se dibuja la línea hasta que esté. */
const LL_NO=/^(club|c\.?a\.?|ca|cd|cf|fc|sc|ac|as|ss|sv|rc|rcd|ud|afc|de|del|la|el|los|las|do|da|dos|y|and|deportivo|deportes|atlético|atletico|sporting|real|unión|union|the)$/i;
// tres letras por club, sin repetir dentro del mismo cuadro
function llSiglas(ids){
  const o={},ya=new Set(),li=x=>(x||'').normalize('NFD').replace(/[^A-Za-z0-9 ]/g,'').toUpperCase(),X=ids.map(id=>{const W=nombre(id).split(/[\s.-]+/).filter(Boolean),V=W.filter(w=>!LL_NO.test(w)),A=V.length?V:W;return{id,W,A,p:li(A[0]).slice(0,3)};}).sort((a,b)=>a.W.length-b.W.length),hay={};
  for(const x of X)hay[x.p]=(hay[x.p]||0)+1;
  for(const{id,W,A,p}of X){const q=li(A[1]),z=li(A.join('')),dos=p.slice(0,1)+q.slice(0,2),C=[A.length>2?A.slice(0,3).map(w=>li(w)[0]).join(''):'',hay[p]>1&&q?dos:'',hay[p]>1&&W[0]!==A[0]?li(W[0])[0]+p.slice(0,2):'',p,dos,p.slice(0,2)+q.slice(0,1),...[...z.slice(2)].map(c=>z.slice(0,2)+c)].filter(s=>s&&s.length===3);
    const s=C.find(s=>!ya.has(s))||z.slice(0,3);ya.add(s);o[id]=s;}
  return o;
}
function llOrden(T){ // T[r]: cruces de cada ronda o null. Devuelve los índices ordenados
  const O=T.map(t=>t?t.map((_,i)=>i):null),sabe=T.map(()=>false);let k=T.length-1;while(k>=0&&!T[k])k--;
  for(let r=k-1;r>=0;r--){const L=[],de=t=>T[r].findIndex((x,i)=>x.w===t&&!L.includes(i));for(const i of O[r+1]){const n=T[r+1][i];for(const t of[n.a,n.b]){const j=t?de(t):-1;if(j>=0)L.push(j);}}
    sabe[r]=L.length===T[r].length;T[r].forEach((_,i)=>{if(!L.includes(i))L.push(i);});O[r]=L;}
  return{O,sabe};
}
const llTot=(t,k)=>t.tot?t.tot[k]:t.legs.length===1?t.legs[0][k]:t.legs.length?t.legs.reduce((s,l)=>s+l[k],0):'';
function llCruce(t,k,sig,sel,cl=''){
  if(!t)return`<div class="lk vac ${cl}"><i></i><i></i></div>`;
  const f=(id,q)=>id?`<span class="${t.w===id?'g':t.w?'p':''}${mcMio(id)?' mio':''}">${dot(id)}<b${sig[id].length===3&&/[MW]/.test(sig[id])?' class="w"':''}>${sig[id]}</b>${t.bye?'':`<em>${llTot(t,q)}${t.pen?`<sup>${t.pen[q]}</sup>`:''}</em>`}</span>`:'<span class="p"><i class="dot"></i><b>-</b></span>';
  return`<button class="lk ${cl}${sel?' sel':''}" data-act="llVer" data-v="${k}" aria-pressed="${!!sel}" aria-label="${esc(nombre(t.a))}${t.b?` contra ${esc(nombre(t.b))}`:' pasa directo'}">${f(t.a,0)}${t.bye?'<span class="p dir">pasa directo</span>':f(t.b,1)}</button>`;
}
// la copa, en los dos tonos de las piezas del juego
const LL_COPA='<svg class="ll-co" viewBox="0 0 64 60" aria-hidden="true"><path d="M16 9H5c0 13 5 20 14 22M48 9h11c0 13-5 20-14 22" fill="none" stroke="#D9A92B" stroke-width="4.500"/><path d="M14 3h36v14c0 13-7 22-18 22S14 30 14 17z" fill="#F7D259"/><path d="M32 3h18v14c0 13-7 22-18 22z" fill="#E0AE2E"/><path d="M20 7h5v11c0 5 1 9 3 12-5-3-8-8-8-14z" fill="#FFF0B0"/><path d="M28 38h8v8h-8z" fill="#C4922A"/><path d="M19 46h26l3 11H16z" fill="#F7D259"/><path d="M32 46h13l3 11H32z" fill="#E0AE2E"/></svg>';
/* rondas: [{n, ties:[{a,b,w,bye,legs,tot,pen,nota}]} o {n, ties:null}]; ver(r,i): los partidos de ese cruce */
function vCuadro(clave,rondas,ver){
  const N=rondas.length,D=Math.max(0,N-4),ini=rondas.findIndex((r,i)=>!rondas[i+1]||!rondas[i+1].ties),V=ui.ll&&ui.ll.c===clave?ui.ll:{c:clave,v:N<2||ini<D?ini:'c',s:null},T=rondas.map(r=>r.ties),ids=[...new Set(T.flat().filter(Boolean).flatMap(t=>[t.a,t.b]).filter(Boolean))],sig=llSiglas(ids);
  let s=V.s&&T[+V.s.split('.')[0]]&&T[+V.s.split('.')[0]][+V.s.split('.')[1]]?V.s:null;if(!s){const L=[];T.forEach((t,r)=>t&&(V.v==='c'?r>=D:r===V.v)&&t.forEach((x,i)=>!x.bye&&L.push([r,i,x])));const m=L.filter(x=>mcMio(x[2].a)||mcMio(x[2].b)).pop()||L.pop();s=m?m[0]+'.'+m[1]:null;}
  const chips=D?`<div class="seg ll-c">${rondas.slice(0,D).map((r,i)=>`<button data-act="llRon" data-v="${i}" aria-pressed="${V.v===i}">${r.n}</button>`).join('')}<button data-act="llRon" data-v="c" aria-pressed="${V.v==='c'}">Desde ${rondas[D].n.toLowerCase()}</button></div>`:'';
  let h;
  if(V.v!=='c'){const r=V.v,L=T[r];nm=Object.fromEntries(ids.map(x=>[x,esc(nombre(x))])),D0=L?L.filter(t=>t.bye):[];h=L?`<div class="ll-l">${L.map((t,i)=>t.bye?'':llCruce(t,r+'.'+i,nm,s===r+'.'+i,'an')).join('')}</div>${D0.length?`<p class="nota">${D0.length===1?'Pasa':'Pasan'} directo a la ronda siguiente: ${lista(D0.map(t=>nm[t.a]))}.</p>`:''}`:'<p class="nota">Se define más adelante.</p>';}
  else{
    const Q=rondas.slice(D),U=T.slice(D),{O,sabe}=llOrden(U),n=Q.length,cant=r=>1<<(n-1-r),col=(r,lado)=>{const c=cant(r)/2,A=U[r]?O[r].slice(lado?c:0,lado?c*2:c):Array(c).fill(-1);return`<div class="ll-r${lado?' d':''}${sabe[r]?r<n-2?' li':' lz':''}${r&&sabe[r-1]?' vi':''}"><h3>${Q[r].n.replace(' de final','')}</h3><div>${Array.from({length:c},(_,i)=>{const x=A[i];const sig1=r<n-1&&x!=null&&x>=0&&U[r][x]&&U[r][x].w,nx=sig1&&U[r+1]&&U[r+1].find(q=>q.a===sig1||q.b===sig1),br=nx&&nx.w===sig1;return`<div class="ce${br?' br':''}">${llCruce(x==null||x<0?null:U[r][x],(r+D)+'.'+x,sig,s===(r+D)+'.'+x)}</div>`;}).join('')}</div></div>`;};
    const f=U[n-1]&&U[n-1][0],w=f&&f.w,fila=(id,q)=>id?`<span class="${w===id?'g':w?'p':''}${mcMio(id)?' mio':''}">${dot(id)}<b class="${/\S{12,}/.test(nombre(id))?'u':nombre(id).length>12?'xl':nombre(id).length>8?'l':''}">${esc(nombre(id))}</b><em>${llTot(f,q)}${f.pen?`<sup>${f.pen[q]}</sup>`:''}</em></span>`:'';
    h=`<div class="ll n${n}">${Array.from({length:n-1},(_,r)=>col(r,0)).join('')}<div class="ll-f">${LL_COPA}${w?`<strong class="${/\S{11,}|.{17,}/.test(nombre(w))?'l':''}">${dot(w)}<span>${esc(nombre(w))}</span></strong>`:'<h3>Final</h3>'}${f?`<button class="lk fi${s===(N-1)+'.0'?' sel':''}" data-act="llVer" data-v="${N-1}.0" aria-pressed="${s===(N-1)+'.0'}">${fila(f.a,0)}${fila(f.b,1)}</button>`:'<div class="lk fi vac"><i></i><i></i></div>'}</div>${Array.from({length:n-1},(_,r)=>col(n-2-r,1)).join('')}</div>`;
  }
  const[a,b]=(s||'').split('.').map(Number),t=s&&T[a]&&T[a][b];
  return`<div class="cuadro" data-c="${esc(clave)}" data-vi="${V.v}">${chips}${h}${t&&!t.bye?`<div class="ll-d"><p><span><b>${rondas[a].n}</b>${t.pen&&t.w?`. Pasó ${esc(nombre(t.w))} por penales, ${Math.max(...t.pen)} a ${Math.min(...t.pen)}`:t.nota?'. '+t.nota:''}</span></p><div>${ver(a,b)||'<p class="nota">Todavía no se jugó.</p>'}</div></div>`:''}</div>`;
}
function cuadroCopa(cup,id){
  const R=cup.plan.R,F=cup.def.finalUnica,rs=Array.from({length:R},(_,r)=>({n:nombreRonda(cup,r),ties:cup.ko[r]?cup.ko[r].ties:null})),leg=(t,r,k)=>{const l=t.legs[k],dos=!(r===R-1&&F)&&cup.def.llavesIV;return dos&&k===0?[t.b,t.a,l[1],l[0]]:[t.a,t.b,l[0],l[1]];};
  return vCuadro('c'+id,rs,(r,i)=>{const t=cup.ko[r].ties[i],dos=!(r===R-1&&F)&&cup.def.llavesIV;return t.legs.map((l,k)=>{const m=leg(t,r,k),g=goles(id,'k'+r+'.'+k,t.a,t.b,l[0],l[1]);return`<div class="ll-p">${dos?`<small>${k?'Vuelta':'Ida'}</small>`:''}${partido(m,{gl:llGoles(m,m[0]===t.a?g:[g[1],g[0]])})}</div>`;}).join('');});
}
const llGoles=(m,g)=>{const x=(tid,A)=>{const P=plantel(tid,S.se.year),o=[];for(const[j,mi]of A){const q=o.find(z=>z[0]===j);if(q)q[1].push(mi);else o.push([j,[mi]]);}return o.map(([j,ms])=>`<i>${esc(P[j].ap)} ${ms.map(mTx).join(', ')}</i>`).join('');};return m[2]+m[3]?`<div class="gl"><span>${x(m[0],g[0])}</span><span></span><span>${x(m[1],g[1])}</span></div>`:'';};
