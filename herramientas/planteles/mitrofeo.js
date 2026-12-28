/* ---------- los trofeos ----------
   Cada torneo tiene el suyo: c.trofeo es un modelo nuestro (1 a 12, en el orden de la lámina per/copas.webp) o una imagen propia. En la partida la imagen va a la misma caja que los escudos, con la
   clave r~ID, y queda 'db'. Es aparte del logo. El metal (c.metal) pinta los modelos nuestros. El torneo que no dice nada recibe un modelo fijo según qué es (trAuto).
   Se dibuja siempre con trDib (torneos de la partida) o trDibDe (una copia guardada con trFoto). Nada de esto usa números al azar */
const TR_HAY=0; // lo pone parche_trofeo.py: 1 si la lámina está al lado del juego. Sin lámina, todo usa la copa de siempre (LL_COPA)
let TR_LAM=!!TR_HAY;if(TR_LAM)addEventListener('load',()=>{const i=new Image();i.onerror=()=>{TR_LAM=false;render();};i.src='per/copas.webp';});
const TR_N=12,TR_NOM=['Copa de dos asas','Copa alta','Plato','Escudo','Pelota con columnas','Jarra con tapa','Copa con estrella','Torre','Copa con cintas','Corona de laureles','Copa de vidrio','Obelisco'],TR_MET=['oro','plata','bronce'],TR_CHICA=72,TR_MINI=6144;
const trNum=v=>Number.isInteger(v)&&v>=1&&v<=TR_N?v:0;

/* ---- cuál le toca al que no eligió ----  cada tipo de torneo tiene sus modelos, así en un mismo país la liga, la copa, la supercopa y el ascenso nunca se parecen. Entre países giran.
   Depende solo del torneo y de sus compañeros de país, en el orden del paquete: siempre da lo mismo */
const TR_DE={liga:[1,9],int:[5,12,7],copa:[2,6,11],sup:[4,3],asc:[8,10]};
const trCupos=c=>(c.fuentes||[]).reduce((s,f)=>s+(f.equipo?1:f.lista?f.lista.length:f.ultimas?f.ultimas:f.paises?+f.cuantos||0:Math.max(0,(f.hasta||f.desde||1)-(f.desde||1)+1)),0);
const trClase=c=>c.efecto||c.type==='liga'&&(c.tier||1)>1?'asc':c.type==='liga'?'liga':trCupos(c)===2?'sup':c.p==='INT'?'int':'copa';
// los torneos entre países se agrupan por continente: es lo que va antes del guion en su id (sud-1, eur-1). Los que no lo dicen van juntos
const trGrupo=c=>c.p!=='INT'?c.p:'INT-'+((/^([a-z]+)-/i.exec(c.id)||[])[1]||'');
const trGira=(L,k)=>{const n=L.length?k%L.length:0;return[...L.slice(n),...L.slice(0,n)];};
function trAuto(c,L){
  const g=trGrupo(c),G=L.filter(x=>trGrupo(x)===g),us=new Set(),so=[],pe=x=>x.efecto?99:x.tier||1;let m=0,k0='',i0=0;
  for(const k in TR_DE){const P=trGira(TR_DE[k],hash(g+k));G.filter(x=>trClase(x)===k).sort((a,b)=>pe(a)-pe(b)||impD(b)-impD(a)).forEach((x,i)=>{if(x.id===c.id){k0=k;i0=i;}if(i<P.length){us.add(P[i]);if(x.id===c.id)m=P[i];}else so.push(x);});}
  if(!m){const q=trGira(Array.from({length:TR_N},(_,i)=>i+1).filter(x=>!us.has(x)),hash(g)),i=so.findIndex(x=>x.id===c.id);m=i<0||!q.length?1+hash(c.id)%TR_N:q[i%q.length];}
  // el metal también dice la importancia: oro la liga y la copa principal, plata las que siguen, bronce el ascenso de más abajo. Con la copa de siempre, todo de oro
  const t=!TR_LAM||k0==='liga'||k0===''?'oro':k0==='asc'?(c.tier===2&&!c.efecto?'plata':'bronce'):k0==='sup'?'plata':!i0||g==='INT-'||g==='INT-mun'?'oro':i0>1&&k0==='int'?'bronce':'plata';
  return{m,t};
}
// {m: modelo, t: metal, s: la imagen propia}
function trQue(c,L){const a=trAuto(c,L),t=c.trofeo;return{m:trNum(t)||a.m,t:TR_MET.includes(c.metal)?c.metal:a.t,s:typeof t==='string'?msSrc(t,'r~'+c.id):''};}
const trDeId=id=>({m:1+hash(String(id))%TR_N,t:'oro',s:''}); // un torneo que ya no está

/* ---- dibujar ---- */
function trHtml(q,{alto=40,k='',apagado=false}={}){
  const h=+alto||0,x=q.m-1,cl='tr-d'+(k?' '+String(k).replace(/[^\w -]/g,''):'')+(apagado?' tr-ap':''),st=h?`--h:${h}px;`:'',u=q.s&&msUrl(q.s);
  if(u)return`<i class="${cl} tr-i" style="${st}" aria-hidden="true"><img src="${u}" alt=""></i>`;
  if(TR_LAM&&trNum(q.m))return`<i class="${cl} tr-m${q.t==='oro'?'':' tr-'+q.t}${h&&h*(self.devicePixelRatio||1)<=TR_CHICA?' tr-ch':''}" style="${st}--x:${(x/(TR_N-1)*100).toFixed(3)}%" aria-hidden="true"></i>`;
  const m=MS_METAL[q.t];return`<i class="${cl} tr-s" style="${st}" aria-hidden="true">${(m?MS_ORO.reduce((s,c,i)=>s.split(c).join(m[i]),LL_COPA):LL_COPA).replace('class="ll-co" ','')}</i>`;
}
const trDib=(id,o)=>{const c=comp(id);return trHtml(c?trQue(c,S.comps):trDeId(id),o);};
const trDibDe=(f,o)=>{const q=trFotoLimpia(f);return trHtml(q?{m:q.m||0,t:q.t||'oro',s:q.i||''}:{m:0,t:'oro',s:''},o);};

/* ---- la copia chica ----  para un historial que no depende del paquete: {m,t} o {i: miniatura de hasta 6 KB} */
const TR_M=new Map();
const trMide=s=>{try{const b=atob(s.slice(s.indexOf(',')+1)),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);const m=paqMide(u);return m&&m.w>0&&m.h>0&&m.w<=256&&m.h<=256;}catch(e){return false;}}; // 6 KB también alcanzan para una imagen inmensa de un solo color
function trFotoLimpia(x){
  if(!x||typeof x!=='object')return null;if(typeof x.i==='string')return x.i.length<=TR_MINI&&SEG_IMG.test(x.i)&&trMide(x.i)?{i:x.i}:null;
  return trNum(x.m)?{m:x.m,t:TR_MET.includes(x.t)?x.t:'oro'}:null;
}
async function trMini(s){
  if(TR_M.has(s))return TR_M.get(s);let r='';
  if(s.length<=TR_MINI&&trMide(s))r=s;
  else try{const i=new Image();i.src=msUrl(s);await i.decode();for(const[l,q]of[[96,.82],[96,.6],[72,.7],[56,.6],[40,.5],[28,.5]]){const k=Math.min(1,l/Math.max(i.naturalWidth,i.naturalHeight)),c=document.createElement('canvas');c.width=Math.max(1,Math.round(i.naturalWidth*k));c.height=Math.max(1,Math.round(i.naturalHeight*k));const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(i,0,0,c.width,c.height);let d=c.toDataURL('image/webp',q);if(!/^data:image\/webp/.test(d))d=c.toDataURL('image/png');if(d.length<=TR_MINI&&SEG_IMG.test(d)){r=d;break;}}}catch(e){}
  if(TR_M.size>800)TR_M.clear();TR_M.set(s,r);return r;
}
// las miniaturas de esta partida se hacen apenas entra, de a una: así trFoto contesta en el momento
// los trofeos de los paquetes con nombres reales viajan aparte (trofeos.json, de imágenes libres; los créditos, en TROFEOS.md), así también llegan a las partidas ya empezadas. El que ya tenga uno propio se respeta; `antes` dice el largo de los que se cambiaron en el archivo, para reemplazarlos
let trOfi=0;const TR_OFI=2;
async function trOficial(){
  const st=S,g=S.gid||'p1';if(trOfi||S.sinElegir||S.trV===TR_OFI||!ESC_PACK[S.pack&&S.pack.nombre]||g==='prueba')return;trOfi=1;
  try{const r=await fetch(PAQUETES+'trofeos.json');if(!r.ok)return;const x=await r.text();if(x.length>6e6)return;const J=JSON.parse(x),T=J.trofeos,A=J.antes&&typeof J.antes==='object'?J.antes:{},M={};
    if(S!==st||!T||typeof T!=='object')return;
    for(const c of st.comps){const q=Object.prototype.hasOwnProperty.call(T,c.id)&&T[c.id];if(!Array.isArray(q)||c.trofeo&&!(c.trofeo==='db'&&Object.prototype.hasOwnProperty.call(A,c.id)&&(ESC['r~'+c.id]||'').length===A[c.id])||typeof q[1]!=='string'||q[1].length>6e4||!SEG_IMG.test(q[1])||!trMide(q[1]))continue;M['r~'+c.id]=q[1];}
    for(const k in M)await dbPoner('e',g+'|'+k,M[k]);if(S!==st)return;
    for(const k in M){ESC[k]=M[k];comp(k.slice(2)).trofeo='db';}st.trV=TR_OFI;guardar();trOfi=0;await trPrepara();if(S===st)render();}catch(e){}finally{trOfi=0;}
}
async function trPrepara(){const st=S;if(!st)return;if(st.trV!==TR_OFI&&!trOfi)setTimeout(trOficial,1200);for(const c of st.comps){const s=typeof c.trofeo==='string'&&msSrc(c.trofeo,'r~'+c.id);if(!s||TR_M.has(s))continue;await trMini(s);await paqAire();if(S!==st)return;}}
function trFoto(id){const c=comp(id),q=c?trQue(c,S.comps):trDeId(id);if(q.s){const r=TR_M.get(q.s);if(r)return{i:r};if(r==null)trMini(q.s);}return{m:q.m,t:q.t};}
async function trFotoLista(id){const c=comp(id),s=c&&trQue(c,S.comps).s;if(s)await trMini(s);return trFoto(id);}
// lo que ganó un club un año, por el nombre con que quedó anotado (Mi carrera guarda nombres): el id del torneo, o null
function trIdDe(y,t,n){const h=S.hist.find(x=>x.year===y);if(!h)return null;return Object.keys(h.copas).find(k=>h.copas[k].champ===t&&h.copas[k].name===n)||Object.keys(h.ligas).find(k=>h.ligas[k].name===n&&campeonesDe(h.ligas[k]).includes(t))||Object.keys(h.ligas).find(k=>h.ligas[k].name===n)||null;}
const trDe=(y,t,n,o)=>{const id=trIdDe(y,t,n);return id?trDib(id,o):trDibDe(null,o);};

/* ---- limpiar y guardar ----  lo usan la entrada de paquetes, el creador y las partidas, igual que con los logos */
// de un paquete de afuera: devuelve si traía una imagen que no viene adentro
function trEntra(c,d){const n=trNum(paqN(c.trofeo,0,99,0));if(n)d.trofeo=n;else if(typeof c.trofeo==='string'&&c.trofeo){if(/^data:image\//i.test(c.trofeo))d.trofeo=c.trofeo;else return true;}return false;}
const trBien=c=>{if(c.trofeo!=null&&!trNum(c.trofeo)&&c.trofeo!=='db'&&!(typeof c.trofeo==='string'&&SEG_IMG.test(c.trofeo)))delete c.trofeo;};

/* ---------- el creador ---------- */
// la imagen de un trofeo: se le saca el aire transparente de los costados (si no, se vería chiquita) y sigue el mismo camino que un escudo. Nunca se recorta el dibujo ni se lleva a cuadrado
async function trImagen(f){
  if(!f||!f.size)throw new Error('No elegiste ninguna imagen.');if(!/^image\/(png|webp)$/.test(f.type)&&!(!f.type&&/\.(png|webp)$/i.test(f.name||'')))throw new Error('Tiene que ser PNG o WebP, con el fondo transparente.');if(f.size>CDP_LIM.foto)return cdpImagen(f);
  const u=URL.createObjectURL(f);let b=f,op=false;
  try{const i=new Image();i.src=u;try{await i.decode();}catch(e){throw new Error('No se pudo abrir esa imagen.');}const w=i.naturalWidth,h=i.naturalHeight;if(!w||!h||w*h>6e7)throw new Error('Esa imagen es demasiado grande. Probá con otra más chica.');
    const k=Math.min(1,1024/Math.max(w,h)),c=document.createElement('canvas'),W=c.width=Math.max(1,Math.round(w*k)),H=c.height=Math.max(1,Math.round(h*k)),g=c.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';g.drawImage(i,0,0,W,H);
    const d=g.getImageData(0,0,W,H).data;let x0=W,y0=H,x1=-1,y1=-1;for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(d[(y*W+x)*4+3]>12){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;y1=y;}
    if(x1<0)throw new Error('Esa imagen está vacía.');op=[0,W-1,(H-1)*W,H*W-1].every(p=>d[p*4+3]>250);
    const q=document.createElement('canvas');q.width=x1-x0+1;q.height=y1-y0+1;q.getContext('2d').drawImage(c,x0,y0,q.width,q.height,0,0,q.width,q.height);const z=await new Promise(ok=>q.toBlob(ok,'image/png'));if(z)b=z;
  }finally{URL.revokeObjectURL(u);}
  const m=await cdpImagen(b);return{...m,op};
}
async function cdpTrofeo(id,f){const P=CDP.p;let m;if(!P)return cdpMal('No hay ningún paquete abierto.');try{m=await trImagen(f);}catch(e){return cdpMal(e.message);}if(CDP.p!==P)return cdpMal('Se cerró el paquete.');return cdpHace('Trofeo',()=>{const c=cdpC(id);if(!c)return cdpMal('Ese torneo no está.');cdpPC(c,'trofeo',m.d);return cdpOk({w:m.w,h:m.h,bytes:m.d.length,op:m.op});});}
// a qué torneo va un archivo, por su nombre. Sin tildes, mayúsculas ni signos. Vale el nombre del torneo solo o con el país, y su código. Devuelve {id} o {no: por qué}
function trBuscador(pais){
  const M=new Map(),pon=(k,id)=>{k=k.replace(/ /g,'');if(!k)return;const L=M.get(k);if(!L)M.set(k,[id]);else if(!L.includes(id))L.push(id);};
  for(const c of CDP.p.C.values()){const n=cdpN(c.name),p=cdpN(c.p==='INT'?'internacional':CDP.p.H.paises[c.p]);pon(n,c.id);pon(n+p,c.id);pon(p+n,c.id);pon(cdpN(c.id),c.id);}
  return f=>{const a=cdpN(String(f).replace(/\.[a-z0-9]{2,5}$/i,'')),b=a.replace(/^(trofeo|copa dibujada|imagen)( del| de la| de los| de)? /,''),V=[a,b,b.replace(/ (copia|copy|final|\d{1,2})$/,'')];
    for(const v of V){let L=M.get(v.replace(/ /g,''));if(!L)continue;if(L.length>1){const q=L.filter(i=>cdpC(i).p===pais);if(q.length===1)L=q;}return L.length===1?{id:L[0]}:{no:`Hay ${L.length} torneos con ese nombre: sumale el país`};}return{no:'Ningún torneo se llama así'};};
}
// varias de una vez, en un solo paso para deshacer. av(cuántas van)
async function cdpTrofeos(F,pais,av){
  const P=CDP.p,si=[],no=[],ya=new Map();if(!P)return cdpMal('No hay ningún paquete abierto.');const bu=trBuscador(pais);F=[...F];const L=F.slice(0,300);for(const f of F.slice(300))no.push([f.name,'Entran hasta 300 por vez']);
  let i=0;for(const f of L){if(av)av(i++);const q=bu(f.name);if(q.no){no.push([f.name,q.no]);continue;}if(ya.has(q.id)){no.push([f.name,`Ya había otra para ${cdpC(q.id).name}`]);continue;}try{const m=await trImagen(f);ya.set(q.id,m.d);si.push([f.name,q.id]);}catch(e){no.push([f.name,e.message.replace(/\.$/,'')]);}await cdpAire();if(CDP.p!==P)return cdpMal('Se cerró el paquete.');}
  if(si.length){const r=cdpHace('Cargar trofeos',()=>{for(const[id,d]of ya){const c=cdpC(id);if(c)cdpPC(c,'trofeo',d);}});if(r.mal)return r;}return cdpOk({si,no});
}
const trCdp=(c,o)=>trHtml(trQue(c,[...CDP.p.C.values()]),o);
const trResumen=c=>[typeof c.trofeo==='string'?'Trofeo propio':'Trofeo del juego',c.logo?'logo propio':''].filter(Boolean).join(' y ');

/* ---- las pantallas ---- */
function pkTImagen(c){
  const M=cdpMasTorneo(c.id),im=M.imp||(M.auto||{}).imp||3,q=trQue(c,[...CDP.p.C.values()]),pro=typeof c.trofeo==='string';
  return pkTPan('El trofeo',c.trofeo!=null?pkTBt('img|trofeo|','El que le toca'):'',pkTErr()+pkTSc('im',`<div class="pkt-lg"><div class="lg">${trCdp(c,{alto:0,k:'tr-gr'})}</div><div><button class="btn chico" data-act="pkTRImg">${pro?'Cambiar imagen':'Usar una imagen'}</button><p class="pk-no">${pro&&ui.pk.trOp===c.id?'Esa imagen no tiene el fondo transparente.':'PNG o WebP con el fondo transparente.'}</p></div></div>
${TR_LAM?`<div class="tr-g" role="group" aria-label="Modelos">${TR_NOM.map((n,i)=>`<button data-act="pkTDo" data-v="img|trofeo|${i+1}" aria-pressed="${!pro&&q.m===i+1}" aria-label="${n}">${trHtml({m:i+1,t:q.t},{alto:44})}</button>`).join('')}</div>`:''}${pro?'':pkTSeg('',CDP_METAL,q.t,'img|metal')}
<h3>Logo y color</h3><div class="tr-lo"><span class="lg">${M.logo?`<img src="${esc(M.logo)}" alt="Logo de ${esc(c.name)}">`:'<small>Sin logo</small>'}</span><button class="btn chico" data-act="pkTFoto">${M.logo?'Cambiar logo':'Cargar un logo'}</button>${M.logo?pkTBt('img|logo|','Sin logo'):''}</div><div class="pkt-co"><label class="pk-co"><input type="color" data-pkt="img|col" value="${esc(M.col||'#F2C230')}"><span>Color del torneo</span></label>${M.col?pkTBt('img|col|','El de siempre'):''}</div>`))
  +pkTPan('Importancia',M.imp?pkTBt('img|imp|','Que lo decida el juego'):'',pkTSc('pe',`<div class="pkt-lk">${CDP_IMP.slice().reverse().map(([v,t])=>pkTFi('pkTDo','img|imp|'+v,t,'',{on:+v===+im,cl:'pkt-t',der:+v===+im?`<i class="pk-la">${ICO(pkTI.ok,18)}</i>`:''})).join('')}</div><p class="pk-no">Cambia los premios, la gente en la cancha y cuánto vale ganarlo.</p>`));
}
// lo que pasó al cargar varios
function trPanel(des){
  const T=ui.pk.trs,x=(a,b,i='')=>`<div class="pkt-x tr-x">${i||'<i class="tr-no"></i>'}<span>${esc(b)}</span><small>${esc(a)}</small></div>`;
  if(!T.si)return pkTPan('Cargar trofeos','',`<p class="pk-no" role="status" id="trva">${trVa(T)}</p>`);
  return pkTPan('Cargar trofeos',T.si.length?des:'',pkTSc('trs',`<p class="pk-no" role="status">${T.si.length?`${T.si.length===1?'Entró 1 trofeo':`Entraron ${T.si.length} trofeos`}${T.no.length?` y ${T.no.length===1?'1 imagen quedó':T.no.length+' imágenes quedaron'} afuera`:''}.`:'No entró ninguna imagen.'}</p>${T.no.length?`<h3>Quedaron afuera</h3><div class="pkt-lk">${T.no.map(([f,t])=>`<div class="pkt-x tr-x"><span>${esc(f)}<small class="mal">${esc(t)}</small></span></div>`).join('')}</div>`:''}${T.si.length?`<h3>Entraron</h3><div class="pkt-lk">${T.si.map(([f,id])=>{const c=cdpC(id);return c?`<div class="pkt-x tr-x">${trCdp(c,{alto:34,k:'tr-34'})}<span>${esc(c.name)}<small>${esc(pkTP(c.p))}</small></span><small>${esc(f)}</small></div>`:'';}).join('')}</div>`:''}<button class="btn chico" data-act="pkTRCar">Cargar más</button>`));
}
const trVa=T=>`Revisando ${T.va+1} de ${T.n}`;
const trFila=()=>pkTFi('pkTRCar','','Cargar trofeos','Varias imágenes juntas, por su nombre',{izq:`<i class="tr-mas">${ICO('<path d="M12 5v14M5 12h14"/>',18)}</i>`,cl:'tr-ca'});
// elegir archivos
function trArch(varios,fn){const i=document.createElement('input');i.type='file';i.accept='image/png,image/webp';i.multiple=varios;i.onchange=()=>{if(i.files&&i.files.length)fn([...i.files]);};i.click();}
function trAct(a,da){
  const K=ui.pk,li=()=>{if(ui.pk!==K)return;render();pkTTras();};
  if(a==='pkTRImg')trArch(false,f=>{const id=K.tor;K.dice='';cdpTrofeo(id,f[0]).then(r=>{da(r);K.trOp=r.op?id:0;li();});});
  else if(a==='pkTRCar')trArch(true,f=>{K.trs={va:0,n:f.length};K.dice='';li();cdpTrofeos(f,K.paisT,i=>{if(K.trs)K.trs.va=i;const e=$('#trva');if(e)e.textContent=trVa(K.trs);}).then(r=>{da(r);K.rev=null;K.trs=r.mal?null:r;li();});});
}
