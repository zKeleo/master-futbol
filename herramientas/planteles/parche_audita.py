# Cierra lo que encontró la auditoría (ver audita/AVANCE.md). python3 parche_audita.py [index]   Arregla también el sw.js que esté al lado del index.
# Va AL FINAL, después de parche_version.py y de los de la v68 (mimundo, creador, paqui, paq). Lo que parche_paq.py ya arregló se saltea solo.
# No toca la simulación. Ojo: mipaq.js corta el texto del juego en "ptCargar();S=cargar();": esa línea queda igual y todo lo que escucha eventos va después.
import sys,os,re
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
assert 'function noAbre(' not in s,'este parche ya está puesto'

# --- 1. textos de afuera: que un color o un número no puedan llamar a otro sitio -------------------------------------------------
rep("""SEG_TX={'<':'‹','>':'›','"':'”','`':'’'};""","""SEG_TX={'<':'‹','>':'›','"':'”','`':'’','\\\\':'/'};""")
rep("const segTx=s=>/[<>\"`\\u0000-\\u001f\\u007f\\u2028\\u2029]/.test(s)?s.replace(/[<>\"`]/g,c=>SEG_TX[c]).replace(","const SEG_CSS=/(url|image|image-set|src|element|paint|cross-fade)\\(/gi;\nconst segTx=s=>/[<>\"`\\\\(\\u0000-\\u001f\\u007f\\u2028\\u2029]/.test(s)?s.replace(/[<>\"`\\\\]/g,c=>SEG_TX[c]).replace(SEG_CSS,'$1 (').replace(")

# --- 2. una partida de afuera (archivo o texto pegado) pasa siempre por la misma puerta ------------------------------------------
rep("async function cargarPartida(f){","""// Entra solo si se puede dibujar; si no, queda la que estaba. El lugar (gid) es siempre el de la partida abierta: el que trae el archivo puede ser el de OTRA partida guardada
function partidaEntra(o,tab){
  const s=segLimpia(o),antes=S,de=s&&s.gid;
  if(!s||s.v!==1||!s.teams||!Array.isArray(s.comps)||!s.se||!s.config||!Array.isArray(s.hist))return'Eso no es una partida de Master Fútbol.';
  const pone=(x,t)=>{S=x;CLAS_DE=null;PLANT.clear();Object.assign(ui,{rev:null,ronda:{},panel:null,etapa:{},tab:t});ajustarUi();};
  try{if(antes.gid)s.gid=antes.gid;else delete s.gid;delete s.sinElegir;pone(normalizar(s),'inicio');ligas();posicionesOk();render();ui.tab=tab;render();}
  catch(e){pone(antes,'armado');render();return'La partida está dañada y no se pudo abrir. Seguís con la que tenías.';}
  usarMiPais();guardarYa();if(typeof de==='string'&&de&&de!==(S.gid||'p1'))escDeOtra(de);else escCargar();return'';
}
// si el archivo salió de otro lugar de este celular, trae sus escudos
async function escDeOtra(de){try{const st=S,n=de.length+1,k=await dbHacer('e','readonly',q=>q.getAllKeys(rangoEsc(de))),v=await dbHacer('e','readonly',q=>q.getAll(rangoEsc(de))),m={};k.forEach((x,i)=>{const id=x.slice(n);if(st.teams[id]&&st.teams[id].escudo==='db')m[id]=v[i];});if(S!==st||!k.length)return;for(const x in ESC)delete ESC[x];Object.assign(ESC,m);await escGuardar(m);render();}catch(e){}}
async function cargarPartida(f){""")
a=s.index("  const s=segLimpia(o&&o.formato==='master-futbol-partida'?o.partida:o);\n");b=s.index("}\n// chequeo rápido de que la partida cargada se puede mostrar",a)
s=s[:a]+"""  const x=o&&o.formato==='master-futbol-partida'?o.partida:o;if(!x||x.v!==1)return msgPack('Ese archivo no es una partida de Master Fútbol.',true);
  if(!confirm(`¿Cargar la partida del archivo (temporada ${Math.round(+x.year)||'?'})?\\n\\nReemplaza la partida actual, que se pierde si no la guardaste.`))return;
  const m=partidaEntra(x,'armado');msgPack(m||`Listo: se cargó la partida (temporada ${S.year}).`,!!m);
"""+s[b:]
a=s.index("    case'cargar':{try{const s=JSON.parse($('#datosTxt').value);");b=s.index("\n",a)
s=s[:a]+"    case'cargar':{let m='Ese texto no es una partida de Master Fútbol.';try{const o=JSON.parse($('#datosTxt').value);m=partidaEntra(o&&o.formato==='master-futbol-partida'?o.partida:o,'temporada');}catch(err){}if(m){if(!$('#datosMsg'))abrir('datos');const x=$('#datosMsg');if(x)x.textContent=m;return;}break;}"+s[b:]

# --- 3. los paquetes que vienen de la red pasan por la misma limpieza que los de archivo -----------------------------------------
rep("try{const pk=JSON.parse(await dbLeer('packs',Q.id));if(pk&&","try{const pk=segLimpia(JSON.parse(await dbLeer('packs',Q.id)));if(pk&&")
rep("const txt=await new Blob(partes).text(),pk=JSON.parse(txt);","const txt=await new Blob(partes).text(),pk=segLimpia(JSON.parse(txt));")

# --- 4. abrir: si la partida no se puede leer o dibujar, no se pisa: se avisa y se elige -----------------------------------------
rep("function cargar(){try{const r=localStorage.getItem(CLAVE);if(r){const s=JSON.parse(r);if(s&&s.v===1&&s.se)return normalizar(s);}}catch(e){}return null;}","""// MAL: lo que había guardado y no se pudo abrir. ABRE cuenta las veces seguidas que el juego no llegó a mostrarse (una partida que lo cuelga)
const ABRE='master-futbol.abre';let MAL=null,VECES=0;
function cargar(){
  let r=null;try{r=localStorage.getItem(CLAVE);VECES=+localStorage.getItem(ABRE)||0;if(r)localStorage.setItem(ABRE,VECES+1);}catch(e){}if(!r)return null;
  if(VECES>1){MAL=r;return null;}
  try{const s=JSON.parse(r);if(s&&s.v===1&&s.se)return normalizar(s);if(s&&s.grande)return null;}catch(e){}MAL=r;return null;
}
const abrio=()=>{try{localStorage.removeItem(ABRE);}catch(e){}};
async function noAbre(tx){ // tx: el texto que no abrió, o null si la partida grande no está
  abrio();cargaLista(true);S=null;clearTimeout(tg);tg=null;if(document.getElementById('rescate'))return;
  let g='p1',copia=null;try{g=(JSON.parse(localStorage.getItem(PT_CLAVE))||{}).act||'p1';}catch(e){}
  try{if(tx&&tx.length<200&&/"grande"/.test(tx))tx=await dbLeer('partidas','actual')||tx;}catch(e){}
  try{const c=await dbLeer('partidas',g);if(c&&c!==tx){const q=JSON.parse(c);if(q&&q.v===1&&q.se&&q.teams)copia=c;}}catch(e){}
  const d=document.createElement('div');d.id='rescate';d.setAttribute('role','alertdialog');d.setAttribute('aria-label','No se pudo abrir tu partida');
  d.innerHTML=`<div><h1>No se pudo abrir tu partida</h1><p>${tx?'Lo que tenías guardado no se borró. ':''}Probá de nuevo; si sigue igual, elegí cómo seguir.</p><button class="btn prim" data-r="otra">Probar de nuevo</button>${copia?'<button class="btn" data-r="copia">Abrir la última copia</button>':''}${tx?'<button class="btn" data-r="baja">Guardarla en un archivo</button>':''}<button class="btn" data-r="sin">Seguir sin esa partida</button></div>`;
  document.body.appendChild(d);const aparta=async()=>{if(tx)try{await dbPoner('partidas','rescate',tx);}catch(e){try{localStorage.removeItem(CLAVE);localStorage.setItem('master-futbol.rescate',tx);}catch(x){}}};
  d.onclick=async e=>{const b=e.target.closest('button'),r=b&&b.dataset.r;if(!r)return;e.stopPropagation();
    if(r==='baja')return descargar('master-futbol-rescate.json',tx);b.disabled=true;
    if(r!=='otra'){await aparta();try{localStorage.removeItem(CLAVE);}catch(e){}}
    if(r==='copia')try{if(copia.length>LIMITE_TXT)throw 0;localStorage.setItem(CLAVE,copia);}catch(e){try{await dbPoner('partidas','actual',copia);localStorage.setItem(CLAVE,'{"v":1,"grande":1}');}catch(x){}}
    location.reload();};
}""")
s,n=re.subn(r"function arrancar\(\)\{\n  if\(!S\)\{S=inicial\(\);armarTemporada\(\);(guardarYa\(\);)?\}\n  ajustarUi\(\);usarMiPais\(\);\n  render\(\);escCargar\(\)\.then\(escArregla\);cargaLista\(\);pfIniciar\(\);\n\}",lambda m:"""function arrancar(){
  if(MAL)return void noAbre(MAL);
  try{if(!S){S=inicial();armarTemporada();%s}
  ajustarUi();usarMiPais();render();}catch(e){console.error(e);let t=null;try{t=localStorage.getItem(CLAVE);}catch(x){}return void noAbre(t);}
  abrio();unaSola();escCargar().then(escArregla);cargaLista();pfIniciar();
  // una copia de la partida abierta por si la próxima vez no abre: en su mismo lugar de "Mis partidas"
  setTimeout(()=>{const f=()=>{if(S&&!S.sinElegir&&!otraPest())dbPoner('partidas',S.gid||'p1',partidaTxt()).catch(()=>{});};window.requestIdleCallback?requestIdleCallback(f,{timeout:5e3}):f();},2e4);
  // instalado, le pide al celular que no borre lo guardado cuando falta lugar
  try{if(navigator.storage&&navigator.storage.persist&&(window.MFApp||matchMedia('(display-mode:fullscreen),(display-mode:standalone)').matches))navigator.storage.persist().catch(()=>{});}catch(e){}
}"""%(m.group(1) or ''),s);assert n==1,('arrancar',n)
rep(".then(t=>{S=normalizar(JSON.parse(t));PG.hay=true;arrancar();}).catch(()=>{if(k>0)return setTimeout(()=>leerG(k-1),600);S=null;",".then(t=>{const x=normalizar(JSON.parse(t));S=x;PG.hay=true;arrancar();}).catch(()=>{if(k>0)return setTimeout(()=>leerG(k-1),600);dbLeer('partidas','actual').catch(()=>null).then(t=>noAbre(t||null));@@")
a=s.index("@@");b=s.index("});\n  leerG(3);",a);s=s[:a]+s[b:]
rep("  leerG(3);\n","  leerG(2);\n")
rep("if(x&&Array.isArray(x.l))PT=x;","if(x&&Array.isArray(x.l)){x.l=x.l.filter(p=>p&&typeof p.id==='string');PT=x;}")

# --- 5. guardar: ninguna falla queda callada, y la base trabada no deja al juego esperando ---------------------------------------
rep("function avisarLugar(){if(avisoLugar)return;avisoLugar=true;alert(","function avisarLugar(no){if(avisoLugar||!S||S.sinElegir)return;avisoLugar=true;alert(no?'No se pudo guardar la partida. Cerrá el juego y volvé a abrirlo; si sigue pasando, guardala en un archivo desde Armado.':")
rep("  }catch(e){if(e&&/quota/i.test(e.name+e.message))guardarGrande(partidaTxt());}","  }catch(e){if(e&&/quota/i.test(e.name+e.message))guardarGrande(partidaTxt());else{console.error(e);avisarLugar(1);}}")
rep("function guardarYa(){\n","function guardarYa(){\n  if(!S||otraPest())return;\n")
rep("async function ptGuardarActual(){if(S.sinElegir)return;","async function ptGuardarActual(){if(S.sinElegir||otraPest())return;")
rep("r.onsuccess=()=>ok(r.result);r.onerror=()=>mal(r.error);r.onblocked=","let tarde=0;const q=setTimeout(()=>{tarde=1;mal(new Error('la base no contesta'));},7e3);r.onsuccess=()=>{clearTimeout(q);if(tarde)r.result.close();else ok(r.result);};r.onerror=()=>{clearTimeout(q);mal(r.error);};r.onblocked=")
# el navegador tarda unos segundos en bajar localStorage al disco: si se cortara justo ahí, lo grande todavía tiene que estar
rep("{PG.hay=false;dbSacar('partidas','actual').catch(()=>{});}","{PG.hay=false;setTimeout(()=>{if(!PG.hay&&!PG.escribe)dbSacar('partidas','actual').catch(()=>{});},2e4);}")

# --- 6. una sola pestaña guarda: la última que se abrió ---------------------------------------------------------------------------
rep("let avisoLugar=false;","""let avisoLugar=false;
// si el juego se abre en otra pestaña, esta deja de guardar (si no, pisaría lo que se juega en la nueva)
const PEST='master-futbol.abierta',PEST_YO=Date.now().toString(36)+(typeof performance!=='undefined'?Math.round(performance.now()*1e3).toString(36):'');let PEST_ON=false;
function otraPest(){if(!PEST_ON)return false;let v=null;try{v=localStorage.getItem(PEST);}catch(e){}if(!v||v===PEST_YO)return false;
  if(!document.getElementById('otra')){const d=document.createElement('div');d.id='otra';d.setAttribute('role','alertdialog');d.innerHTML='<div><h1>El juego está abierto en otra pestaña</h1><p>Seguí en esa, o traé la partida para acá.</p><button class="btn prim">Seguir acá</button></div>';d.onclick=e=>{e.stopPropagation();if(e.target.closest('button'))location.reload();};document.body.appendChild(d);}return true;}
function unaSola(){try{localStorage.setItem(PEST,PEST_YO);PEST_ON=true;}catch(e){return;}addEventListener('storage',e=>{if(e.key===PEST)otraPest();});for(const v of['pageshow','focus'])addEventListener(v,otraPest);document.addEventListener('visibilitychange',()=>{if(!document.hidden)otraPest();});}""")
k=s.index("</style>");s=s[:k]+"#rescate,#otra{position:fixed;inset:0;z-index:90;display:flex;align-items:center;justify-content:center;overflow:auto;padding:16px;background:var(--fondo,#0E1A36);color:var(--texto,#F2F4F8)}#rescate>div,#otra>div{display:flex;flex-direction:column;gap:10px;width:min(380px,100%);margin:auto}#rescate h1,#otra h1{margin:0;font-size:26px;line-height:1.1}#rescate p,#otra p{margin:0 0 6px;line-height:1.4}#rescate .btn,#otra .btn{margin:0!important;min-height:44px;width:100%}\n"+s[k:]

# --- 7. nombres que se dibujaban sin escapar (un "<" escrito a mano rompía la tabla) ----------------------------------------------
n=0
for x in["PAISES[l.p]","PAISES[paisComp(id)]","PAISES[L.p]","PAISES[d.p]","PAISES[p]","PAISES[c.p]","PAISES[o.p]","PAISES[S.teams[t].p]","PAISES[S.teams[f.t].p]"]:
    def cambia(m):
        global n
        if s[max(0,m.start()-40):m.start()].endswith("!=='OTR'?` de "):return m.group(0)
        n+=1;return'${esc('+x+')}'
    s=re.sub(re.escape('${'+x+'}'),cambia,s)
a="</h2>${sub?`<span>${sub}</span>`:''}${cerrar?"
if a in s:rep(a,a.replace("${sub}","${esc(sub)}"))
rep(",...cps].filter(Boolean)",",...cps.map(x=>esc(x))].filter(Boolean)") # la historia del club, en su ficha
rep("`. Bajan ${t.baja.n} a ${b.name}`","`. Bajan ${t.baja.n} a ${esc(b.name)}`")
open(f,'w',encoding='utf-8').write(s);print('auditoría ok, países escapados',n)

# --- 8. sw.js: solo borra copias del juego y no guarda una respuesta que no es lo que se pidió -------------------------------------
g=os.path.join(os.path.dirname(os.path.abspath(f)),'sw.js')
if os.path.exists(g):
    s=open(g,encoding='utf-8').read()
    if 'function sirve(' not in s:
        rep("self.addEventListener('install'","""// Un wifi con página de entrada o un error del sitio pueden contestar "todo bien" con otra cosa: eso no se guarda.
async function sirve(r, url) {
  if (!r || !r.ok || r.redirected) return false;
  const n = new URL(url, location.href).pathname.split('/').pop(), pagina = n === '' || n === 'index.html';
  if (/text\\/html/.test(r.headers.get('content-type') || '') !== pagina) return false;
  if (!pagina) return true;
  const t = await r.clone().text();
  return t.includes('const JUEGO_V=') && /<\\/html>\\s*$/.test(t);
}
async function instala() {
  const c = await caches.open(CACHE);
  try {
    await Promise.all(ARCHIVOS.map(async a => {
      const r = await fetch(new Request(a, { cache: 'reload' }));
      if (!await sirve(r, a)) throw new Error('no sirve ' + a);
      await c.put(a, r);
    }));
  } catch (e) { await caches.delete(CACHE); throw e; }
}

self.addEventListener('install'""")
        s,n=re.subn(r"e\.waitUntil\(caches\.open\(CACHE\)\.then\(c => c\.addAll\(.*?\)\)\.then\(\(\) => self\.skipWaiting\(\)\)\);","e.waitUntil(instala().then(() => self.skipWaiting()));",s);assert n==1,'install'
        rep("ks.filter(k => k !== CACHE)","ks.filter(k => k.startsWith('master-futbol-') && k !== CACHE)")
        rep(".then(r => { if (r.ok) c.put(e.request, r.clone()); return r; })",".then(async r => {\n      const copia = r.clone();\n      if (await sirve(r, e.request.url)) await c.put(e.request.url.split('?')[0], copia).catch(() => {});\n      return r;\n    })")
        # la lista de la comunidad nunca se guarda ni se sirve de una copia: de ella depende sacar un paquete rápido
        rep("  e.respondWith(caches.open(CACHE)","  if (ruta === 'comunidad.json') return e.respondWith(fetch(e.request.url, { cache: 'no-store' }));\n  e.respondWith(caches.open(CACHE)")
        rep("    return guardada || red;\n  }));","    return guardada || red;\n  }).catch(() => fetch(e.request)));")
        open(g,'w',encoding='utf-8').write(s)
    print('sw ok')
