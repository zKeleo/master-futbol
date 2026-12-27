# El mundo inventado: clubes, jugadores y torneos que no existen, para el mundo por defecto. python3 parche_mimundo.py [index]
# Va sobre la v67 (después de parche_segu.py) y ANTES de parche_creador.py, que si encuentra la camiseta (k) y la sigla (s) no las repite.
# Mete mimundo.js (no se edita a mano: ver mundo/arma_mimundo.js) y miescudo.js, que tienen que estar al lado de este archivo.
# S.mm marca las partidas nuevas de un mundo inventado (2) o de un paquete con camisetas propias (1). Las partidas de antes y las de los paquetes reales no la tienen y siguen igual.
import sys,os
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f).read();A=os.path.dirname(os.path.abspath(__file__))+'/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("// el paquete con el que arranca una partida nueva",open(A+'mimundo.js').read().rstrip()+"\n// el paquete con el que arranca una partida nueva")
# el mundo por defecto y "Que lo arme el juego"
rep("function inicial(){const s=estadoDesdePack(packInventado());","function inicial(){const s=estadoDesdePack(mmArma());")
rep("ui.cr=null;aplicarPack(packInventado());bvTermina();return;","ui.cr=null;aplicarPack(mmArma());bvTermina();return;")
# el equipo guarda su camiseta y su sigla, y el paquete exportado también
rep("if(e.filial)t.filial=String(e.filial);if(e.info","if(e.filial)t.filial=String(e.filial);if(typeof e.k==='string'&&/^[a-z](:[0-9a-f]{3}([0-9a-f]{3})?)?$/i.test(e.k))t.k=e.k;if(typeof e.s==='string'&&e.s.length<5)t.s=e.s;if(e.info")
rep("if(t.filial)e.filial=t.filial;if(t.info)","if(t.filial)e.filial=t.filial;if(t.k)e.k=t.k;if(t.s)e.s=t.s;if(t.info)")
rep("k=[t.p,t.n,a,b,t.ck||0,t.sel||0].join()","k=[t.p,t.n,a,b,t.ck||0,t.sel||0,t.k||''].join()")
rep("if(f&&!t.ck){","if(t.k){const[e,c]=t.k.split(':');o={e:KIT_P[e]?e:'l',a,b,c:x(c)};}else if(f&&!t.ck){")
rep("{const q=li(A[1]),z=li(A.join('')),","{if((S.teams[id]||{}).s&&!ya.has(S.teams[id].s)){ya.add(o[id]=S.teams[id].s);continue;}const q=li(A[1]),z=li(A.join('')),")
# la marca, los puntos de las temporadas de antes (para los promedios del descenso) y las dos cosas en el paquete exportado
rep("  if(Array.isArray(pk.continentes))st.continentes=","  if(pk.inventado||pk.equipos.some(e=>e.k))st.mm=pk.inventado?2:1;if(pk.previas&&typeof pk.previas==='object')st.previas=clone(pk.previas);\n  if(Array.isArray(pk.continentes))st.continentes=")
rep("const v=PREVIAS[id]&&/Sudam|Mundo/.test(S.pack.nombre)&&PREVIAS[id];","const v=S.mm?(S.previas||{})[id]:PREVIAS[id]&&/Sudam|Mundo/.test(S.pack.nombre)&&PREVIAS[id];")
rep("...(S.campeones?{campeones:clone(S.campeones)}:{})};","...(S.campeones?{campeones:clone(S.campeones)}:{}),...(S.previas?{previas:clone(S.previas)}:{}),...(S.mm===2?{inventado:1}:{})};")
# jugadores: cada país con sus nombres, ningún futbolista de verdad, extranjeros en las ligas y una carrera creíble. El nivel, la edad y el techo salen igual que antes
rep("function nombreNuevo(p,r=Math.random){const br=","function mmJuego(p){return p==='ESP'?NOM_ESP:p==='BRA'?[NOM_PT,APE_PT]:NOM_PAIS[p]||null;}\nfunction nombreNuevo(p,r=Math.random){return S&&S.mm?mmNombre(p,r):nombreAntes(p,r);}\nfunction nombreAntes(p,r=Math.random){const br=")
rep("function plantelInventado(t,year){","function plantelInventado(t,year,mm=S&&S.mm){")
rep("L.push([nombreNuevo(t.p,r),0,p,t.p,year-e,","L.push([mm?'':nombreAntes(t.p,r),0,p,t.p,year-e,")
rep("j[8]=Math.round(j[7]*(j[2]==='A'?.3:j[2]==='M'?.09:j[2]==='D'?.03:0));});return L;","j[8]=Math.round(j[7]*(j[2]==='A'?.3:j[2]==='M'?.09:j[2]==='D'?.03:0));});return mm?mmPlantel(t,L,year):L;")
rep("...plantelInventado(t,st.year)].slice(0,26)","...plantelInventado(t,st.year,st.mm||0)].slice(0,26)")
# las correcciones de datos y de puestos son de los jugadores de verdad: acá no se bajan
rep("if(!S||!S.jug||(S.d26||0)>=DATOS.length||S.sinElegir)return;","if(!S||!S.jug||(S.d26||0)>=DATOS.length||S.sinElegir||S.mm===2)return;")
rep("if(!S||!S.jug||(S.puV||0)>2||S.sinElegir)return;","if(!S||!S.jug||(S.puV||0)>2||S.sinElegir||S.mm===2)return;")
# la vitrina del club: los títulos de las copas entre países del mundo inventado (su clave es la propia copa)
rep("return['liga','copa','champions',","return['liga','copa',...S.comps.filter(mmCopa).map(c=>c.id),'champions',")
# el cierre: cuenta los títulos de antes ("Su primer título" salía aunque ya tuviera varios) y las copas por ganar son las de su continente
rep("nTit=(mios[fid]||[]).length,","nTit=(mios[fid]||[]).length+(S.mm&&+((tm&&tm.info&&tm.info.tit||{})[L.tier===1?'liga':'segunda'])||0),")
rep("!c.efecto&&!mios[c.id]&&(c.p==='INT'","!c.efecto&&!mios[c.id]&&!(S.mm&&tm&&tm.info&&(tm.info.tit||{})[c.tit])&&(c.p==='INT'")
rep("(c.p==='INT'||!tm||c.p===tm.p)).slice(0,Math.max(0,4-","(c.p==='INT'?!tm||!mmCopa(c)||!S.continentes||mmCont(S.continentes,c.id).includes(tm.p):!tm||c.p===tm.p)).slice(0,Math.max(0,4-")
# el color de cada copa, con los nombres nuevos
rep("const CU_COL={","const CU_COL={'eur-1':'var(--cu-a)','eur-2':'var(--cu-n)','eur-3':'var(--cu-v)','sud-1':'var(--cu-o)','sud-2':'var(--cu-a)','nor-1':'var(--cu-a)','nor-2':'var(--cu-n)','cen-1':'var(--cu-n)','car-1':'var(--cu-v)','asi-1':'var(--cu-a)','asi-2':'var(--cu-n)','asi-3':'var(--cu-v)','afr-1':'var(--cu-a)','afr-2':'var(--cu-n)','oce-l':'var(--cu-a)','oce-1':'var(--cu-n)',")
# los escudos de colores: miescudo.js, su estilo, y las tarjetas de partidas y medallas, que guardan los colores sueltos
rep("const eq=id=>S.teams[id]?`<button",open(A+'miescudo.js').read().rstrip()+"\nif(typeof document!=='undefined'&&document.body)escDefs();\nconst eq=id=>S.teams[id]?`<button")
rep("""`<i class="dot${t.sel&&!SEL_RAYAS.has(t.p)?' lis':''}" style="--c1:${a};--c2:${b}"></i>`;};""","""escVa(t)?escDib(escCol(t)):`<i class="dot${t.sel&&!SEL_RAYAS.has(t.p)?' lis':''}" style="--c1:${a};--c2:${b}"></i>`;};""")
rep(".campeon .dot.esc{width:26px;height:26px}",".dot.esm{display:inline-block;background:none!important;box-shadow:none!important;border-radius:0!important;container-type:size}.dot.esm svg{display:block;width:100%;height:100%;overflow:visible}.em-b{fill:#F2F4F8;stroke:#F2F4F8;stroke-width:3px;stroke-linejoin:round;vector-effect:non-scaling-stroke}.esm text{display:none;font:800 19px/1 var(--tit);text-anchor:middle}@container (min-width:40px){.esm text{display:block}}\n.campeon .dot.esc{width:26px;height:26px}")
rep("for(const q of L)top.push({i:q.id,c:colores(q),","for(const q of L)top.push({i:q.id,c:escCol(q),")
rep("top:top.map(t=>{const c=colores(t),","top:top.map(t=>{const c=escCol(t),")
rep("n:T.n,c:colores(T),","n:T.n,c:escCol(T),")
rep("""`<i class="dot" role="img" aria-label="${esc(m.n)}" style=""","""m.c[2]?escSu(m.c,` role="img" aria-label="${esc(m.n)}" style="width:${w}px;height:${Math.round(w*1.15)}px"`):`<i class="dot" role="img" aria-label="${esc(m.n)}" style=""")
rep("""`<i class="dot" style="--c1:${esc(u.c[0])};--c2:${esc(u.c[1])}"></i>`""","escSu(u.c)")
rep("""`<i class="dot" style="--c1:${esc(t.c[0])};--c2:${esc(t.c[1])}"></i>`""","escSu(t.c)")
# la partida que queda detrás de la pantalla de elegir no se guarda: son 4 MB que no sirven, y al volver a abrir se arma otra
rep("  if(!S){S=inicial();armarTemporada();guardarYa();}","  if(!S){S=inicial();armarTemporada();}")
# los clubes al azar de "Crear un torneo": de las listas nuevas, que las de antes traían barrios de verdad ("Racing de Peñarol Viejo")
rep("L=Object.values(LUGARES).flatMap(x=>x.split(','));\n  for(let k=0;k<300;k++){const n=MOLDES_ES[Math.floor(Math.random()*MOLDES_ES.length)].replace('{}',L[Math.floor(Math.random()*L.length)]);","P=['URU','ARG','PAR','CHI','COL','PER'],al=a=>a[Math.floor(Math.random()*a.length)];\n  for(let k=0;k<300;k++){const p=al(P),z=mmZona(p,Math.random),n=al(z.M)[0].replace('{}',al(al(z.L))).replace('@',al(z.W)).replace(/ de El /,' del ');if(n.length>MM_LARGO||mmReal(n))continue;")
open(f,'w').write(s);print('mundo inventado ok',len(s))
