# la copia de prueba del juego con el mundo inventado conectado: lo mismo que haria un parche_mimundo.py
import re
s=open('/home/claude/master-futbol/index.html').read();R='/home/claude/mundo-inventado/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
rep("// el paquete con el que arranca una partida nueva",open(R+'mimundo.js').read()+"\n// el paquete con el que arranca una partida nueva")
# el equipo guarda su camiseta y su sigla, y el paquete exportado también
rep("if(e.filial)t.filial=String(e.filial);if(e.info","if(e.filial)t.filial=String(e.filial);if(typeof e.k==='string')t.k=e.k;if(typeof e.s==='string')t.s=e.s;if(e.info")
rep("if(t.filial)e.filial=t.filial;if(t.info)","if(t.filial)e.filial=t.filial;if(t.k)e.k=t.k;if(t.s)e.s=t.s;if(t.info)")
rep("k=[t.p,t.n,a,b,t.ck||0,t.sel||0].join()","k=[t.p,t.n,a,b,t.ck||0,t.sel||0,t.k||''].join()")
rep("if(f&&!t.ck){","if(t.k){const[e,c]=t.k.split(':');o={e:KIT_P[e]?e:'l',a,b,c:x(c)};}else if(f&&!t.ck){")
rep("{const q=li(A[1]),z=li(A.join('')),","{if((S.teams[id]||{}).s&&!ya.has(S.teams[id].s)){ya.add(o[id]=S.teams[id].s);continue;}const q=li(A[1]),z=li(A.join('')),")
# jugadores: los países que faltaban y ningún futbolista de verdad
rep("function nombreNuevo(p,r=Math.random){const br=p==='BRA',e=p==='ESP'?NOM_ESP:NOM_PAIS[p],N=e?e[0]:br?NOM_PT:NOM_ES,A=e?e[1]:br?APE_PT:APE_ES;return N[Math.floor(r()*N.length)]+' '+A[Math.floor(r()*A.length)];}",
"function nombreNuevo(p,r=Math.random){let e=p==='ESP'?NOM_ESP:NOM_PAIS[p]||mmListas(p);if(typeof e==='string')e=e==='ESP'?NOM_ESP:NOM_PAIS[e];const br=p==='BRA';return mmNombre(e?e[0]:br?NOM_PT:NOM_ES,e?e[1]:br?APE_PT:APE_ES,r);}")
# el color de cada copa, con los nombres nuevos
rep("const CU_COL={","const CU_COL={'eur-1':'var(--cu-a)','eur-2':'var(--cu-n)','eur-3':'var(--cu-v)','sud-1':'var(--cu-o)','sud-2':'var(--cu-a)','nor-1':'var(--cu-a)','nor-2':'var(--cu-n)','cen-1':'var(--cu-n)','car-1':'var(--cu-v)','asi-1':'var(--cu-a)','asi-2':'var(--cu-n)','asi-3':'var(--cu-v)','afr-1':'var(--cu-a)','afr-2':'var(--cu-n)','oce-l':'var(--cu-a)','oce-1':'var(--cu-n)',")
rep('let grande=false;','window.__t=c=>eval(c);let grande=false;')
open(R+'juego/index.html','w').write(s);print(len(s))
