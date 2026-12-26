# Renovar a los tuyos y que otros paguen sus cláusulas (mirenueva.js). Va después de parche_sueldos.py. python3 parche_renueva.py [index]
import sys
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("/* ---------- la economía de Mi club ----------",open('/home/claude/scripts/mirenueva.js').read()+"/* ---------- la economía de Mi club ----------")
rep("function nuevaTemporada(){S.year++;","function nuevaTemporada(){rnCierre();S.year++;")
rep("mrcFecha();ecFecha();bqFecha();rtFecha();}","mrcFecha();ecFecha();bqFecha();rnFecha();rtFecha();}")
# el que ya arregló con otro o tiene la cláusula puesta no recibe más ofertas
rep("||M.of.some(o=>o.k===k)||mrcQuedan(M.club,j))return null;","||M.of.some(o=>o.k===k)||M.rn&&(M.rn.sa[k]||M.rn.cp&&M.rn.cp.k===k)||mrcQuedan(M.club,j))return null;")
# partidas empezadas antes: ese año no se le termina el contrato a nadie
rep("  s.config.ritmo=s.config.ritmo||'auto';","  if(s.mc&&!s.mj&&!s.mc.rn)s.mc.rn={no:{},dj:{},sa:{},g:s.year};\n  s.config.ritmo=s.config.ritmo||'auto';")
rep("(M.sl=M.sl||{})[k]=[Math.round(ve*100)/100,S.year+3+(O.r.lib?1:0)];","(M.sl=M.sl||{})[k]=[Math.round(ve*100)/100,S.year+3+(O.r.lib?1:0),rnMonto(j,1)];")
open(f,'w').write(s);print('renueva ok')
