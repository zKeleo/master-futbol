/* ---------- la historia: carreras, retiro, vitrina e historial ----------
   Cada partida tiene un id propio (S.hi.id) que no se repite aunque se borre y se empiece otra en el mismo lugar. Con él se guarda una ficha chica en una base aparte (master-futbol-historial):
   {id, mo: 'mc' técnico | 'mj' futbolista | 'sim', n, c cara, p país, nu, pu, d y h (años), e edad, est: 'curso'|'retiro'|'borrada', g partida, tr: tramos por club, ti: títulos, nu: números, an: temporadas, mo: momentos}
   No depende de la partida ni del paquete: los escudos y trofeos van en miniatura. Borrar una partida no borra su ficha. Nada de esto usa el azar del juego */
// de espaldas hay tres futbolistas (0 castaño, 1 negro, 2 rubio); las caras que no se parecen a ninguno se despiden de frente
const HI_PIEL={0:0,1:0,2:1,3:2,4:0,5:1,6:0,8:0,10:1,11:2,14:1},HI_MAX=150,HI_DT=75,HI_DT0=60;let hiDBp=null,HIL=null,HI_IMG=new Map();
const hiNuevoId=()=>{try{return'h'+[...crypto.getRandomValues(new Uint32Array(3))].map(x=>x.toString(36)).join('');}catch(e){return'h'+Date.now().toString(36)+performance.now().toString(36).replace('.','');}};
function hiDB(){return hiDBp||(hiDBp=new Promise((ok,mal)=>{if(!window.indexedDB)return mal(new Error('sin base'));const r=indexedDB.open('master-futbol-historial',1);r.onupgradeneeded=()=>r.result.createObjectStore('c',{keyPath:'id'});r.onsuccess=()=>{const d=r.result;d.onversionchange=()=>{d.close();hiDBp=null;};d.onclose=()=>{hiDBp=null;};ok(d);};r.onerror=()=>mal(r.error);r.onblocked=()=>mal(new Error('trabada'));}).catch(e=>{hiDBp=null;throw e;}));}
const hiTr=(modo,fn)=>hiDB().then(d=>new Promise((ok,mal)=>{let v;const t=d.transaction('c',modo);const r=fn(t.objectStore('c'));if(r)r.onsuccess=()=>{v=r.result;};t.oncomplete=()=>ok(v);t.onerror=t.onabort=()=>mal(t.error);}));
const hiEdadDT=(st=S)=>{const D=st.mc.dt;return D.e+(st.year-(D.y||st.year));};
const hiRet=(st=S)=>st.mj?st.mj.ret:st.mc&&st.mc.ret;

/* ---- armar la ficha ---- de cualquier partida, abierta o no. an: la que ya estaba guardada, para no perder lo que la partida ya olvidó */
function hiFicha(st,an){
  const S0=S;try{S=st;return hiFicha2(st,an);}finally{S=S0;}
}
function hiFicha2(st,an){
  const mj=st.mj,m=st.mc,mo=mj?'mj':m?'mc':'sim',ret=hiRet(st),H=mj?mj.his:m?m.his:[],eq=t=>st.teams[t],nom=t=>{const e=eq(t);return e?String(e.n):'Un club';};
  const f={id:st.hi.id,v:1,mo,n:'',c:0,p:'',pn:'',d:st.year,h:st.year,e:0,est:ret?'retiro':'curso',g:st.gid||'p1',cl:[],tr:[],ti:[],q:{},an:[],mm:[],pk:String((st.pack||{}).nombre||''),t:Date.now()};
  const ci=t=>{let i=f.cl.findIndex(x=>x.t===t);if(i<0){const e=eq(t)||{n:'Un club',c1:'#2A3F70',c2:'#A7B2C8'};i=f.cl.push({t,n:nom(t),q:escCol(e),s:e.escudo?1:0})-1;}return i;};
  const fo=(y,t,n)=>{const v=an&&an.ti.find(x=>x.y===y&&x.n===n);if(v&&v.f&&v.f.i)return v.f;const id=trIdDe(y,t,n);return id?trFoto(id):v?v.f:trFotoLimpia(trDeId(n));};
  const cla=(y,t,n)=>{const id=trIdDe(y,t,n),c=id&&comp(id);return c?trClase(c):((an&&an.ti.find(x=>x.y===y&&x.n===n))||{}).k||'copa';};
  if(mo==='sim'){
    const lp=ligas().filter(l=>l.p===st.miPais).sort((a,b)=>(a.tier||1)-(b.tier||1))[0]||ligas()[0],g={};f.n=String(st.miPais&&st.paises[st.miPais]||f.pk);f.p=st.miPais||'';f.pn=f.n;f.d=st.hist.length?st.hist[0].year:st.year;f.h=st.hist.length?st.hist[st.hist.length-1].year:st.year;
    for(const h of st.hist){const u=lp&&h.ligas[lp.id];if(!u)continue;for(const t of campeonesDe(u)){g[t]=(g[t]||0)+1;ci(t);f.ti.push({y:h.year,c:ci(t),n:String(u.name||lp.name),k:'liga',f:trFoto(lp.id)});}}
    f.q={tp:st.hist.length,cp:Object.keys(g).length};const T=Object.entries(g).sort((a,b)=>b[1]-a[1]);if(T[0]){f.q.mx=T[0][1];f.q.mt=nom(T[0][0]);f.cl.sort((a,b)=>(g[b.t]||0)-(g[a.t]||0));for(const x of f.ti)x.c=0;let i=0;for(const h of st.hist){const u=lp&&h.ligas[lp.id];if(u)for(const t of campeonesDe(u))f.ti[i++].c=f.cl.findIndex(x=>x.t===t);}f.cl=f.cl.map(x=>({...x,k:g[x.t]}));}
    f.lg=lp?String(lp.name):'';f.mm=hiMomSim(f);return hiUne(f,an);
  }
  const D=mj?mj:m.dt;f.n=String(D.n||(mj?'Tu futbolista':'Tu técnico')).slice(0,40);f.c=+D.c||0;f.p=String(D.p||'');f.pn=String(st.paises[f.p]||'');f.e=ret?ret.e:mj?st.year-mjJNac(st):hiEdadDT(st);if(mj){f.nu=mj.nu;f.pu=mj.pu;}
  const act=!ret&&!st.se.fin,Y=H.map(h=>h.y);f.d=Y.length?Y[0]:st.year;f.h=ret?ret.y:st.year;
  const asc=(y,t)=>{const h=st.hist.find(x=>x.year===y);return h?Object.values(h.ligas).some(l=>l.asc&&l.asc.includes(t)):null;},des=(y,t)=>{const h=st.hist.find(x=>x.year===y);return h?Object.values(h.ligas).some(l=>(l.desc||l.baja||[]).includes&&(l.desc||l.baja||[]).includes(t)):null;};
  const paso=(y,t,x)=>{let u=f.tr[f.tr.length-1];const c=ci(t);if(!u||u.c!==c)f.tr.push(u={c,d:y,h:y,pj:0,ti:0,n:0});u.h=y;u.n++;u.pj+=x.pj||0;u.ti+=x.ti||0;};
  for(const h of H){
    const c=ci(h.t),v=an&&an.an.find(x=>x.y===h.y),ti=(h.camp?1:0)+h.cop.length,b=h.b||[h.pj||0,0,0,0];
    const a={y:h.y,c,l:String(h.l||''),pos:h.pos,ti,pj:b[0]};if(mj){a.g=h.g;a.a=h.a;a.no=h.no;a.nv=h.nv;}else{a.b=b.slice(0,4);a.ok=h.ok?1:0;}
    const s=asc(h.y,h.t),d=des(h.y,h.t);if(s==null?v&&v.as:s)a.as=1;if(d==null?v&&v.de:d)a.de=1;f.an.push(a);paso(h.y,h.t,{pj:b[0],ti});
    if(h.camp)f.ti.push({y:h.y,c,n:String(h.l),k:cla(h.y,h.t,h.l),f:fo(h.y,h.t,h.l)});for(const n of h.cop)f.ti.push({y:h.y,c,n:String(n),k:cla(h.y,h.t,n),f:fo(h.y,h.t,n)});
  }
  if(act||!H.length){const t=m.club,b=mj?[mj.an.pj]:m.bal;paso(st.year,t,{pj:b[0]});if(!mj)f.ac={y:st.year,b:m.bal.slice(0,4)};else f.ac={y:st.year,pj:mj.an.pj,g:mj.an.g,a:mj.an.a};}
  const s=k=>f.an.reduce((x,a)=>x+(a[k]||0),0),A=f.ac||{};
  f.q=mj?{pj:s('pj')+(A.pj||0),g:s('g')+(A.g||0),a:s('a')+(A.a||0)}:{pj:s('pj')+(A.b?A.b[0]:0),ga:f.an.reduce((x,a)=>x+a.b[1],0)+(A.b?A.b[1]:0)};
  f.q.ti=f.ti.length;f.q.cl=f.cl.length;f.q.as=s('as');f.q.tp=f.an.length+(act?1:0)||1;f.mm=hiMom(f);return hiUne(f,an);
}
const mjJNac=st=>{for(const t in st.jug)for(const j of st.jug[t])if(j[13])return j[4];return st.year-20;};
// lo que la partida ya no recuerda (el juego achica la historia vieja) sigue en la ficha
function hiUne(f,an){if(!an)return f;for(const c of f.cl){const v=an.cl.find(x=>x.t===c.t&&x.n===c.n);if(v&&v.i&&!c.i)c.i=v.i;}if(f.mo==='sim'&&an.ti.length>f.ti.length&&an.d<f.d)return{...an,h:f.h,t:f.t,est:f.est};return f;}

/* ---- los momentos ---- entre 3 y 8, de los que más pesan, en orden */
const hiPick=(y,L)=>L[y%L.length];
function hiMom(f){
  const L=[],pon=(y,w,x)=>L.push({y,w,x}),C=i=>f.cl[i].n,mj=f.mo==='mj',A=f.an;if(!A.length)return[{y:f.d,x:mj?`Debutó en ${C(f.tr[0].c)}`:`Agarró ${C(f.tr[0].c)}, su primer equipo`}];
  pon(A[0].y,9,mj?`Debutó en ${C(A[0].c)}`:`Agarró ${C(A[0].c)}, su primer equipo`);
  const v={};f.ti.forEach((t,i)=>{const n=v[t.n]=(v[t.n]||0)+1;pon(t.y,(i&&t.k!=='int'&&f.ti.filter(x=>x.y===t.y).length>1?-4:0)+(i?t.k==='int'?8.5:n===1?7.2:4:9.5),i?n===1||t.k==='int'?`Campeón con ${C(t.c)}: ${t.n}`:`Van ${n}: ${t.n}, con ${C(t.c)}`:`Primer título: ${t.n}`);});
  for(let i=1;i<A.length;i++)if(A[i].c!==A[i-1].c)pon(A[i].y,5.5,mj?`Pasó a ${C(A[i].c)}`:hiPick(A[i].y,[`Se fue a dirigir a ${C(A[i].c)}`,`Empezó de nuevo en ${C(A[i].c)}`]));
  for(const a of A){if(a.as)pon(a.y,7,`Ascendió con ${C(a.c)}`);if(a.de)pon(a.y,5,`Descendió con ${C(a.c)}`);if(a.ti>1)pon(a.y,8,`${a.ti===2?'Doblete':a.ti===3?'Triplete':a.ti+' títulos en un año'} con ${C(a.c)}`);}
  if(mj){const g=A.slice().sort((a,b)=>b.g-a.g)[0],n=A.filter(a=>a.pj>=10).sort((a,b)=>b.no-a.no)[0];if(g&&g.g>=5)pon(g.y,7.5,`${g.g} goles, su mejor marca`);if(n&&A.length>2)pon(n.y,4.5,`Su mejor año: ${String(n.no.toFixed(1)).replace('.',',')} de promedio`);let q=0;for(const a of A){const p=q;q+=a.g;for(const c of[50,100,200,300,400])if(p<c&&q>=c)pon(a.y,c>=100?8:5,`Llegó a los ${c} goles`);}}
  else{const g=A.filter(a=>a.b[0]>=10).sort((a,b)=>b.b[1]/b.b[0]-a.b[1]/a.b[0])[0];if(g&&A.length>2)pon(g.y,5,`Ganó ${g.b[1]} de ${g.b[0]} partidos con ${C(g.c)}`);}
  if(f.est==='retiro')pon(f.h,9,mj?`Se retiró en ${C(f.tr[f.tr.length-1].c)}, a los ${f.e}`:`Se despidió en ${C(f.tr[f.tr.length-1].c)}, a los ${f.e}`);
  const us={},R=[];for(const x of L.sort((a,b)=>b.w-a.w||a.y-b.y)){if((us[x.y]||0)>=2||R.length>=8)continue;us[x.y]=(us[x.y]||0)+1;R.push(x);}
  const or=x=>/^(Debut|Agarr)/.test(x.x)?0:/^(Pasó|Empezó|Se fue)/.test(x.x)?1:/^Se (retir|desp)/.test(x.x)?3:2;return R.sort((a,b)=>a.y-b.y||or(a)-or(b)||b.w-a.w).map(({y,x,w})=>({y,x,w}));
}
function hiMomSim(f){const L=[],T=f.ti;if(!T.length)return[{y:f.d,x:'Empezó la primera temporada'}];const g={};let r=0;T.forEach((t,i)=>{const n=f.cl[t.c].n;g[n]=(g[n]||0)+1;r=i&&T[i-1].c===t.c?r+1:1;if(!i)L.push({y:t.y,w:9,x:`${n}, el primer campeón`});else if(g[n]===1)L.push({y:t.y,w:5,x:`Primer título de ${n}`});if(r===3)L.push({y:t.y,w:7,x:`${n}, tricampeón`});if(r>=5)L.push({y:t.y,w:8,x:`${n}, ${r} al hilo`});if(g[n]===10)L.push({y:t.y,w:8,x:`${n} llega a diez títulos`});});return L.sort((a,b)=>b.w-a.w).slice(0,8).sort((a,b)=>a.y-b.y);}

/* ---- guardar ---- */
async function hiImagenes(f,st){ // los escudos con imagen, en miniatura
  for(const c of f.cl){if(c.i||!c.s)continue;try{const e=st.teams[c.t],s=e&&(e.escudo!=='db'?e.escudo:st===S?ESC[c.t]:await dbLeer('e',(st.gid||'p1')+'|'+c.t));if(typeof s==='string'&&SEG_IMG.test(s)){const m=await trMini(s);if(m)c.i=m;}}catch(e){}delete c.s;}
  for(const c of f.cl)delete c.s;return f;}
let hiCola=Promise.resolve();
const hiSirve=st=>st&&!st.sinElegir&&!st.mcN&&!st.mjN&&(st.mc||st.miPais);
function hiGuarda(st=S){
  if(!hiSirve(st)||(typeof otraPest==='function'&&otraPest()))return Promise.resolve(null);if(!st.hi||typeof st.hi.id!=='string'||!/^h[\w]{4,40}$/.test(st.hi.id)){st.hi={id:hiNuevoId()};if(st===S)guardar();}
  const id=st.hi.id;return hiCola=hiCola.then(async()=>{try{const an=await hiTr('readonly',c=>c.get(id));if(an&&an.x)return null;const f=await hiImagenes(hiFicha(st,an&&an.v?hiLimpia(an):null),st);await hiTr('readwrite',c=>c.put(f));HIL=null;return f;}catch(e){return null;}});
}
// una ficha que viene de la base se revisa antes de dibujarla
function hiLimpia(f){try{
  const N=(v,d=0)=>Number.isFinite(+v)?+v:d,T=(v,n=60)=>segTx(String(v??'')).slice(0,n),hx=q=>Array.isArray(q)?q.slice(0,3).map((x,i)=>i<2?(HEX.test(x)?x:'#2A3F70'):String(x||'').replace(/[^\w|,.:# -]/g,'').slice(0,60)):['#2A3F70','#A7B2C8'];
  if(!f||!/^h\w{4,40}$/.test(f.id)||!['mc','mj','sim'].includes(f.mo))return null;const cl=(f.cl||[]).slice(0,80).map(c=>({t:T(c.t,40),n:T(c.n),q:hx(c.q),k:N(c.k),...(typeof c.i==='string'&&c.i.length<=TR_MINI&&SEG_IMG.test(c.i)?{i:c.i}:{})}));if(!cl.length)cl.push({t:'',n:'Un club',q:['#2A3F70','#A7B2C8']});const ci=c=>Math.min(cl.length-1,Math.max(0,N(c)|0)),q={};for(const k in f.q||{})if(/^[a-z]{1,3}$/.test(k))q[k]=k==='mt'?T(f.q[k]):N(f.q[k]);
  return{id:f.id,v:1,mo:f.mo,n:T(f.n,40),c:N(f.c)|0,p:T(f.p,6),pn:T(f.pn,30),nu:N(f.nu),pu:N(f.pu),d:N(f.d),h:N(f.h),e:N(f.e),est:['retiro','borrada'].includes(f.est)?f.est:'curso',g:T(f.g,12),pk:T(f.pk,40),lg:T(f.lg),cl,q,t:N(f.t),
    tr:(f.tr||[]).slice(0,80).map(x=>({c:ci(x.c),d:N(x.d),h:N(x.h),pj:N(x.pj),ti:N(x.ti),n:N(x.n,1)})),ti:(f.ti||[]).slice(0,600).map(x=>({y:N(x.y),c:ci(x.c),n:T(x.n),k:T(x.k,6),f:trFotoLimpia(x.f)})),
    an:(f.an||[]).slice(0,300).map(a=>({y:N(a.y),c:ci(a.c),l:T(a.l),pos:N(a.pos),ti:N(a.ti),pj:N(a.pj),g:N(a.g),a:N(a.a),no:N(a.no),nv:N(a.nv),b:(Array.isArray(a.b)?a.b:[0,0,0,0]).slice(0,4).map(x=>N(x)),as:a.as?1:0,de:a.de?1:0,ok:a.ok?1:0})),mm:(f.mm||[]).slice(0,8).map(x=>({y:N(x.y),x:T(x.x,90),w:N(x.w)}))};}catch(e){return null;}}
async function hisLista(){let L=[];try{L=await hiTr('readonly',c=>c.getAll())||[];}catch(e){return[];}
  const viva=(f)=>PT.l.some(p=>p.id===f.g&&(!p.hi||p.hi===f.id));return L.filter(x=>!x.x).map(hiLimpia).filter(Boolean).map(f=>f.est==='curso'&&!viva(f)?{...f,est:'borrada'}:f).sort((a,b)=>b.t-a.t);}
async function hisBorra(id){try{await hiTr('readwrite',c=>c.put({id,x:1,t:Date.now()}));HIL=null;return true;}catch(e){return false;}}
// la primera vez, las partidas que ya había. Después, solo las que falten
async function hiArranca(){try{
  const L=await hiTr('readonly',c=>c.getAll())||[];if(L.length>HI_MAX){const v=L.filter(x=>x.x||x.est!=='curso').sort((a,b)=>a.t-b.t).slice(0,L.length-HI_MAX);await hiTr('readwrite',c=>{for(const x of v)c.delete(x.id);});}
  await hiGuarda();for(const p of PT.l.slice()){if(p.id===(S.gid||'p1')||L.some(x=>x.g===p.id&&!x.x))continue;const t=await dbLeer('partidas',p.id);if(!t)continue;let st;try{st=normalizar(JSON.parse(t));}catch(e){continue;}st.gid=p.id;if(!st.hi){st.hi={id:hiNuevoId()};await dbPoner('partidas',p.id,JSON.stringify({...JSON.parse(t),hi:st.hi}));}if(!L.some(x=>x.id===st.hi.id))await hiGuarda(st);}
}catch(e){}}
// antes de borrar una partida: que su ficha quede al día y sepa que ya no está
async function hiAntesBorrar(gid){try{if(gid===(S.gid||'p1'))await hiGuarda();else{const L=await hiTr('readonly',c=>c.getAll())||[];if(!L.some(x=>x.g===gid&&!x.x)){const t=await dbLeer('partidas',gid);if(t){const st=normalizar(JSON.parse(t));st.gid=gid;await hiGuarda(st);}}}
  const L=await hiTr('readonly',c=>c.getAll())||[];await hiTr('readwrite',c=>{for(const f of L)if(!f.x&&f.g===gid){if(f.est==='curso')f.est='borrada';f.g='';c.put(f);}});HIL=null;}catch(e){}}

/* ---- retirarse ---- */
function hiRetiraDT(){const m=S.mc;m.ret={y:S.year,e:hiEdadDT(),t:m.club};m.ofs=[];hiAdios();}
function hiAdios(){ui.hd={ver:'adios'};guardarYa();hiGuarda();scrollTo(0,0);}
const hiPuede=()=>S.mc&&S.se.fin&&!hiRet()&&!S.mcN&&!S.mjN;
// retirarse a propósito: un botón chico y rojo, solo en Mi carrera y lejos de los que hacen seguir. Pregunta antes, y la pregunta no queda debajo del dedo
const hiBtRet=()=>hiPuede()?'<button class="btn chico riesgo hi-br" data-act="hiRet">Retirarme</button>':'';
const hiPreg=()=>{const n=esc(String((S.mj?S.mj.n:S.mc.dt.n)||'').trim().split(/\s+/)[0]);return`<div class="hi-pr" data-act="hiNoRet"><section class="mc-p" role="alertdialog" aria-label="Retirarse" data-act="hiNada"><h2>${n?`${n}, ¿te`:'¿Te'} retirás?</h2><p>Se termina la carrera y no se puede volver atrás. Todo lo que ganaste queda en tu historial.</p><footer><button class="btn chico riesgo" data-act="hiSiRet">Sí, retirarme</button><button class="btn prim" data-act="hiNoRet">Seguir jugando</button></footer></section></div>`;};
function hiAct(a,v){
  const K=ui.hd||{};
  if(a==='hiNada')return;
  if(a==='hiRet'){if(hiPuede())ui.hiP=1;return render();}
  if(a==='hiNoRet'){ui.hiP=0;return render();}
  if(a==='hiSiRet'){ui.hiP=0;if(hiPuede()){if(S.mj)mjRetiro();else hiRetiraDT();}return render();}
  if(a==='hiNueva'){ui.hd=null;ui.partidas=true;ui.tab='inicio';}
  else if(a==='hiAbre'){ui.hd={ver:'lista',f:'',de:ui.pf?'pf':'pa'};ui.partidas=false;hiCarga();}
  else if(a==='hiF'){K.f=v;K.sel=null;K.seg=0;K.y=0;}
  else if(a==='hiSel'){K.y=($('.hi-li')||{}).scrollTop||0;K.sel=v;K.seg=0;}
  else if(a==='hiBorra'){if(!K.seg)K.seg=1;else{const id=K.sel;K.seg=0;hisBorra(id).then(()=>{K.sel=null;hiCarga();});}}
  else if(a==='hiVer'){K.vu=K.ver;K.ver='historia';K.hs=v||'mom';}
  else if(a==='hiHs')K.hs=v;
  else if(a==='hiAtras'){if(K.ver==='historia'){K.ver=K.vu||'lista';}else{const de=K.de;ui.hd=null;if(de==='pf')ui.pf='perfil';else if(de==='pa')ui.partidas=true;}}
  else if(a==='hiFin'){ui.hd=null;ui.partidas=true;ui.tab='inicio';}
  else if(a==='hiAdiosVe'&&hiRet())ui.hd={ver:'adios'};
  render();
}
async function hiCarga(){const K=ui.hd;await hiGuarda();const L=await hisLista();if(ui.hd!==K)return;K.L=L;if(!K.sel||!L.some(x=>x.id===K.sel))K.sel=null;render();}

/* ---------- las pantallas ---------- */
const hiEs=c=>c.i?`<i class="dot"><img src="${msUrl(c.i)||''}" alt=""></i>`:escSu(c.q),hiPl=(n,a,b)=>n===1?a:b,hiAn=(d,h)=>d===h?String(d):`${d} a ${h}`,hiMil=n=>Number(n||0).toLocaleString('es-UY');
const HI_VB=['32 38 208 118','3 30 264 150'],hiCara=(f,vb)=>{const c=f.cl[f.tr.length?f.tr[f.tr.length-1].c:0]||f.cl[0],[a,b]=[c.q[0],c.q[1]];return f.mo==='mj'?mjFig(f.c,null,0,{vb:vb||'46 27 176 150',col:[a,b]}):f.mo==='mc'?dtSvg(f.c,a,b,vb||'74 36 122 150'):hiEs(c);};
const hiViva=()=>{try{return hiFicha(S.hi?S:Object.assign(S,{hi:{id:hiNuevoId()}}),null);}catch(e){console.error(e);return null;}};
// los años de un trofeo: "2027 y 2029"; si son muchos, el primero y el último
const hiYs=Y=>Y.length>3?`${Y[0]} a ${Y[Y.length-1]}`:Y.length>1?Y.slice(0,-1).join(', ')+' y '+Y[Y.length-1]:String(Y[0]);
const hiGrupos=f=>{const M=new Map();for(const t of f.ti){const g=M.get(t.n)||{n:t.n,k:t.k,f:t.f,Y:[]};g.Y.push(t.y);g.f=t.f;M.set(t.n,g);}const o={int:0,liga:1,copa:2,sup:3,asc:4};return[...M.values()].sort((a,b)=>(o[a.k]??2)-(o[b.k]??2)||b.Y.length-a.Y.length);};
function hiVitrina(f,viva){
  const G=hiGrupos(f);if(viva)for(const g of G){const t=f.ti.find(x=>x.n===g.n);g.id=t&&trIdDe(t.y,f.cl[t.c].t,t.n);}
  const W=innerWidth,n=W>=1100?5:W>=800?4:3,X=G.map(g=>`<div class="hv-t"><span>${g.id?trDib(g.id,{alto:0,k:'hv-c'}):trDibDe(g.f,{alto:0,k:'hv-c'})}${g.Y.length>1?`<b class="num">x${g.Y.length}</b>`:''}</span><strong>${esc(g.n)}</strong><small class="num">${hiYs(g.Y)}</small></div>`);
  if(viva){const p=(S.teams[S.mc.club]||{}).p,ya=new Set(G.map(g=>g.n)),co=contClub(p),F=S.comps.filter(c=>c.teams!==0&&!ya.has(c.name)&&(c.p===p||c.p==='INT'&&(c.fuentes||[]).some(x=>{const l=comp(x.liga);return l&&l.p===p;}))&&!c.efecto).sort((a,b)=>(a.type==='liga'?a.tier||1:a.p==='INT'?1.2:1.5)-(b.type==='liga'?b.tier||1:b.p==='INT'?1.2:1.5));
    const fa=Math.max(0,Math.max(2,Math.ceil(X.length/n))*n-X.length);for(const c of F.slice(0,fa))X.push(`<div class="hv-t no"><span>${trDib(c.id,{alto:0,k:'hv-c',apagado:true})}</span><strong>${esc(c.name)}</strong><small>Por ganar</small></div>`);}
  while(X.length%n||X.length<n*2)X.push('<div class="hv-t va"><span></span></div>');
  const E=[];for(let i=0;i<X.length;i+=n)E.push(`<div class="hv-e">${X.slice(i,i+n).join('')}</div>`);return`<section class="hv mc-p" style="--n:${n}" aria-label="Vitrina">${E.join('')}</section>`;
}
const hiNum=f=>f.mo==='mj'?[[f.q.pj,'partido','partidos'],[f.q.g,'gol','goles'],[f.q.a,'asistencia','asistencias'],[f.q.ti,'título','títulos']]:f.mo==='mc'?[[f.q.pj,'partido','partidos'],[f.q.ga,'ganado','ganados'],[f.q.cl,'club','clubes'],[f.q.ti,'título','títulos']]:[[f.q.tp,'temporada','temporadas'],[f.q.cp,'campeón distinto','campeones distintos'],[f.q.mx||0,'título del que más ganó','títulos del que más ganó']];
const hiNums=f=>`<div class="hi-n">${hiNum(f).map(([n,a,b])=>`<div><b class="num">${hiMil(n)}</b><span>${hiPl(n,a,b)}</span></div>`).join('')}</div>`;
// la vitrina de la carrera abierta: pestaña en Mi jugador, y una sección de Mi club
function vVitrina(){
  const f=hiViva();if(!f)return'';
  return`<div class="hi-vi"><section class="mc-p hi-yo"><i>${hiCara(f,HI_VB[f.mo==='mj'?0:1])}</i><h2>${esc(f.n)}</h2><div>${[[f.q.ti,'título','títulos'],[f.q.cl,'club','clubes'],[f.q.tp,'temporada','temporadas']].map(([n,a,b])=>`<p><b class="num">${n}</b><span>${hiPl(n,a,b)}</span></p>`).join('')}</div></section>${hiVitrina(f,!hiRet())}</div>`;
}
/* la despedida: el futbolista, de espaldas en el túnel, con la camiseta de su último club. Es el mismo dibujo del debut */
function figAdios(tid,M,f){
  const t=S.teams[tid],K=M.pu?kitT(t):{...kitT(t),...KIT_ARQ},a=K.a,b=K.b,bo='hixzvwkjdn'.includes(K.e),fr=!'lys'.includes(K.e)&&!bo&&K.e!=='u',k='fz'+(++figN),la=figLum(a),lb=figLum(b),vivo=kitViv(K,a),tipo=HI_PIEL[M.c%FIG_N],
    pañ=fr?(la<lb||K.e==='m'||K.e==='q'?(la<lb?a:b):b):a,tin=bo?'#fff':figLum(pañ)>.62?(lb<.5&&pañ!==b?b:figLum(K.c)<.4?K.c:'#16244A'):Math.abs(figLum(pañ)-lb)>.45&&pañ!==b?b:'#fff',
    paño=(x0,x1,y0,y1)=>{const L=[],R=[],o=[],u=[],f=(x,y)=>FIG_ESP(x,y).map(v=>v.toFixed(1)).join(' ');for(let y=y0;y<y1;y+=12)L.push(f(x0,y));for(let x=x0;x<x1;x+=7)u.push(f(x,y1));for(let y=y1;y>y0;y-=12)R.push(f(x1,y));for(let x=x1;x>x0;x-=7)o.push(f(x,y0));return'M'+[...L,...u,...R,...o].join('L')+'Z';},
    es=(u,v)=>FIG_ESP(Math.max(-74,Math.min(47,(u>0?u-180:u+180)*1.125)),288+v*232),cuerpo=kitSvg(K,es,100,181,24,8)+kitSvg(K,es,-181,-100,24,8)+FIG_MAN.map(([m,A,B],i)=>kitManga(K,1-i,m,A,B,k+'m'+i,30)).join('')+(fr?`<path d="${paño(-33.75,33.75,342.5,441)}" fill="${pañ}"/>`:'');
  return`<svg viewBox="0 0 736 884" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><clipPath id="${k}"><path d="${FIG_T.dCam}" clip-rule="evenodd"/></clipPath><clipPath id="${k}r"><path d="M600 210H810V750H600Z"/></clipPath><radialGradient id="${k}s"><stop stop-color="#04070F" stop-opacity=".75"/><stop offset="1" stop-color="#04070F" stop-opacity="0"/></radialGradient></defs>
<image href="per/tunel.webp" width="736" height="884"/><ellipse cx="366" cy="832" rx="170" ry="30" fill="url(#${k}s)"/><g transform="translate(-541 -126) scale(1.29)"><g clip-path="url(#${k}r)"><path d="${FIG_T.dCam}" fill="${a}" fill-rule="evenodd"/><g clip-path="url(#${k})">${cuerpo}<path d="M688 309C697 303 725 302 734 309V290H688ZM640 380L648 380.500C660 381.500 671 385.500 681 391L679.500 396.500C669 392 659 389.500 646 388.500L640 388ZM757 389C766 387.500 772 385 777 381.500L790 378V390L779 389.500C773 392.500 766 394.500 756.500 396Z" fill="${vivo}"/></g><path d="${FIG_T.dSho}" fill="${K.sh}" fill-rule="evenodd"/><path d="${FIG_T.dMed}" fill="${K.so}" fill-rule="evenodd"/>
<g fill="${tin}"${bo?' stroke="#0B1530" stroke-width="2.4" stroke-linejoin="round" paint-order="stroke"':''}><path d="${figLetras(String(M.nu),58,57,(x,y)=>FIG_ESP(x,410+y),1.12)}"/><path d="${figLetras((apellidoJ(M.n,M.p)||M.n).toUpperCase(),12.5,58,(x,y)=>FIG_ESP(x,434+y),1.02)}"/></g></g><image href="per/adios${tipo}.webp" x="600" y="210" width="210" height="540"/></g></svg>`;
}
const figAdiosDT=(tid,f)=>{const[a,b]=colores(S.teams[tid]),n=f.c%FIG_DT,j=f.mo==='mj',k=j&&(f.pu?kitDe(tid):KIT_ARQ),es=j&&mjSrc(tid);return`<svg viewBox="0 0 270 324" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><image href="per/tunel.webp" width="270" height="324" preserveAspectRatio="xMidYMid slice"/><g transform="translate(0 12)">${j?figCuerpo('f'+f.c%FIG_N,'ropa','camiseta',k.a,k.b,k,'',es?`<image href="${es}" x="179" y="216" width="32" height="37"/>`:''):figCuerpo('t'+n,'ropat','campera',a,b,false,n===3?`<path d="${FIG_T.gorra}" fill="${a}"/>`:'')}</g></svg>`;};
const hiCamino=f=>{const T=f.tr.length>6?[...f.tr.slice(0,1),...f.tr.slice(-5)]:f.tr;return`<ol class="hi-cm n${T.length}">${T.map(t=>`<li><span>${hiEs(f.cl[t.c])}${t.ti?`<em>${trHtml({m:1,t:'oro'},{alto:22})}</em>`:''}</span><b>${esc(f.cl[t.c].n)}</b><small class="num">${T.length>4&&t.d!==t.h?`${t.d}-${String(t.h).slice(2)}`:hiAn(t.d,t.h)}</small></li>`).join('')}</ol>`;};
function vAdios(){
  const f=hiViva(),pr=f.n.trim().split(/\s+/)[0],t=S.mc.club,mj=S.mj,wb=f.mm.filter(x=>!/^(Debut|Agarr|Se |Pasó|Empezó|Desc)/.test(x.x)).sort((a,b)=>b.w-a.w),w=wb.find(x=>!/^Primer t/.test(x.x)&&x.w>=7)||wb[0];
  const es=mj&&HI_PIEL[mj.c%FIG_N]!=null?figAdios(t,mj,f):figAdiosDT(t,f);
  return`<div class="mcw hi-ad"><section class="mc-p hi-es">${es}</section>
<section class="mc-p hi-gr"><h1>Gracias${/^Tu$/.test(pr)?'':', '+esc(pr)}</h1><p>${f.q.tp} ${hiPl(f.q.tp,'temporada','temporadas')}, ${f.d===f.h?`en ${f.d}`:`de ${f.d} a ${f.h}`}</p>${hiCamino(f)}${hiAlta()?hiMomentos(f,5):''}${hiNums(f)}<footer>${w&&!hiAlta()?`<q><b class="num">${w.y}</b> ${esc(w.x)}</q>`:'<q></q>'}<button class="btn" data-act="hiVer">Ver mi historia</button><button class="btn prim" data-act="hiFin">Terminar</button></footer></section></div>`;
}
// en pantallas altas entran también los momentos
const hiAlta=()=>innerHeight>=600&&innerWidth>=1000;
const hiMomentos=(f,n=8)=>`<ol class="hi-m">${(f.mm.length>n?f.mm.slice().sort((a,b)=>b.w-a.w).slice(0,n).sort((a,b)=>f.mm.indexOf(a)-f.mm.indexOf(b)):f.mm).map(m=>{const t=f.ti.find(x=>x.y===m.y&&(m.x.includes(x.n)||/Doblete|Triplete|títulos/.test(m.x)));return`<li>${t?trDibDe(t.f,{alto:34,k:'hi-mt'}):'<i></i>'}<b class="num">${m.y}</b><span>${esc(m.x)}</span></li>`;}).join('')}</ol>`;
/* la historia de una carrera: lo que quedó, año por año y la vitrina */
function vHistoria(){
  const K=ui.hd,f=K.vu==='lista'?(K.L||[]).find(x=>x.id===K.sel):hiViva();if(!f){K.ver='lista';return vHistorial();}const s=K.hs||'mom',mj=f.mo==='mj',O=[['mom','Momentos'],...(f.mo==='sim'?[['camp','Campeones']]:[['an','Año por año'],['vit','Vitrina']])];
  const an=()=>`<div class="hi-t"><table class="num"><thead><tr><th>Año</th><th>Club</th><th>Torneo</th><th>Puesto</th>${mj?'<th>PJ</th><th>Goles</th><th>Nota</th>':'<th>PJ</th><th>PG</th>'}</tr></thead><tbody>${f.an.slice().reverse().map(a=>`<tr><td>${a.y}</td><td><span>${hiEs(f.cl[a.c])}${esc(f.cl[a.c].n)}</span></td><td>${esc(a.l)}${a.ti?`<em>${trHtml({m:1,t:'oro'},{alto:20})}${a.ti>1?a.ti:''}</em>`:''}</td><td>${a.pos}.º</td>${mj?`<td>${a.pj}</td><td>${a.g}</td><td>${a.no?a.no.toFixed(1).replace('.',','):''}</td>`:`<td>${a.b[0]}</td><td>${a.b[1]}</td>`}</tr>`).join('')||`<tr><td colspan="7">Todavía no terminó ninguna temporada.</td></tr>`}</tbody></table></div>`;
  const mom=()=>hiMomentos(f);
  const camp=()=>`<div class="hi-gn">${f.cl.map(c=>`<div>${hiEs(c)}<span>${esc(c.n)}</span><b class="num">${c.k||0}</b></div>`).join('')}</div>`;
  return`<div class="inicio hi-p">${escenaEstadio()}<div class="bv-velo"></div><div class="pa"><div class="pa-cab"><button class="casa" data-act="hiAtras" aria-label="Volver">${ICO('<path d="M15 5l-7 7 7 7"/>',22)}</button><h1>${esc(f.n)}</h1><div class="seg hi-seg">${O.map(([k,t])=>`<button data-act="hiHs" data-v="${k}" aria-pressed="${s===k}">${t}</button>`).join('')}</div></div><div class="hi-hi">${s==='vit'?hiVitrina(f,false):`<section class="mc-p">${s==='an'?an():s==='camp'?camp():mom()}</section>`}</div></div></div>`;
}
/* el historial: todas las partidas que jugaste */
const HI_MO={mc:'Mi club',mj:'Mi jugador',sim:'Simulador'};
function vHistorial(){
  const K=ui.hd,T=K.L,L=T&&T.filter(x=>!K.f||x.mo===K.f),f=L&&(L.find(x=>x.id===K.sel)||L[0]);if(f)K.sel=f.id;
  const cab=`<div class="pa-cab"><button class="casa" data-act="hiAtras" aria-label="Volver">${ICO('<path d="M15 5l-7 7 7 7"/>',22)}</button><h1>Mi historial</h1><div class="seg hi-seg" role="group" aria-label="Qué partidas">${[['','Todas'],...Object.entries(HI_MO)].map(([k,t])=>`<button data-act="hiF" data-v="${k}" aria-pressed="${(K.f||'')===k}">${t}</button>`).join('')}</div></div>`;
  const fila=x=>{const c=x.cl[x.tr.length?x.tr[x.tr.length-1].c:0]||x.cl[0];return`<button class="hi-f" data-act="hiSel" data-v="${x.id}" aria-pressed="${x===f}">${hiEs(c)}<span><b>${esc(x.n)}</b><small>${HI_MO[x.mo]}, ${innerWidth<800&&x.d!==x.h?`${x.d}-${String(x.h).slice(2)}`:hiAn(x.d,x.h)}</small></span><em>${x.mo==='sim'?`${x.q.tp} ${hiPl(x.q.tp,'temporada','temporadas')}`:`${x.q.ti} ${hiPl(x.q.ti,'título','títulos')}`}<small>${x.est==='curso'?'En curso':x.est==='retiro'?`Se retiró a los ${x.e}`:'Terminada'}</small></em></button>`;};
  const det=x=>{const G=hiGrupos(x).slice(0,innerWidth>=1000?6:4),n=x.ti.length&&x.mo!=='sim';return`<header><i>${hiCara(x)}</i><div><h2>${esc(x.n)}</h2><p>${x.mo==='sim'?`${esc(x.lg||x.pk)}`:`${x.mo==='mj'?'Futbolista':'Técnico'}${x.pn?` de ${esc(x.pn)}`:''}, ${x.e} años`}</p></div></header>
<div class="hi-cl">${x.cl.slice(0,innerWidth>=1000?7:5).map(c=>`<span>${hiEs(c)}<small>${esc(c.n)}</small></span>`).join('')}</div>${n?`<div class="hi-tr">${G.map(g=>`<span title="${esc(g.n)}">${trDibDe(g.f,{alto:46})}${g.Y.length>1?`<b class="num">x${g.Y.length}</b>`:''}</span>`).join('')}</div>`:x.mo==='sim'?'':'<p class="hi-no">Sin títulos, por ahora.</p>'}${hiAlta()?hiMomentos(x,5):''}${hiNums(x)}<footer><button class="btn" data-act="hiVer">Ver su historia</button><button class="btn riesgo" data-act="hiBorra">${K.seg?'¿Seguro? No vuelve':'Borrar del historial'}</button></footer>`;};
  const vac=t=>`<div class="mc-p hi-va"><h2>${t}</h2><p>Acá queda cada técnico, futbolista y mundo que juegues, aunque borres la partida.</p></div>`;
  return`<div class="inicio hi-p">${escenaEstadio()}<div class="bv-velo"></div><div class="pa">${cab}${!T?'<div class="mc-p hi-va"><h2>Buscando tus partidas</h2></div>':!f?vac(K.f?`Todavía no jugaste en ${HI_MO[K.f]}`:'Todavía no hay nada'):`<div class="hi-2"><section class="mc-p hi-l"><div class="hi-li">${L.map(fila).join('')}</div></section><section class="mc-p hi-d">${det(f)}</section></div>`}</div></div>`;
}
const vHi=()=>{const v=ui.hd.ver;return v==='adios'?vAdios():v==='historia'?vHistoria():vHistorial();};
const hiTras=()=>{if(ui.hiP){if(hiPuede()&&!ui.hd&&/^(mjCar|mcClub)$/.test(ui.tab))$('#vista').insertAdjacentHTML('beforeend',hiPreg());else ui.hiP=0;}const l=$('.hi-li');if(l&&ui.hd&&ui.hd.y)l.scrollTop=ui.hd.y;};
