# El creador de paquetes (micreador.js): solo la lógica, sin pantallas. python3 parche_creador.py [index]
# Va después del parche del mundo inventado si está: si el equipo ya guarda camiseta (k) y sigla (s), no lo repite.
import sys,os
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f).read();A=os.path.dirname(os.path.abspath(__file__))+'/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("/* ---------- render y eventos ---------- */\n",open(A+'micreador.js').read().rstrip()+"\n\n/* ---------- render y eventos ---------- */\n")
if 't.k=e.k' not in s:
    rep("if(e.filial)t.filial=String(e.filial);if(e.info","if(e.filial)t.filial=String(e.filial);if(typeof e.k==='string')t.k=e.k;if(typeof e.s==='string')t.s=e.s;if(e.info")
    rep("if(t.filial)e.filial=t.filial;if(t.info)","if(t.filial)e.filial=t.filial;if(t.k)e.k=t.k;if(t.s)e.s=t.s;if(t.info)")
    rep("k=[t.p,t.n,a,b,t.ck||0,t.sel||0].join()","k=[t.p,t.n,a,b,t.ck||0,t.sel||0,t.k||''].join()")
    rep("if(f&&!t.ck){","if(t.k){const[e,c]=t.k.split(':');o={e:KIT_P[e]?e:'l',a,b,c:x(c)};}else if(f&&!t.ck){")
    rep("{const q=li(A[1]),z=li(A.join('')),","{if((S.teams[id]||{}).s&&!ya.has(S.teams[id].s)){ya.add(o[id]=S.teams[id].s);continue;}const q=li(A[1]),z=li(A.join('')),")
# el editor de formatos que ya existe (editorEtapas) sirve también para la liga abierta en el creador, ui.cdpL
rep("L=ui.cr?crSel():P&&P.t==='liga'","L=ui.cdpL?ui.cdpL:ui.cr?crSel():P&&P.t==='liga'",2)
rep("function cambioDeArmado(){if(ui.cr)","function cambioDeArmado(){if(ui.cdpL)return;if(ui.cr)")
open(f,'w').write(s);print('creador ok',len(s))
