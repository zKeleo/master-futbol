# Retiro, vitrina e historial de partidas (mihist.js y .css). Va después de parche_trofeo.py y ANTES de parche_csp.py. python3 parche_hist.py [index]
import sys,os
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f,encoding='utf-8',newline='').read();A=os.path.dirname(os.path.abspath(__file__))+'/';C=os.path.dirname(os.path.abspath(f))+'/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
assert 'function trHtml(' in s and 'function hiFicha(' not in s
rep("/* ---------- render y eventos ---------- */\n",open(A+'mihist.js',encoding='utf-8').read().rstrip()+"\n\n/* ---------- render y eventos ---------- */\n")
i=s.index("</style>",s.index("Master Fútbol, dirección A"));s=s[:i]+open(A+'mihist.css',encoding='utf-8').read().rstrip()+"\n"+s[i:]
# guardar: al cerrar cada temporada, y antes de borrar una partida
rep("  pfRevisa();pfPone();\n}\nconst pfEsc=","  pfRevisa();pfPone();if(S.gid!=='prueba')setTimeout(()=>hiGuarda(),0);\n}\nconst pfEsc=")
rep("No se puede recuperar.`))return;\n  PT.l=","No se puede recuperar, pero queda en tu historial.`))return;\n  await hiAntesBorrar(id);PT.l=")
rep("Object.assign(x,{mc:S.mc?S.mc.club:''","Object.assign(x,{hi:S.hi?S.hi.id:'',mc:S.mc?S.mc.club:''")
rep("if(m){rtDescenso();S.mc=null;","if(m){rtDescenso();S.mc=null;delete S.hi;")
rep("partidas:false,nm:false,modoOk:false,tab:'inicio'});","partidas:false,hd:null,nm:false,modoOk:false,tab:'inicio'});")
rep("  for(const c of s.comps||[]){if(!c||typeof c!=='object')continue;","  if(s.hi&&!(typeof s.hi==='object'&&typeof s.hi.id==='string'&&/^h\\w{4,40}$/.test(s.hi.id)))delete s.hi;if(s.mc&&s.mc.ret&&!(Number.isFinite(s.mc.ret.y)&&Number.isFinite(s.mc.ret.e)))delete s.mc.ret;\n  for(const c of s.comps||[]){if(!c||typeof c!=='object')continue;")
rep("ptAnotar();trPrepara();render();}}catch(e){}ptSana();}","ptAnotar();trPrepara();render();}}catch(e){}ptSana();setTimeout(hiArranca,1500);}")
# retirarse
rep("M.of=null;ui.tab='mjCar';}","M.of=null;ui.tab='mjCar';hiAdios();}")
rep("mjBoton('mjOtra','Nueva carrera')","(ui.tab==='mjCar'?mjBoton('hiAdiosVe','Ver la despedida','','btn'):'')+mjBoton('mjOtra','Nueva carrera')")
# el futbolista: solo en Mi carrera, en la franja de abajo; se saca de las ofertas y del fin de temporada, donde quedaba pegado a "Seguir"
rep("${slCarrera()||`<div class=\"ca-u\">","${hiBtRet()?`<div class=\"ca-r\">${hiBtRet()}</div>`:slCarrera()||`<div class=\"ca-u\">")
rep("!N&&mjEdad()>=34?mjBoton('mjRet',ui.conf==='mjRet'?'Tocá de nuevo para retirarte':'Retirarme','','btn'):''","''")
rep("${f&&F.e<39?mjBoton('mjRet',ui.conf==='mjRet'?'Tocá de nuevo para retirarte':'Retirarme','','btn'):''}","")
rep(":slCarrera()?`${mjDin(M.ct.s)}",":slCarrera()||hiPuede()?`${mjDin(M.ct.s)}")
rep("    case'mjRet':confirmar('mjRet',()=>{mjRetiro();guardarYa();});return false;\n","")
rep("  const b=se.fin?`${ui.tab!=='temporada'?","  const b=m.ret?`<button class=\"btn\" data-act=\"hiAdiosVe\">Ver la despedida</button><button class=\"btn prim\" data-act=\"hiNueva\">Nueva carrera</button>`:se.fin&&hiEdadDT()>=HI_DT?'<button class=\"btn prim\" data-act=\"hiSiRet\">Retirarme</button>':se.fin?`${ui.tab!=='temporada'?")
rep("    case'mcOtra':{const m=S.mc;","    case'mcOtra':{const m=S.mc;if(m.ret||hiEdadDT()>=HI_DT)break;")
rep("    case'mcBuscar':","    case'mcBuscar':if(S.mc.ret||hiEdadDT()>=HI_DT)break;")
rep("    case'nueva':","    case'nueva':if(S.mc&&hiRet())break;")
rep("<div class=\"mc-f\"><span>Te piden</span><b>${m.pide.t}</b></div></section>\n<section class=\"mc-p\"><h2>Tu carrera</h2>","${m.ret?`<div class=\"mc-f\"><span>Retiro</span><b>en ${m.ret.y}, a los ${m.ret.e}</b></div>`:`<div class=\"mc-f\"><span>Te piden</span><b>${m.pide.t}</b></div>`}${m.ret?'':hiBtRet()?`<div class=\"hi-rt\">${hiBtRet()}</div>`:'<p class=\"nota\">Podés retirarte al terminar una temporada.</p>'}</section>\n<section class=\"mc-p\"><h2>Tu carrera</h2>")
rep("<span>Contrato</span><b>hasta fin de ${m.hasta}</b></div><div class=\"mc-f\"><span>Este año</span>","<span>Contrato</span><b>${m.ret?'terminado':`hasta fin de ${m.hasta}`}</b></div><div class=\"mc-f\"><span>Este año</span>")
# la vitrina
rep("['copas','Copas'],['mjCar','Mi carrera']];","['copas','Copas'],['mjCar','Mi carrera'],['mjVit','Vitrina']];")
rep("/^(mcSem|mjYo|mjEq|mjCar)$/","/^(mcSem|mjYo|mjEq|mjCar|mjVit)$/")
rep("mjCar:vMjCar,mcMerc:","mjCar:vMjCar,mjVit:vVitrina,mcMerc:")
rep("['car','Mi carrera']];","['car','Mi carrera'],['vit','Vitrina']];")
rep("ui.ecV==='car'?vMcCarrera():","ui.ecV==='car'?vMcCarrera():ui.ecV==='vit'?vVitrina():")
# las pantallas enteras. El técnico retirado ya no tiene semana: va a su carrera
rep("  if(ui.pvf&&!S.mc)ui.pvf=null;","  if(ui.tab==='mcSem'&&S.mc&&!S.mj&&S.mc.ret){ui.tab='mcClub';ui.ecV='car';}\n  if(ui.pvf&&!S.mc)ui.pvf=null;")
rep("ini=ui.tab==='inicio'||tiPant()||","ini=ui.tab==='inicio'||!!ui.hd||tiPant()||")
rep("ponVista(tiPant()?vTi():","ponVista(tiPant()?vTi():ui.hd?vHi():");rep("  acomodarFilas(filas0);\n","  acomodarFilas(filas0);hiTras();\n")
rep("  if(/^pkT[A-Z]/.test(a)){","  if(/^hi[A-Z]/.test(a)){hiAct(a,v);return;}\n  if(/^pkT[A-Z]/.test(a)){")
rep("</button><h1>Mis partidas</h1></div>","</button><h1>Mis partidas</h1><button class=\"btn hi-bh\" data-act=\"hiAbre\">Mi historial</button></div>")
rep("pfMarco(pfCab('Mi perfil'),","pfMarco(pfCab('Mi perfil').replace('</h1>','</h1><button class=\"btn hi-bh\" data-act=\"hiAbre\">Mi historial</button>'),")
open(f,'w',encoding='utf-8',newline='').write(s)
w=C+'sw.js'
if os.path.exists(w):
    q=open(w,encoding='utf-8',newline='').read()
    if 'per/tunel.webp' not in q:assert q.count("'per/banderas.webp'")==1;open(w,'w',encoding='utf-8',newline='').write(q.replace("'per/banderas.webp'","'per/tunel.webp', 'per/adios0.webp', 'per/adios1.webp', 'per/adios2.webp', 'per/banderas.webp'"))
print('historial ok,',len(s))
