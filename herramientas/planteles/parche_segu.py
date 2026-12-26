# Limpia los paquetes y las partidas que vienen de afuera (misegu.js). python3 parche_segu.py [index]
import sys
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("async function cargarPack(obtener){\n",open('/home/claude/scripts/misegu.js').read()+"async function cargarPack(obtener){\n")
rep("  const err=validarPack(pk);\n  if(err.length)return msgPack(","  pk=segLimpia(pk);const err=validarPack(pk);\n  if(err.length)return msgPack(")
rep("  const s=o&&o.formato==='master-futbol-partida'?o.partida:o;","  const s=segLimpia(o&&o.formato==='master-futbol-partida'?o.partida:o);")
rep("  return parsear(await r.text(),'un paquete');","  const tx=await r.text();if(tx.length>SEG_MAX)throw new Error('Ese paquete es demasiado pesado para el juego.');return parsear(tx,'un paquete');")
open(f,'w').write(s);print('seguridad ok')
