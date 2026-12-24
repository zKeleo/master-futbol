# Mi jugador: eliminatorias, copa del continente, Mundial y prensa (miban.js, mimundial.js, miprensa.js, mimundial.css). Después de parche_pib.py.
R='/home/claude/scripts/';F='/home/claude/master-futbol/index.html';s=open(F).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
i=s.index("/* ---------- Mi jugador: la selección ----------");s=s[:i]+''.join(open(R+f).read()+'\n' for f in('miban.js','mimundial.js','miprensa.js'))+s[i:]
rep("mjConv:S.mj.sl&&vMjConv}","mjConv:S.mj.sl&&vMjConv,mjTor:S.mj.ci&&(S.mj.sl&&S.mj.sl.c&&S.mj.sl.k!=='am'||S.mj.ver||ui.torV)&&vMjTor,mjPre:S.mj.pre&&vMjPre}")
rep("/^(temporada|mcOf|mjLes|mjConv|armado|equipos)$/","/^(temporada|mcOf|mjLes|mjConv|mjTor|mjPre|armado|equipos)$/")
rep("if(S.mj.sl){ui.rev=null;ui.tab='mjConv';return true;}","if(S.mj.sl){ui.rev=null;ui.tab='mjConv';return true;}if(S.mj.ver){ui.rev=null;ui.torV=0;ui.tab='mjTor';return true;}")
rep("M.sl?mjBoton('jugar','Te convocaron'):","M.sl?mjBoton('jugar','Te convocaron'):M.ver?mjBoton('jugar',M.ver==='mu'?'Ver el Mundial':'Ver la copa'):")
rep("case'mjIrS':if(M.sl){slAbre();guardarYa();scrollTo(0,0);}return true;","""case'mjIrS':if(M.sl){slIr();guardarYa();scrollTo(0,0);}return true;
    case'mjTorS':if(M.sl&&M.sl.c)slSale();ui.tab='mcSem';guardarYa();scrollTo(0,0);return true;
    case'mjTorC':M.ver=null;ui.tab='mcSem';guardar();return true;
    case'mjTorL':ui.torL=v;return true;
    case'mjTorV':ciDe();ui.torV=ui.tab;ui.torL=null;ui.tab='mjTor';scrollTo(0,0);return true;
    case'mjTorA':ui.tab=typeof ui.torV==='string'&&ui.torV!=='mjTor'?ui.torV:'mjCar';ui.torV=null;return true;
    case'mjPreR':prResponde(+v);guardar();return true;
    case'mjPreS':M.pre=null;ui.tab=ui.preV||'mcSem';ui.preV=null;guardar();return true;""")
rep("mjSigue|mjIrS|mcSigue","mjSigue|mjIrS|mjTorS|mjTorC|mjPreS|mcSigue")
rep("&&!M.sl&&!mcProx().length)jugarFecha();","&&!M.sl&&!M.ver&&!mcProx().length)jugarFecha();")
# el partido de la selección: el cartel, y cómo quedó la llave
rep("const n=p.c==='sel'?'Amistoso':","const n=p.c==='sel'?slTit():")
rep("function pvCopa(p){ // cómo quedó la llave\n","const slTit=()=>{const s=S.mj&&S.mj.sl,x=s&&(s.ps[s.i]||s.ps[s.ps.length-1]);return!s||!s.k||s.k==='am'?'Amistoso':s.k==='el'?'Eliminatorias':s.k==='rep'?'Repechaje':ui.pvf&&ui.pvf.sx?/grupo/.test(ui.pvf.sx.d)?'Grupos':ui.pvf.sx.d:/grupo/.test(x.d)?'Grupos':x.d;};\nfunction pvCopa(p){ // cómo quedó la llave\n  if(p.c==='sel'){const x=p.sx||{},q=x.pen;return x.camp?`¡Campeones!${q?` ${q[0]} a ${q[1]} en los penales.`:''}`:q?`${q[0]>q[1]?'Pasaron':'Quedaron afuera'}, ${q[0]} a ${q[1]} en los penales.`:'';}\n")
rep("tt=his.reduce((x,h)=>x+(h.camp?1:0)+h.cop.length,0);","tt=his.reduce((x,h)=>x+(h.camp?1:0)+h.cop.length,((M.se||{}).tit||[]).length);")
# en Copas, la puerta a las eliminatorias
rep("copas:vCopas,","copas:()=>ciAviso()+vCopas(),")
# la prensa, después de ver los resultados
rep("  if(slEn())return slSigue();\n  ui.pvf=null;","  if(slEn())return slSigue();\n  ui.prP=ui.pvf;ui.pvf=null;")
i=s.index("function mjTrasPartido(){");j=s.index("\n",i);s=s[:j-1]+"else if(S.mj&&!S.mj.sl&&prMira(ui.prP)){ui.preV=ui.tab;ui.tab='mjPre';}ui.prP=null;}"+s[j:]
i=s.index("</style>");s=s[:i]+open(R+'mimundial.css').read()+s[i:]
open(F,'w').write(s);print('mundial ok')
