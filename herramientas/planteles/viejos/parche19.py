f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("  if(pk.campeones&&typeof pk.campeones==='object')st.campeones=clone(pk.campeones);","  if(pk.campeones&&typeof pk.campeones==='object')st.campeones=clone(pk.campeones);\n  if(Array.isArray(pk.continentes))st.continentes=pk.continentes.filter(c=>Array.isArray(c)&&Array.isArray(c[1])).map(([n,p])=>[String(n),p.map(String)]);")
# --- continentes
rep("function chipsPais(ps){\n","""/* Con muchos países (el paquete Mundo) todo se elige en dos pasos: el continente y el país. S.continentes=[[nombre,[países]]…] */
const contsCon=ps=>(S.continentes||[]).map(([n,l])=>[n,l.filter(p=>ps.includes(p))]).filter(c=>c[1].length);
const contDe=p=>{const c=(S.continentes||[]).find(c=>c[1].includes(p));return c?c[0]:null;};
function chipsCont(ps,cual,act){const C=contsCon(ps);if(C.length<2)return{h:'',ps};const c=C.find(c=>c[0]===cual)||C[0];return{h:`<div class="conts" role="group" aria-label="Continentes">${C.map(([n])=>`<button data-act="${act}" data-v="${esc(n)}" aria-pressed="${n===c[0]}">${esc(n)}</button>`).join('')}</div>`,ps:c[1]};}
function chipsPais(ps){
""")
rep("  const otros=ps.filter(p=>p!==mio),ver=ui.miOtros?otros:otros.filter(p=>p===ui.pais);\n  return`<div class=\"tu-pais\">","  let otros=ps.filter(p=>p!==mio);const K=ui.miOtros?chipsCont(otros,ui.contP||contDe(ui.pais),'contP'):{h:'',ps:otros};if(ui.miOtros)otros=K.ps;const ver=ui.miOtros?otros:otros.filter(p=>p===ui.pais);\n  return K.h+`<div class=\"tu-pais\">")
# --- elegir país
rep("  const pk=S.pack||{};\n  return`<div class=\"elige-velo\">","  const pk=S.pack||{},K=chipsCont(ps,ui.contE||contDe(sel),'contE');\n  return`<div class=\"elige-velo\">")
rep("<div class=\"paises\">${ps.map(card).join('')}</div><footer>","${K.h}<div class=\"paises${K.ps.length>15?' muchos':''}\">${K.ps.map(card).join('')}</div><footer>")
rep("    case'elegirPais':ui.elige=v;break;","    case'elegirPais':ui.elige=v;break;\n    case'contE':{ui.contE=v;const c=(S.continentes||[]).find(c=>c[0]===v),p=c&&c[1].find(p=>ligas().some(l=>l.p===p));if(p)ui.elige=p;break;}\n    case'contP':{ui.contP=v;break;}\n    case'contQ':{const c=(S.continentes||[]).find(c=>c[0]===v);if(c)ui.eqPais=c[1].find(p=>Object.values(S.teams).some(t=>t.p===p))||ui.eqPais;break;}")
# --- equipos
rep("  let h=`<div class=\"chips linea\">${ps.map(p=>chip('eqPais',p,PAISES[p],p===ui.eqPais)).join('')}</div><label","  const K=chipsCont(ps,contDe(ui.eqPais),'contQ');\n  let h=`${K.h}<div class=\"chips linea\">${K.ps.map(p=>chip('eqPais',p,PAISES[p],p===ui.eqPais)).join('')}</div><label")
# --- copas
rep("  let h=`<div class=\"chips linea\">${cs.map(c=>chip('copa',c.id,c.name,c.id===ui.copa)).join('')}</div>`;\n  const cup=se.copas[ui.copa],d=comp(ui.copa);","  let h=chipsCopas(cs);\n  const cup=se.copas[ui.copa],d=comp(ui.copa);")
rep("  if(!cup)return h+`</div><p class=\"vacio\">No se juega esta temporada:","  if(!cup&&d.cada)return h+`</div><p class=\"vacio\">Se juega cada ${d.cada.n} años. La próxima es en ${proximaCopa(d,S.year+(tocaCopa(d,S.year)?0:1))}.</p>`;\n  if(!cup)return h+`</div><p class=\"vacio\">No se juega esta temporada:")
rep("function vCopas(){\n","""// de qué países salen los clubes de una copa
function paisesCopa(c,prof=0){const o=new Set();if(!c||prof>4)return o;if(c.p!=='INT')return o.add(c.p);
  for(const f of c.fuentes){if(f.paises)f.paises.forEach(p=>o.add(p));else if(f.lista)f.lista.forEach(t=>S.teams[t]&&o.add(S.teams[t].p));else if(f.equipo)S.teams[f.equipo]&&o.add(S.teams[f.equipo].p);else if(f.liga&&comp(f.liga))o.add(comp(f.liga).p);else if(f.copa&&f.copa!==c.id)paisesCopa(comp(f.copa),prof+1).forEach(p=>o.add(p));}
  return o;}
/* con pocas copas van todas a la vista; con muchas, las de tu país, las de tu continente y las mundiales, y el resto en una lista */
function chipsCopas(cs){
  const mio=S.miPais;if(cs.length<=12||!mio)return`<div class="chips linea">${cs.map(c=>chip('copa',c.id,c.name,c.id===ui.copa)).join('')}</div>`;
  const con=(S.continentes||[]).find(c=>c[1].includes(mio)),mias=cs.filter(c=>{if(c.p===mio)return true;if(c.p!=='INT')return false;if(!con)return true;const p=paisesCopa(c);return p.has(mio)||con[1].some(x=>p.has(x));}),otras=cs.filter(c=>!mias.includes(c));
  const act=otras.find(c=>c.id===ui.copa),g={};for(const c of otras){const k=c.p==='INT'?[...paisesCopa(c)].map(contDe).find(Boolean)||PAISES.INT:PAISES[c.p]||c.p;(g[k]=g[k]||[]).push(c);}
  return`<div class="copas-fila"><div class="chips linea">${mias.map(c=>chip('copa',c.id,c.name,c.id===ui.copa)).join('')}</div><label class="otras${act?' on':''}"><span class="sr">Otras copas</span><select data-ch="copaOtra"><option value="">Otras copas</option>${Object.entries(g).map(([k,l])=>`<optgroup label="${esc(k)}">${l.map(c=>`<option value="${esc(c.id)}"${c===act?' selected':''}>${esc(c.name)}</option>`).join('')}</optgroup>`).join('')}</select></label></div>`;
}
function vCopas(){
""")
rep("    case'histLiga':ui.histLiga=v;break;","    case'histLiga':ui.histLiga=v;break;\n    case'copaOtra':if(v){ui.copa=v;ui.rCopa=null;}break;")
# --- bienvenida con muchos paquetes: el que junta todo arriba y los demás en grilla, con crear torneos como uno más
rep("    :`<h1>¿Dónde querés jugar?</h1><div class=\"bv-packs\"","""    :L.length>3?(()=>{const pk=p=>`<button class="bv-pk${p.une?' todo':''}" data-act="bvElegir" data-v="${esc(p.id)}" aria-pressed="${p===Q}"><b>${esc(p.nombre)}</b><span>${p.une?`Todos los continentes en la misma partida: ${p.clubes.toLocaleString('es-UY')} clubes`:`${p.clubes} clubes`}</span></button>`,M=L.filter(p=>p.une),R=L.filter(p=>!p.une);
      return`<h1>¿Dónde querés jugar?</h1><div class="bv-packs grilla" role="group" aria-label="Paquetes">${M.map(pk).join('')}${R.map(pk).join('')}<button class="bv-pk crear" data-act="bvSin"><b>Crear mis torneos</b><span>Tus clubes, tus reglas</span></button></div>
<div class="bv-pie"><button class="btn prim" data-act="bvBajar">${ya?`Empezar con ${esc(Q.nombre)}`:`${flecha}Descargar ${esc(Q.nombre)}`}</button><p class="bv-peso">${ya?'Ya lo tenés en tu celular':`Pesa ${mbTxt(pqPeso(Q))} MB y se baja una sola vez`}</p></div>`;})()
    :`<h1>¿Dónde querés jugar?</h1><div class="bv-packs\"""")
rep("<div class=\"bv\"><section class=\"bv-izq\">","<div class=\"bv${L.length>3&&B.fase==='oferta'?' ancha':''}\"><section class=\"bv-izq\">")
# --- estilos
rep(".bv-pk[aria-pressed=true]{border-color:var(--texto);background:var(--panel2)}",""".bv-pk[aria-pressed=true]{border-color:var(--texto);background:var(--panel2)}
.bv.ancha{grid-template-columns:minmax(0,1.55fr) minmax(0,1fr)}
.bv-packs.grilla{grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.grilla .bv-pk{display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:3px;min-height:62px;padding:8px 13px}
.grilla .bv-pk.todo{grid-column:1/-1;min-height:66px}.grilla .bv-pk.todo b{font-size:27px}
.grilla .bv-pk.crear{background:none;border:2px solid var(--borde2,#3A4E80)}
.bv-pie{display:flex;align-items:center;gap:16px}.bv-pie .btn.prim{flex:0 1 auto;min-width:270px}.bv-pie .bv-peso{margin:0!important;font-size:12.5px;color:var(--texto2)}
.conts{display:flex;gap:4px;margin:0 0 10px;overflow-x:auto;scrollbar-width:none}
.conts button{flex:0 0 auto;min-height:40px;padding:0 14px;border:0;border-bottom:3px solid transparent;background:none;color:var(--texto2);font:700 17px 'Saira Condensed',system-ui;cursor:pointer;white-space:nowrap}
.conts button[aria-pressed=true]{color:var(--texto);border-bottom-color:var(--texto)}
.copas-fila{display:flex;align-items:center;gap:10px;margin-bottom:var(--s3)}.copas-fila .chips{flex:1 1 auto;min-width:0;margin:0}
.otras{flex:0 0 auto}.otras .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.otras select{min-height:44px;max-width:180px;border-radius:22px;border:1px solid var(--linea);background:var(--panel);color:var(--texto);font:600 14px system-ui;padding:0 14px}
.otras.on select{background:var(--texto);color:var(--fondo)}""")
rep("body.fija .elige{max-height:calc(100% - 12px);",".elige .conts{margin:0 0 10px}.paises.muchos{max-height:min(46vh,340px);overflow:hidden auto;scrollbar-width:thin;padding-right:2px}\nbody.fija .elige{max-height:calc(100% - 12px);")
open(f,'w').write(s)
