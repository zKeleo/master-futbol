f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("function guardarYa(){try{localStorage.setItem(CLAVE,JSON.stringify(S));avisoLugar=false;}",r"""/* Lo que se guarda: el historial va apretado (cada fila de una tabla en unas 10 letras en vez de 30) y cada temporada
   terminada se escribe una sola vez. Al abrir, normalizar() lo deja como siempre: el resto del juego no se entera. */
const HTXT=new WeakMap();
function tablaCorta(t){
  if(!Array.isArray(t)||!t.length||!t.every(r=>r.length===7&&/^[\w-]+$/.test(r[0])&&r.slice(1).every(v=>Number.isInteger(v)&&v>=0&&v<9000)))return t;
  return[t.map(r=>r[0]).join(','),t.map(r=>r.slice(1).map(v=>String.fromCharCode(200+v)).join('')).join('')].join(' ');
}
function tablaLarga(t){
  if(typeof t!=='string')return t;const[a,b]=t.split(' ');
  return a.split(',').map((id,i)=>[id,...Array.from({length:6},(_,k)=>b.charCodeAt(i*6+k)-200)]);
}
function histTxt(h){
  let x=HTXT.get(h);if(x)return x;const L={};for(const id in h.ligas)L[id]={...h.ligas[id],tabla:tablaCorta(h.ligas[id].tabla)};
  x=JSON.stringify({...h,ligas:L});HTXT.set(h,x);return x;
}
function partidaTxt(){const{hist,...r}=S,t=JSON.stringify(r);return t.slice(0,-1)+(t.length>2?',':'')+'"hist":['+hist.map(histTxt).join(',')+']}';}
/* Cuando la partida se acerca al límite del navegador (unos 5 millones de letras), las temporadas de hace más de 15 años
   de los países que no son el tuyo quedan en lo que importa: campeón, segundo, ascensos, descensos y copas. */
const LIMITE_TXT=4.3e6;
function adelgazar(){
  let n=0;const corte=S.year-15;
  for(const h of S.hist){if(h.fino||h.year>=corte)continue;h.fino=1;n++;for(const id in h.ligas){const l=h.ligas[id];if(l.p===S.miPais)continue;l.tabla=l.tabla.filter((r,i)=>i<2||(l.camp||[]).some(c=>c[1]===r[0]));for(const k of['gol','rec','big'])if(h[k])delete h[k][id];}HTXT.delete(h);}
  return n;
}
function guardarYa(){try{let t=partidaTxt();if(t.length>LIMITE_TXT&&adelgazar())t=partidaTxt();localStorage.setItem(CLAVE,t);avisoLugar=false;}""")
rep("  for(const h of s.hist||[]){if(!h.gol)h.gol={};if(!h.rec)h.rec={};}\n","  for(const h of s.hist||[]){if(!h.gol)h.gol={};if(!h.rec)h.rec={};for(const id in h.ligas)h.ligas[id].tabla=tablaLarga(h.ligas[id].tabla);}\n")
open(f,'w').write(s)
