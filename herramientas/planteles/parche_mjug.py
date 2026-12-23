# Mi jugador: la carrera de un futbolista (mijug.js y mijug.css). Se corre último.
import re
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
R='/home/claude/scripts/'
i=s.index("/* ---------- el mercado de Mi club ----------");s=s[:i]+open(R+'mijug.js').read()+s[i:]
# --- elegir el modo ---
rep("${m('','Mi jugador','Pronto',","${m('mj','Mi jugador','Un futbolista, de los 17 al retiro.',")
rep("case'nmModo':ui.mcModo=v==='mc';","case'nmModo':ui.mcModo=v==='mc';ui.mjModo=v==='mj';")
rep("if(ui.mcModo&&S.jug)S.mcN=1;","if(ui.mcModo&&S.jug)S.mcN=1;if(ui.mjModo)mjEmpieza();")
rep("delete S.sinElegir;S.miPais='MIO';ajustarUi();usarMiPais();ui.tab='ligas';guardarYa();break;","delete S.sinElegir;S.miPais='MIO';ajustarUi();usarMiPais();ui.tab='ligas';if(ui.mjModo)mjEmpieza();guardarYa();break;")
rep("  if(S.mcN)return vMcNuevo();\n","  if(S.mjN)return vMjNuevo();\n  if(S.mcN)return vMcNuevo();\n")
rep("||!S.miPais||S.mcN)return;","||!S.miPais||S.mcN||S.mjN)return;")
rep("Object.assign(x,{mc:S.mc?S.mc.club:'',mcn:S.mc?nombre(S.mc.club):'',","Object.assign(x,{mc:S.mc?S.mc.club:'',mcn:S.mj?S.mj.n:S.mc?nombre(S.mc.club):'',mj:S.mj||S.mjN?1:0,")
rep(":nombre(S.mc.club):g.n||",":S.mj?S.mj.n:nombre(S.mc.club):g.n||")
rep("<p>${x.mc?'Mi club':'Simulador'}, ","<p>${x.mj?'Mi jugador':x.mc?'Mi club':'Simulador'}, ")
# --- las pantallas ---
rep("  if(S.mc)return mrcTop(vMcTop());","  if(S.mj)return vMjTop();\n  if(S.mc)return mrcTop(vMcTop());")
rep("const vTabs=()=>(S.mc?MC_TABS:TABS)","const vTabs=()=>(S.mj?MJ_TABS:S.mc?MC_TABS:TABS)")
rep("${MC_SUB.map(([k,t])=>","${MC_SUB.filter(x=>!S.mj||x[0]!=='armado').map(([k,t])=>")
rep("ini=ui.tab==='inicio'||tiPant()||!!pv;","mjP=S.mj&&!pv&&!tiPant()&&({temporada:S.se.fin&&!S.mj.ret&&vMjTemp,mcOf:S.se.fin&&S.mj.of&&S.mj.of.length&&(()=>vMjOfer(S.mj.of)),mjLes:S.mj.le&&vMjLes}[ui.tab]||null),ini=ui.tab==='inicio'||tiPant()||!!pv||!!mjP;document.body.classList.toggle('mj',!!(S.mj||S.mjN));if(S.mj&&!mjP&&!pv&&/^(temporada|mcOf|mjLes|armado|equipos)$/.test(ui.tab))ui.tab=S.mj.ret||S.se.fin?'mjCar':'mcSem';")
rep(":pv?vPv():rtCartel()",":pv?vPv():mjP?mjP():rtCartel()")
rep("mcSem:mrcSem,","mcSem:S.mj?vMjSem:mrcSem,mjYo:vMjYo,mjEq:vMjEq,mjCar:vMjCar,")
rep("renderPanel();tick();pvTic();logPortal();","renderPanel();tick();mjFijo();mjMonta();pvTic();logPortal();")
# --- los toques ---
rep("    case'tab':ui.tab=v;ui.conf=null;break;","    case'tab':ui.tab=v;ui.conf=null;if(S.mj)scrollTo(0,0);break;")
rep("  if(/^rt[A-Z]/.test(a)){","  if(/^mj[A-Z]/.test(a)){if(mjAct(a,v))render();return;}\n  if(/^rt[A-Z]/.test(a)){")
rep("    case'jugar':if(S.mc&&pvAbrir()){","    case'jugar':if(S.mj&&mjJugar()){guardar();break;}if(!S.mj&&S.mc&&pvAbrir()){")
rep("tiDespues();despuesDeJugar();guardar();break;","tiDespues();despuesDeJugar();mjTrasPartido();guardar();break;")
rep("    case'mcN':ui.mcn.dt.n=","    case'mjN':S.mjN.n=v.replace(/\\s+/g,' ').trim().slice(0,22);guardar();return;\n    case'mjP':S.mjN.p=v;guardar();return;\n    case'mcN':ui.mcn.dt.n=")
rep("if(a==='pvSeg'){pvSigue();guardar();return true;}","if(a==='pvSeg'){pvSigue();mjTrasPartido();guardar();return true;}")
# --- cada fecha: el club lo maneja el ayudante ---
rep("function mcAntes(){const m=S.mc;","function mcAntes(){if(S.mj)return mjAntes();const m=S.mc;")
rep("function mcDespues(){const m=S.mc;canFecha();for(const j of mcL()){const k=jk(j);","function mcDespues(){const m=S.mc;if(!S.mj)canFecha();for(const j of mcL()){if(j[13])continue;const k=jk(j);")
rep("  const m=S.mc,sl=mcSlots(m.f),usa=new Set(),on=sl.map(()=>null);","  if(S.mj)return mjOnce();\n  const m=S.mc,sl=mcSlots(m.f),usa=new Set(),on=sl.map(()=>null);")
rep("function mcVuelven(){const m=S.mc;","function mcVuelven(){if(S.mj)return;const m=S.mc;")
rep("mcDespues();mrcFecha();ecFecha();rtFecha();","mcDespues();if(S.mj)mjFecha();else{mrcFecha();ecFecha();rtFecha();}")
rep("if(S.mc){mcCierre(h);ecCierre(h);rtCierre(h);}","if(S.mj)mjCierre(h);else if(S.mc){mcCierre(h);ecCierre(h);rtCierre(h);}")
rep("if(S.mc){mcNueva();ecNueva();rtNueva();tiNueva();}","if(S.mj)mjNueva();else if(S.mc){mcNueva();ecNueva();rtNueva();tiNueva();}")
rep("ecMedico=(n=ec().ins.med)=>","ecMedico=(n=S.mj?2:ec().ins.med)=>")
rep("const ecCantera=t=>mcMio(t.id)?","const ecCantera=t=>mcMio(t.id)&&!S.mj?")
rep("  ecPartido(cid,h,a,d);\n","  if(S.mj)mjPartido(cid,p,d);else ecPartido(cid,h,a,d);\n")
# --- entre temporadas: tu club compra y vende como los demás, y a vos no te toca nadie ---
rep("J[t]=J[t].filter(j=>{const lg=dura(j)","J[t]=J[t].filter(j=>{if(j[13])return true;const lg=dura(j)")
rep("{if(mcMio(t))continue;const T=S.teams[t],","{if(mcMio(t)&&!S.mj)continue;const T=S.teams[t],")
rep("f===t||mcMio(f)||","f===t||j[13]||mcMio(f)&&!S.mj||")
rep("L.forEach((j,i)=>{if(edadJ(j)>21&&","L.forEach((j,i)=>{if(!j[13]&&edadJ(j)>21&&")
rep("const g=mcMio(t)?0:ob-fuerzaJ(L)","const g=mcMio(t)&&!S.mj?0:ob-fuerzaJ(L)")
rep("for(const j of L){const d=Math.floor((a>0","for(const j of L){if(j[13])continue;const d=Math.floor((a>0")
# --- el partido ---
rep("pvMin(p,true);","(S.mj?mjMin:pvMin)(p,true);",2+open(R+'mijug.js').read().count("pvMin(p,true);")) if False else None
j0=s.index("function mcJugar(h,a,d,k,neutral)");j1=s.index("function mcPartido(",j0);s=s[:j0]+s[j0:j1].replace("pvMin(p,true);","(S.mj?mjMin:pvMin)(p,true);")+s[j1:]
rep("function pvSolo(p){pvCon(()=>{while(p.st!=='fin')pvMin(p,true);});}","function pvSolo(p){pvCon(()=>{while(p.st!=='fin')(S.mj?mjMin:pvMin)(p,true);});}")
rep("for(const k of p.ini)pvEntra(p,k,0);pvR0(p);return p;","for(const k of p.ini)pvEntra(p,k,0);pvR0(p);if(S.mj)mjPrep(p);return p;")
rep("[g,c,dif,e]=pvTasas(p),ex=p.ag>0;","[g,c,dif,e]=(S.mj?mjTasas:pvTasas)(p),ex=p.ag>0,mk=p.mj?p.mj.k:null;")
rep("[[k,i],k?f(k,i):0]).filter(","[[k,i],k&&k!==mk?f(k,i):0]).filter(") # lo tuyo sale solo de tus jugadas
i=s.index("function pvNotas(p){");k="+(p.ro.some(r=>r[0]===k)?1.9:0))).toFixed(1);}\n}\n" ;j=s.index(".toFixed(1);}\n}\n",i)+len(".toFixed(1);}\n");s=s[:j]+"  if(S.mj)mjNota(p);\n"+s[j:]
rep("function pvTic(ms=0){\n","function pvTic(ms=0){\n  if(S&&S.mj)return mjTic(ms);\n")
rep("if(p.st==='fin')return vPvFin(p,t);return pvCon(()=>p.st==='pre'?","if(p.st==='fin')return S.mj&&p.mj&&p.mj.fin?vMjFin(p,t):vPvFin(p,t);return pvCon(()=>p.mj&&p.mj.jg?vMjJug():p.st==='pre'?")
rep("""<button class="btn" data-act="pvEq">Cambiar el equipo</button>""","""${p.mj?mjVas(p):'<button class="btn" data-act="pvEq">Cambiar el equipo</button>'}""")
i=s.index("""<button class="btn" data-act="pvCam"${p.cam?""");j=s.index("</div></footer></div>`;",i);s=s[:i]+"${p.mj?mjPie(p):`"+s[i:j]+"</div>`}"+s[j+6:]
rep("""`<div class="ju pj" style=""","""`<div class="ju pj${j[13]?' yo':''}" style=""")
rep("  const z=q('.zona');z.style.left=","  if(p.mj)mjPiePinta(p);const z=q('.zona');z.style.left=")
# --- lo que no va en este modo ---
rep("const tiAds=()=>tiHay()&&","const tiAds=()=>!S.mj&&tiHay()&&")
rep("const edPuede=()=>tiTiene('edi')&&","const edPuede=()=>!S.mj&&tiTiene('edi')&&")
rep("  if(!S.mc)return['Es para el modo Mi club',false];","  if(!S.mc||S.mj)return['Es para el modo Mi club',false];")
rep("${S.mc?`<button class=\"ti-oc\"","${S.mc&&!S.mj?`<button class=\"ti-oc\"")
# --- el perfil ---
rep("const pfTemp=()=>PF.sim+PF.mc;","const pfTemp=()=>PF.sim+PF.mc+(PF.mj||0);")
rep("  if(!m)PF.sim++;\n  else{PF.mc++;","  if(!m)PF.sim++;\n  else if(S.mj)pfMj(h);\n  else{PF.mc++;")
rep("const H=st.hist.length,m=st.mc;if(!m){","const H=st.hist.length,m=st.mc;if(st.mj){const x=st.mj.his||[];PF.mj=(PF.mj||0)+x.length;for(const y of x)PF.ti+=(y.camp?1:0)+y.cop.length;return;}if(!m){")
rep("<dt>Mi jugador</dt><dd>Pronto</dd>","<dt>Mi jugador</dt><dd>${nt(PF.mj||0)}</dd>")
rep("['uno','Primer título','copa','Ganá una liga o una copa en Mi club']","['uno','Primer título','copa','Ganá una liga o una copa']")
# --- partidas viejas: todo campo nuevo tiene su valor ---
rep("  usarPaises(s.paises);\n  return s;\n}","  if(s.mj){const M=s.mj,V={tec:50,hin:45,sel:null,sem:null,pl:null,vis:[],his:[],le:null,leV:0,of:null,fs:null,ret:null};for(const k in V)if(M[k]===undefined)M[k]=V[k];if(!M.q0)M.q0={...M.q};if(!M.an)M.an=mjAnio();}\n  usarPaises(s.paises);\n  return s;\n}")
i=s.index("</style>");s=s[:i]+open(R+'mijug.css').read().replace('overflow:hidden auto','overflow:var(--ox,hidden) auto')+s[i:]
# Mi club: la semana sin partido no es lo mismo que haber terminado el año (el Clausura se sortea después de la final del Intermedio)
rep("'Terminó la temporada':'No te quedan partidos este año'}</h2>","'Terminó la temporada':mcQueda()?'Esta semana no jugás':'No te quedan partidos este año'}</h2>")
rep("'Mirá el cierre y empezá la que viene.':'Seguí jugando las fechas para ver cómo terminan las copas.'","'Mirá el cierre y empezá la que viene.':mcQueda()?`Lo que sigue: ${esc(mcQueda())}.`:'Seguí jugando las fechas para ver cómo terminan las copas.'")
# los créditos que piden los movimientos y las jugadas
rep("con licencia SIL Open Font. El logo","con licencia SIL Open Font. Los movimientos de los futbolistas salen de la base de captura de la Universidad Carnegie Mellon (mocap.cs.cmu.edu), hecha con fondos de NSF EIA-0196217, y las jugadas, de los datos abiertos de SkillCorner. El logo")
open(f,'w').write(s)
# el motor de las jugadas también se guarda para jugar sin internet
g='/home/claude/master-futbol/sw.js';w=open(g).read()
if "'jugadas.js'" not in w:
    assert w.count("'sonidos/gol.mp3',")==1;w=w.replace("'sonidos/gol.mp3',","'sonidos/gol.mp3', 'jugadas.js', 'jugadas.json',");open(g,'w').write(w)
print('mi jugador ok')
