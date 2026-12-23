# Mi jugador: la selección (misel_col.js, misel.js y misel.css). Se corre después de parche_mjug.py.
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
R='/home/claude/scripts/'
i=s.index("/* ---------- el mercado de Mi club ----------");s=s[:i]+open(R+'misel_col.js').read().rstrip()+'\n'+open(R+'misel.js').read()+s[i:]
# cada fecha: si quedó una convocatoria sin jugar, se resuelve; si toca doble fecha, el técnico mira
rep("function mjFecha(){","function mjFecha(){if(S.mj.sl)slSimula();mjFecha0();slConv();}\nfunction mjFecha0(){")
# las pantallas
rep("mjLes:S.mj.le&&vMjLes}","mjLes:S.mj.le&&vMjLes,mjConv:S.mj.sl&&vMjConv}")
rep("/^(temporada|mcOf|mjLes|armado|equipos)$/","/^(temporada|mcOf|mjLes|mjConv|armado|equipos)$/")
rep("if(ui.pvf&&!S.mc)ui.pvf=null;const pv=","if(ui.pvf&&!S.mc)ui.pvf=null;slMira();const pv=")
rep("M.le?mjBoton('jugar','Ver la lesión')","M.sl?mjBoton('jugar','Te convocaron'):M.le?mjBoton('jugar','Ver la lesión')")
rep("  if(S.mj.ret||S.se.fin)return true;if(S.mj.le)","  if(S.mj.ret||S.se.fin)return true;if(S.mj.sl){ui.rev=null;ui.tab='mjConv';return true;}if(S.mj.le)")
rep("case'mjHasta':while(!S.se.fin&&!mcProx().length)jugarFecha();","case'mjIrS':if(M.sl){slAbre();guardarYa();scrollTo(0,0);}return true;\n    case'mjHasta':while(!S.se.fin&&!M.sl&&!mcProx().length)jugarFecha();")
rep("mjSigue|mcSigue","mjSigue|mjIrS|mcSigue")
# el partido: no es una fecha del campeonato
rep("function pvCierra(){\n","function pvCierra(){\n  if(slEn())return slCierra();\n")
rep("  ui.pvf=null;despuesDeJugar();if(!ui.rev)return;","  if(slEn())return slSigue();\n  ui.pvf=null;despuesDeJugar();if(!ui.rev)return;")
rep("const n=S.se.ligas[p.c]?'Fecha '+p.f:pvComN(p.c)","const n=p.c==='sel'?'Amistoso':S.se.ligas[p.c]?'Fecha '+p.f:pvComN(p.c)")
rep("<text x=\"${t?118:135}\"","<text x=\"${t&&!t.sel?118:135}\"")
# la camiseta de una selección: mangas del mismo color y el detalle en el cuello
rep("`<path d=\"M5 12L11 26 16 23V6z M55 12L49 26 44 23V6z\" fill=\"${c2}\"/>`","t.sel?`<path d=\"M17 6C20 10.5 24.5 12.5 30 12.5S40 10.5 43 6L40 4.500C38 8 34.5 9.500 30 9.500S22 8 20 4.500Z M6 22L16 18V24H6z M54 22L44 18V24H54z\" fill=\"${c2}\"/>`:`<path d=\"M5 12L11 26 16 23V6z M55 12L49 26 44 23V6z\" fill=\"${c2}\"/>`")
rep('<path d="${mi}" fill="${fr?a:b}"/><path d="${md}" fill="${fr?a:b}"/>','<path d="${mi}" fill="${fr||t&&t.sel?a:b}"/><path d="${md}" fill="${fr||t&&t.sel?a:b}"/>')
rep('fill="${!t&&col?col[2]:fr?b:a}"','fill="${!t&&col?col[2]:fr||t&&t.sel?b:a}"')
rep("`<i class=\"dot\" style=\"--c1:${a};--c2:${b}\"></i>`;};","`<i class=\"dot${t.sel&&!SEL_RAYAS.has(t.p)?' lis':''}\" style=\"--c1:${a};--c2:${b}\"></i>`;};")
# la carrera
rep("<small>${M.ret?`Te retiraste a los ${M.ret.e}`:`${mjEdad()} años, ${N} ${mjPl(N,'temporada','temporadas')}`}</small>","<small>${M.ret?`Te retiraste a los ${M.ret.e}`:slCarrera()?`${mjDin(M.ct.s)}<span class=\"ca-pm\"> por mes</span>, hasta ${M.ct.h}`:`${mjEdad()} años, ${N} ${mjPl(N,'temporada','temporadas')}`}</small>")
a=s.index('<div class="ca-u">${M.ret?`');b=s.index("</div></section></div>`;",a);s=s[:a]+"${slCarrera()||`"+s[a:b]+"</div>`}"+s[b+6:]
i=s.index("</style>");s=s[:i]+open(R+'misel.css').read().replace('overflow:hidden auto','overflow:var(--ox,hidden) auto')+s[i:]
open(f,'w').write(s);print('seleccion ok')
