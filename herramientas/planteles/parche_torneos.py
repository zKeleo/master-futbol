# La pestaña Torneos del creador, completa (mitorneos.js y .css). Va después de parche_audita.py, y de parche_mas.py si está. python3 parche_torneos.py [index]
import sys,os
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f,encoding='utf-8').read();D=os.path.dirname(os.path.abspath(__file__))+'/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
assert 'function vPkT()' not in s,'este parche ya está puesto'
# afuera la pantalla de antes
i=s.index("function vPkTorneos(){");j=s.index("\n}\n",i)+3;s=s[:i]+s[j:]
rep("function vBienvenida(){",open(D+'mitorneos.js',encoding='utf-8').read()+"function vBienvenida(){")
rep("/* contratos y cláusulas */",open(D+'mitorneos.css',encoding='utf-8').read()+"/* contratos y cláusulas */")
rep("torneos:vPkTorneos,","torneos:vPkT,")
rep(",club:vPkClub}",",club:vPkClub,torneo:vPkTorneo}")
rep("  if(/^pk[A-Z]/.test(a)){pkAct(","  if(/^pkT[A-Z]/.test(a)){pkTAct(a,v);render();pkTTras();return;}\n  if(/^pk[A-Z]/.test(a)){pkAct(")
# desde Datos, lo que hay que arreglar lleva a su solapa
rep("K.paisT=c.p;K.tor=c.id;}","K.paisT=c.p;K.tor=c.id;pkTIr(z);}")
rep("  await cdpDeA([...P.E.values()],t=>{\n","  pkTRevisa(di);\n  await cdpDeA([...P.E.values()],t=>{\n")
# --- arreglos del motor ---
# "Empiezan de cero" en una tabla partida se perdía al importar el paquete
rep("if(paqDe(e.arrastra,['mitad','todo']))r.arrastra=e.arrastra;","if(paqDe(e.arrastra,['mitad','todo','nada']))r.arrastra=e.arrastra;")
# con descenso por promedio, el repechaje tomaba el puesto de la tabla: podía jugarlo uno que ya había bajado y la liga cambiaba de tamaño. Ahora toma a los que siguen en el orden del descenso
rep("else o=ordenTabla(f.liga,modo);\n","else o=modo==='actual'&&c.efecto&&c.efecto.arriba===f.liga&&S.se.ligas[f.liga]&&/^(promedio|mixto)$/.test((comp(f.liga)||{}).descenso)?ordenDescenso(f.liga):ordenTabla(f.liga,modo);\n")
open(f,'w',encoding='utf-8').write(s);print('torneos ok',len(s))
