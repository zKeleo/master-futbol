# El mercado de Mi club, segunda vuelta (mimerc2.js y mimerc2.css): división, quién quiere venir, ofrecer cualquier monto. Y "Solo el resultado"
# muestra la pantalla del final. Va justo antes de parche_version.py. No toca la simulación ni lo que hacen los otros clubes.
R='/home/claude/scripts/';F='/home/claude/master-futbol/index.html';s=open(F).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def saca(a,fin): # borra lo viejo que mimerc2.js trae de nuevo
    global s
    assert s.count(a)==1,(s.count(a),a);i=s.index(a);s=s[:i]+s[s.index(fin,i)+len(fin):]
# 1. "Solo el resultado": el partido se resuelve entero y aparece la misma pantalla que al terminar de verlo; Seguir hace el resto
rep("    case'pvYa':pvSolo(p);pvCierra();pvSigue();guardar();return true;\n    case'pvFin':","    case'pvYa':case'pvFin':")
# 2. el mercado
for f in('mrcInfo(t,j)','mrcMandar(pagar)','mrcMonto(m)','mrcBusca()','vMercado()','vMrcOferta()'): saca('function '+f+'{','\n}\n')if f!='mrcMonto(m)'else saca('function '+f+'{','disabled=q<0;}\n')
saca('function mrcAbrir(t,k){','\n');saca('function mrcPaso(d){','\n');saca('const mrcQ=()=>','\n')
i=s.index("/* --- responder --- */\nconst mrcSem");s=s[:i]+open(R+'mimerc2.js').read()+s[i:]
rep("if(!l.length)return`<div class=\"mrc-nada\"><p>${q.q?`No aparece nadie con “${esc(q.q)}”`:'No hay jugadores así'}${q.al?' que valga lo que tenés para fichar':''}.</p>","if(!l.length)return`<div class=\"mrc-nada${mrcDos()?' mrc-l':''}\"><p>${q.q?`No aparece nadie con “${esc(q.q)}”`:'No hay jugadores así'}${q.vi?' que quiera venir':''}${q.al?(q.vi?' y':' que')+' valga lo que tenés para fichar':''}.</p>")
rep("'Sacar los filtros'}</button></div>`;","'Sacar los filtros'}</button></div>${q.mas&&mrcDos()?mrcPanel():''}`;")
rep("</div>${mrcFicha(l.slice(0,40))}`;}","</div>${q.mas?mrcPanel():mrcFicha(l.slice(0,40))}`;}")
rep("return`<div class=\"mf enc\"><span></span><span>${V.ab?V.tx:'Jugador'}","return`${q.mas?mrcPanel():''}<div class=\"mf enc\"><span></span><span>${V.ab?V.tx:'Jugador'}")
rep("${camiseta(t,j[1]||'',j[2]==='P',82)}<div><b>","${camiseta(t,j[1]||'',j[2]==='P',82)}<div><b${j[0].length>15?' class=\"l\"':''}>")
rep("<dt>Vale</dt><dd>${plata(v)}</dd></div></dl><button","<dt>Vale</dt><dd>${plata(v)}</dd></div></dl>${mrcVend(t,j)}<button")
rep("    case'mrcSel':ui.mrcS={t:id,k:v};return true;","    case'mrcSel':ui.mrcS={t:id,k:v};q.mas=false;return true;")
rep("    case'mrcAl':q.al=!q.al;return true;\n    case'mrcMas':q.mas=!q.mas;return true;\n","    case'mrcMas':case'mrcMia':case'mrcVi':return!mrcAct2(a);\n")
i=s.index("    case'mrcTodos':Object.assign(q,");j=s.index("\n",i);s=s[:i]+"    case'mrcTodos':return!mrcAct2(a);"+s[j:]
rep("mrcMonto(e.target.value/1000*mrcInfo(ui.mrcO.t,j).max);","mrcMonto(mrcRegla(mrcInfo(ui.mrcO.t,j)).m(e.target.value/1000));")
rep("    case'mrcF':mrcQ()[el.dataset.f]=v;break;","    case'mrcF':mrcFiltra(el.dataset.f,v);return;")
rep("    case'mrcPaso':mrcPaso(+v);return false;","    case'mrcPaso':if(mrcMf)mrcMf=0;else mrcPaso(+v);return false;")
i=s.index("</style>");s=s[:i]+open(R+'mimerc2.css').read()+s[i:]
open(F,'w').write(s);print('mercado, segunda vuelta ok')
