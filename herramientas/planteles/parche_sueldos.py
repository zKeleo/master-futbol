# Los sueldos de cada uno (misueldos.js): después de arreglar con el club se habla con el jugador, y el que queda libre pide la plata para él
import sys
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# las cuentas: los jugadores por un lado y el personal por otro
rep("  return{socios,tele,spon,\n    sueldos:-Math.max(","  const su=Math.max(")
rep("e.nh*ecVan(e)*ecEntrada(e))),mant:-I*(.115+.03*ca+.008*obra)};","e.nh*ecVan(e)*ecEntrada(e))),base=su*SU_P,r={socios,tele,spon,sueldos:-(base*suVeces()+suPrimas()),personal:-su*(1-SU_P),mant:-I*(.115+.03*ca+.008*obra)};\n  Object.defineProperty(r,'base',{value:base});return r;")
rep("sueldos:'Sueldos',mant:","sueldos:'Jugadores',personal:'Personal del club',mant:")
rep("['sueldos','mant','viajes']]","['sueldos','personal','mant','viajes']]")
rep("FP_PARTE=.78; // de los sueldos del club, la parte de los jugadores y el técnico","FP_PARTE=1.2; // los sueldos de los jugadores, y un poco más por el técnico y los agentes")
rep("function fpCuenta(mas=0,suma=0){","function fpCuenta(mas=0,suma=0,sue=0){")
rep("su=-A.sueldos*FP_PARTE*Math.pow((q+suma)/q,.75),en=","su=(-A.sueldos*Math.pow((q+suma)/q,.75)+sue)*FP_PARTE,en=")
rep("  let e=ec();const t=S.mc.club,l=mcLiga();","  let e=ec();const t=S.mc.club,l=mcLiga();suLimpia();")
# el mercado
rep("/* --- qué dice el club y qué dice el jugador --- */",open('/home/claude/scripts/misueldos.js').read()+"/* --- qué dice el club y qué dice el jugador --- */")
rep("q=m=>mrcQuiere(t,j,c,m/v),","q=()=>mrcQuiere(t,j,c),")
i=s.index("    if(Math.random()<Q.p){O.r={t:'si',de:O.t,j:j.slice()");k=s.index("  else if(x>0&&z<.88){it.pide=",i)
s=s[:i]+"    if(Q.p){it.n--;it.pide=m;suAbre(O,j,m);guardar();return;} // si te vas sin cerrar, el club mantiene el precio\n    it.n=3;it.x=1;O.r={t:'nj',tx:mrcMin(Q.con[0]||'Prefiere quedarse')};}\n"+s[k:]
rep("function mrcMonto(m){\n","function mrcMonto(m){\n  if(suEs())return suMonto(m);\n")
rep("function mrcPaso(d){const O=ui.mrcO;","function mrcPaso(d){const O=ui.mrcO;if(suEs())return suMonto(O.s+d*mrcPasoDe(d<0?O.s-1:O.s));")
rep("function mrcRegla(I){\n","function mrcRegla(I){\n  if(suEs())return suR(ui.mrcO);\n")
rep("  if(R&&R.t==='lib')return caja(","  if(R&&R.t==='habla')return suVista(O,j,L,nu);\n  if(R&&R.t==='lib')return caja(")
rep("if(/^ct[A-Z]/.test(a)){","if(a==='suCierra'){scrollTo(0,0);suCierra();render();return;}\n  if(/^ct[A-Z]/.test(a)){")
rep("Lo compraste en ${plata(O.m)}. Te quedan ${plata(M.plata)} para fichar.","Lo compraste en ${ctPl(O.m)} y va a cobrar ${ctPl(O.s)} por año. Te quedan ${ctPl(Math.max(0,M.plata))} para fichar.")
# el que queda libre
rep("const ctPrima=v=>mrcRed(v*.3);","const ctPrima=v=>mrcRed(v*.75/SU_CU); // cada cuota")
i=s.index("  const Q=mrcQuiere(O.t,j,mrcCtx(),1.6);O.nu=1;");k=s.index("  guardar();\n}\n// al empezar la temporada, antes del mercado",i)
s=s[:i]+"  suAbre(O,j,m,1);\n"+s[k:]
rep("Puede firmar ahora y llegar gratis la próxima temporada. Pide una prima de ${ctPl(m)}${f>0?`, y te faltan ${ctPl(f)}`:''}. ${mrcVa(q.p)}.`","Puede firmar ahora y llegar la próxima temporada. Al club no le pagás nada, pero la plata la pide él: una prima de ${ctPl(m*SU_CU)}, en ${SU_CU} cuotas de ${ctPl(m)}, y el sueldo. ${f>0?`Para la primera te faltan ${ctPl(f)}.`:mrcVa(q.p)+'.'}`")
rep(">Firmar con él</button>",">Hablar con él</button>");rep("mrcQuiere(O.t,j,mrcCtx(),1.6);\n    return caja(","mrcQuiere(O.t,j,mrcCtx());\n    return caja(")
rep("`Llegaron gratis ${li.length} jugadores`:`Llegó gratis ${esc(li[0].split('|')[0])}`","`Llegaron ${li.length} jugadores libres`:`Llegó ${esc(li[0].split('|')[0])}`")
rep("Llega gratis cuando empiece la próxima temporada. Te quedan ","Llega cuando empiece la próxima temporada y va a cobrar ${ctPl(O.s)} por año, más ${ctPl(O.m)} de prima. Te quedan ")
rep("/* en la ficha: si vendría y por qué */",".su-p{margin:0;font-size:14.5px;line-height:1.3;color:var(--texto2)}.su-p b{color:var(--texto)}.m2-rs.su-r{grid-template-columns:1fr}@media(min-width:1000px) and (min-height:600px){.su-p{font-size:16px;margin-bottom:14px}}@media(max-height:480px){.su-o .mrc-m button{height:44px}.su-o .mrc-cifra{font-size:38px}.su-o .m2-g{height:40px;margin-top:-3px}.su-o .m2-g>div{inset:14px 12px}.su-o .m2-g u{top:4px}.su-o .m2-rs{margin-bottom:6px}}\n/* en la ficha: si vendría y por qué */")
rep("ya=m?ui.mrcO&&ui.mrcO.r:r.r;","ya=m?ui.mrcO&&ui.mrcO.r&&!suEs():r.r;")
open(f,'w').write(s);print('sueldos ok')
