f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# --- parejas: una ronda suelta donde juegan todos, sean cuantos sean
rep("const rondasJug=(e,R)","const rondasEt=(e,n)=>e.parejas?Math.min(1,rondasLl(n)):rondasLl(n);\nconst rondasJug=(e,R)")
rep("const fechasLlave=(e,n)=>{const R=rondasLl(n)","const fechasLlave=(e,n)=>{const R=rondasEt(e,n)")
rep("ko:[],plan:{R:rondasLl(ts.length)}};","ko:[],plan:{R:rondasEt(e,ts.length)}};")
rep("const R=rondasLl(n),J=rondasJug(e,R);let k=0,q=n;","const R=rondasEt(e,n),J=rondasJug(e,R);let k=0,q=n;")
rep("const R=rondasLl(n),J=rondasJug(e,R),D=","const R=rondasEt(e,n),J=rondasJug(e,R),D=")
rep("const R=e.cup?e.cup.plan.R:rondasLl(e.n0);","const R=e.cup?e.cup.plan.R:rondasEt(e,e.n0);")
rep("${J===1&&R>1?esc(e.n)","${J===1&&(R>1||e.parejas)?esc(e.n)")
rep("rondas (jugar solo las primeras: quedan\n     varios ganadores)","rondas (jugar solo las primeras: quedan\n     varios ganadores); parejas (una sola ronda en la que juegan todos, sin libres: la mitad sigue)")
# --- soloExtra: cada uno juega solo contra los de la otra zona
rep("  return Math.max(0,...g.map(n=>rueda(n)*(e.vueltas||1)))+(g.length>1?(e.extra|0):0);","  return(e.soloExtra?0:Math.max(0,...g.map(n=>rueda(n)*(e.vueltas||1))))+(g.length>1?(e.extra|0):0);")
rep("  else for(let v=0;v<(e.vueltas||1);v++)fechas.push(","  else if(!e.soloExtra)for(let v=0;v<(e.vueltas||1);v++)fechas.push(")
rep("  if(gs.length>1&&!e.partidos)for(let k=0;k<(e.extra|0);k++){","  if(e.soloExtra){const A=shuffle(gs[0].slice()),B=shuffle(gs.slice(1).flat());for(let k=0;k<(e.extra|0);k++)fechas.push(A.map((a,i)=>[a,B[(i+k)%B.length]]).slice(0,B.length).map(([a,b])=>k%2?[b,a,null,null]:[a,b,null,null]));}\n  else if(gs.length>1&&!e.partidos)for(let k=0;k<(e.extra|0);k++){")
rep("suma false = no cuenta","soloExtra (se juegan solo esas fechas entre zonas);\n     suma false = no cuenta")
# --- los primeros puestos de una copa, para la que los necesita al año siguiente
rep("promo:c.def.efecto?{a:c.def.efecto.arriba,g:ganadoresPromo(c)}:null};}","promo:c.def.efecto?{a:c.def.efecto.arriba,g:ganadoresPromo(c)}:null};\n    const mx=Math.max(0,...copas().flatMap(k=>k.cuando==='durante'?k.fuentes.filter(x=>x.copa===id).map(x=>x.hasta|0):[]));if(c.champ&&mx>2)h.copas[id].top=rankingCopa(c).slice(0,mx);}")
rep("if(h)return h.copas[id]?[h.copas[id].champ,h.copas[id].sub].filter(Boolean):[];","if(h)return h.copas[id]?(h.copas[id].top||[h.copas[id].champ,h.copas[id].sub]).filter(Boolean):[];")
# --- partidas grandes: cuando no entra en localStorage, va a la base del navegador
i=s.index("function guardarYa(){try{let t=partidaTxt();");j=s.index("let tg=null;const guardar=",i)
s=s[:i]+r"""/* La partida va a localStorage mientras entre. Si es más grande (el paquete Mundo, o muchísimas temporadas) va a la caja
   'partidas' con la clave 'actual', y en localStorage queda solo un aviso de que está ahí. */
const PG={escribe:false,otra:null,hay:false};
function avisarLugar(){if(avisoLugar)return;avisoLugar=true;alert('Tu partida ya no entra en el lugar que da el celular, así que lo nuevo no se está guardando. Guardala en un archivo desde Armado.');}
async function guardarGrande(t){
  if(PG.escribe){PG.otra=t;return;}PG.escribe=true;
  try{for(;;){await dbPoner('partidas','actual',t);localStorage.setItem(CLAVE,JSON.stringify({v:1,grande:1}));PG.hay=true;avisoLugar=false;if(!PG.otra)break;t=PG.otra;PG.otra=null;}}
  catch(e){PG.otra=null;try{if(adelgazar()){localStorage.setItem(CLAVE,partidaTxt());PG.hay=false;}else avisarLugar();}catch(x){avisarLugar();}}
  PG.escribe=false;
}
function guardarYa(){
  try{let t=partidaTxt();if(t.length>LIMITE_FINO&&adelgazar())t=partidaTxt();
    if(t.length>LIMITE_TXT||PG.escribe)guardarGrande(t);
    else{localStorage.setItem(CLAVE,t);avisoLugar=false;if(PG.hay){PG.hay=false;dbSacar('partidas','actual').catch(()=>{});}}
  }catch(e){if(e&&/quota/i.test(e.name+e.message))guardarGrande(partidaTxt());}
  try{ptAnotar();}catch(e){}
}
"""+s[j:]
rep("/* Cuando la partida se acerca al límite del navegador (unos 5 millones de letras), las temporadas","/* localStorage da unos 5 millones de letras (LIMITE_TXT). Si la partida pasa de LIMITE_FINO, las temporadas")
rep("const LIMITE_TXT=4.3e6;","const LIMITE_TXT=4.3e6,LIMITE_FINO=12e6;")
rep("async function ptGuardarActual(){if(S.sinElegir)return;guardarYa();await dbPoner('partidas',S.gid||'p1',JSON.stringify(S));}","async function ptGuardarActual(){if(S.sinElegir)return;guardarYa();await dbPoner('partidas',S.gid||'p1',partidaTxt());}")
rep("ptCargar();S=cargar();\nif(!S){S=inicial();armarTemporada();guardarYa();}\najustarUi();usarMiPais();\nrender();escCargar();\n","""ptCargar();S=cargar();
function arrancar(){
  if(!S){S=inicial();armarTemporada();guardarYa();}
  ajustarUi();usarMiPais();
  render();escCargar();
}
let grande=false;try{grande=!S&&!!JSON.parse(localStorage.getItem(CLAVE)||'{}').grande;}catch(e){}
if(!grande)arrancar();
else{
  // la partida está en la base del navegador: se abre un instante después. Si no se puede leer, no se pisa nada.
  const app=$('#app');if(app)app.innerHTML='<p class="vacio" style="padding:40vh 0 0;text-align:center">Abriendo tu partida…</p>';
  const leerG=k=>dbLeer('partidas','actual').then(t=>{S=normalizar(JSON.parse(t));PG.hay=true;arrancar();}).catch(()=>{if(k>0)return setTimeout(()=>leerG(k-1),600);S=null;if(app)app.innerHTML='<p class="vacio" style="padding:40vh 0 0;text-align:center">No se pudo abrir tu partida. Cerrá el juego y volvé a abrirlo.</p>';});
  leerG(3);
}
""")
open(f,'w').write(s)
