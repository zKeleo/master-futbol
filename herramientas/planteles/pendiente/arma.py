# Copia de prueba: la v67 + el motor del creador + las pantallas
import subprocess
I='/home/claude/r68/index.html';s=open('/home/claude/master-futbol/index.html').read();D='/home/claude/scripts/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("function vBienvenida(){",open(D+'mipaqui.js').read()+"function vBienvenida(){")
rep("  if(ui.cr)return vCrear();","  if(ui.pk)return vPk();\n  if(ui.cr)return vCrear();")
rep("  if(/^rn[A-Z]/.test(a)){rnAct","  if(/^pk[A-Z]/.test(a)){pkAct(a,v,id);render();return;}\n  if(/^rn[A-Z]/.test(a)){rnAct")
rep("/* contratos y cláusulas */",open(D+'mipaqui.css').read()+"/* contratos y cláusulas */")
open(I,'w').write(s)
subprocess.run(['python3',D+'parche_creador.py',I],check=True)
