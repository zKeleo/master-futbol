# Los personajes nuevos (mifig.js y per/*.webp). Va después de parche_mjug.py y antes de parche_version.py
import json,os,shutil,glob
G='/home/claude/master-futbol/';f=G+'index.html';s=open(f).read();R='/home/claude/scripts/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
js=open(R+'mifig_let.js').read()+open(R+'mifig.js').read().replace('/*TRAZOS*/','const FIG_T='+json.dumps(json.load(open('/home/claude/per/trazos.json')),separators=(',',':'))+';')
os.makedirs(G+'per',exist_ok=True)
for a in glob.glob('/home/claude/per/out/*.webp'):shutil.copy(a,G+'per/')
# el dibujo viejo se saca
a=s.index("const mjPelo=(c,cor)=>({");b=s.index("const MJ_TABS=[");s=s[:a]+js+s[b:]
a=s.index("function dtSvg(i,buzo=");b=s.index("const MCI=d=>ICO(d,22)",a)
if a<s.index("/* ---------- los personajes ----------"):s=s[:a]+s[b:]
rep("N.c=(N.c+(+v)+MJ_CARAS.length)%MJ_CARAS.length","N.c=(N.c+(+v)+FIG_N)%FIG_N");rep("D.c=(D.c+(+v)+DTS.length)%DTS.length","D.c=(D.c+(+v)+FIG_DT)%FIG_DT")
rep("S.mj={n:N.n.trim(),","S.mj={cv:1,n:N.n.trim(),");rep("  S.mc={dt,club:t,","  dt.cv=1;S.mc={dt,club:t,")
# las partidas empezadas pasan a la cara nueva más parecida, una sola vez
rep("function normalizar(s){","function normalizar(s){\n  if(s.mj&&!s.mj.cv){s.mj.c=FIG_VIEJA[(s.mj.c||0)%8];s.mj.cv=1;}for(const m of[s.mc,s.mj&&s.mj.sl&&s.mj.sl.c&&s.mj.sl.c.mc])if(m&&m.dt&&!m.dt.cv){m.dt.c=FIG_DTV[(m.dt.c||0)%8];m.dt.cv=1;}")
i=s.index("</style>");s=s[:i]+".mjf,.esc-f{display:block;width:100%;height:100%}\n"+s[i:]
open(f,'w').write(s);print('personajes ok')
