# Renovar a los tuyos y que otros paguen sus cláusulas (mirenueva.js). Va después de parche_sueldos.py. python3 parche_renueva.py [index]
import sys
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("/* ---------- la economía de Mi club ----------",open('/home/claude/scripts/mirenueva.js').read()+open('/home/claude/scripts/mirenueva_ui.js').read()+"/* ---------- la economía de Mi club ----------")
rep("function nuevaTemporada(){S.year++;","function nuevaTemporada(){rnCierre();S.year++;")
rep("mrcFecha();ecFecha();bqFecha();rtFecha();}","mrcFecha();ecFecha();bqFecha();rnFecha();rtFecha();}")
# el que ya arregló con otro o tiene la cláusula puesta no recibe más ofertas
rep("||M.of.some(o=>o.k===k)||mrcQuedan(M.club,j))return null;","||M.of.some(o=>o.k===k)||M.rn&&(M.rn.sa[k]||M.rn.cp&&M.rn.cp.k===k)||mrcQuedan(M.club,j))return null;")
# partidas empezadas antes: ese año no se le termina el contrato a nadie
rep("  s.config.ritmo=s.config.ritmo||'auto';","  if(s.mc&&!s.mj&&!s.mc.rn)s.mc.rn={no:{},dj:{},sa:{},g:s.year};\n  s.config.ritmo=s.config.ritmo||'auto';")
rep("(M.sl=M.sl||{})[k]=[Math.round(ve*100)/100,S.year+3+(O.r.lib?1:0)];","(M.sl=M.sl||{})[k]=[Math.round(ve*100)/100,S.year+3+(O.r.lib?1:0),rnMonto(j,1)];")
rep("/* en la ficha: si vendría y por qué */",open('/home/claude/scripts/mirenueva.css').read()+"/* en la ficha: si vendría y por qué */")
# la charla usa la barra y los botones de los sueldos
rep("function suDice(O,j){","function suDice(O,j){if(O.rn)return rnDice(O,j);")
rep("const suPie=(O,j)=>{","const suPie=(O,j)=>{if(O.rn)return rnPie(O,j);") if s.count("const suPie=(O,j)=>{") else rep("function suPie(O,j){","function suPie(O,j){if(O.rn)return rnPie(O,j);")
rep("function suCierra(){\n","function suCierra(){\n  if(ui.mrcO&&ui.mrcO.rn)return rnCierra();\n")
rep("function vMrcOferta(){\n","function vMrcOferta(){\n  if(ui.mrcO.rn)return vRnHabla();\n")
# dónde se abre: Contratos al lado de Vender, La semana y la noticia de la cláusula
rep("if(ui.mrcV)return vMrcVender();","if(ui.mrcV==='rn')return vRn();if(ui.mrcV)return vMrcVender();")
rep("function mrcTop(h){","function mrcTop(h){if(rnMira())return h.replace(/<div class=\"acciones\">[\\s\\S]*?<\\/div>/,ui.rnR?'':'<div class=\"acciones\"><button class=\"btn\" data-act=\"rnNoV\">Volver</button></div>');")
rep("`<div class=\"acciones\"><button class=\"btn\" data-act=\"${m&&!ui.mrcO&&!ui.mrcV?'mrcVender'","`<div class=\"acciones\">${m&&!ui.mrcO&&!ui.mrcV?`<button class=\"btn\" data-act=\"rnVer\">Contratos${(n=>n?` <b class=\"rn-n\">${n}</b>`:'')(rnCuantos())}</button>`:''}<button class=\"btn\" data-act=\"${m&&!ui.mrcO&&!ui.mrcV?'mrcVender'")
rep("const mrcSem=()=>{","const mrcSem=()=>{if(rnMira())return vRnCp();")
rep("f.unshift(...rtFila(),...ecAvisos());","f.unshift(...rtFila(),...rnFilas(),...ecAvisos());")
rep("  if(/^ct[A-Z]/.test(a)){","  if(/^rn[A-Z]/.test(a)){rnAct(a,v);render();return;}\n  if(/^ct[A-Z]/.test(a)){")
rep("if(b){ui.mrcO=ui.mrcR=null;","if(b){ui.mrcO=ui.mrcR=ui.rnR=null;")
open(f,'w').write(s);print('renueva ok')
