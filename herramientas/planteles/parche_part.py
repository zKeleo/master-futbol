# Mi club: el partido en vivo (mipart.js y mipart.css), con amarillas, rojas y suspendidos
import re
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("return mcJugar(h,a,d,k);","return mcJugar(h,a,d,k,neutral);")
i=s.index("function jugarFecha(){");j=s.index("function cerrarTemporada(){",i);s=s[:i]+'''// paso: jugar solo lo que toca ahora (la liga, y en el próximo toque la copa). Sin paso, la fecha entera
function jugarFecha(paso){
  const se=S.se,copa=(id,f)=>{const cup=se.copas[id],i=cup?cup.fechas.indexOf(f):-1;if(i<0)return;PV_C=id;jugarSlot(id,cup,i);PV_C=null;};if(se.fin)return;CU_HOY=null;
  if(fePen()){CU_HOY=[];do{const id=se.cop[0];if(S.mc&&!PV_YA){PV_C=id;mcAntes();PV_C=null;}se.cop.shift();copa(id,se.fecha);CU_HOY.push(id);}while(se.cop.length&&!(paso&&S.mc));if(se.cop.length){if(S.mc)mcVuelven();return;}}
  else{
    if(se.fecha>=se.total)return;
    const ap=paso?copasAparte(se.fecha+1):[],x=S.mc&&mcProx()[0],f=++se.fecha;if(S.mc&&!PV_YA){PV_C=x?x.c:'';mcAntes();PV_C=null;}
    for(const id in se.ligas){const r=se.ligas[id].rounds[f-1];PV_C=id;if(r)r.forEach(m=>{[m[2],m[3]]=jugar(m[0],m[1],m[5]);goleada(id,...m);});PV_C=null;if(se.ligas[id].etapas)avanzarEtapas(se.ligas[id],f);}
    for(const id in se.copas)if(!ap.includes(id))copa(id,f);
    if(ap.length){se.cop=ap;if(S.mc){mcVuelven();if(m0Sus())mcMejores(true);}return;}
  }
  delete se.cop;
  if(S.mc){mcDespues();mrcFecha();ecFecha();rtFecha();if(S.mc){pvLlaves();PV_C=pvComp();se.fecha++;mcVuelven();if(S.mc.on.some(k=>k&&mcSus(k)))mcMejores(true);PV_C=null;se.fecha--;}}
  if(se.fecha>=se.total)cerrarTemporada();
}
const m0Sus=()=>S.mc.on.some(k=>k&&mcNo(k));
'''+s[j:]
rep("function mcProx(){","function mcProx(f0=pvFe()){")
rep("for(let f=se.fecha+1;f<=se.total&&!o.length;f++){\n    for(const id in se.ligas){","for(let f=f0;f<=se.total&&!o.length;f++){\n    if(f>se.fecha)for(const id in se.ligas){")
rep("for(const id in se.copas){const c=se.copas[id],i=c.fechas.indexOf(f);if(i<0)continue;const s=c.plan.slots[i];let ms=[];","for(const id of f>se.fecha?Object.keys(se.copas):se.cop||[]){const c=se.copas[id],i=c.fechas.indexOf(f);if(i<0)continue;const s=c.plan.slots[i];let ms=[];")
rep("<span>También jugás ${o[1].loc?'contra':'en la cancha de'} ${esc(nombre(o[1].r))}, por ${esc(nomComp(o[1].c))}</span>","<span>Después jugás ${o[1].loc?'contra':'en la cancha de'} ${esc(nombre(o[1].r))}, por ${artCopa(nomComp(o[1].c))} ${esc(nomComp(o[1].c))}</span>")
rep('data-act="jugar">Jugar la fecha ${se.fecha+1}</button>','data-act="jugar">${fePen()?esc(fePaso()):`Jugar la fecha ${se.fecha+1}`}</button>')
rep('data-act="jugar">Jugar fecha ${se.fecha+1}</button>','data-act="jugar">${fePen()?esc(fePaso()):`Jugar fecha ${se.fecha+1}`}</button>')
# las copas que faltan de esta fecha todavía no se jugaron
rep("const i=cup.fechas.findIndex(f=>f>se.fecha);","const i=cup.fechas.findIndex(f=>f>se.fecha||cuPend(cup.def.id,f));")
rep("filter(([s,f])=>s.k==='g'&&f<=se.fecha);","filter(([s,f])=>s.k==='g'&&f<=se.fecha&&!cuPend(ui.copa,f));")
rep("const f0=cup.fechas.filter(f=>f<=se.fecha).length,","const f0=cup.fechas.filter(f=>f<=se.fecha&&!cuPend(ui.copa,f)).length,")
rep("  const se=S.se,f=se.fecha;ui.ronda={};ui.recien=true;\n","  const se=S.se,f=se.fecha;ui.ronda={};ui.recien=true;if(CU_HOY&&CU_HOY.length){ui.rev=null;ui.rCopa=null;ui.tab='copas';if(!CU_HOY.includes(ui.copa))ui.copa=CU_HOY[0];ui.irCopa=true;return;}\n")
rep("x.f!==S.se.fecha+1)return;\n  TI_P=","x.f!==pvFe())return;\n  TI_P=")
# el motor viejo se va
i=s.index("// un partido del club: 75 minutos con la idea de siempre");j=s.index("const mcPeso=(k,i)",i);s=s[:i]+s[j:]
i=s.index("function mcGoles(h,a,d,k)");j=s.index("const mcClave=",i);s=s[:i]+s[j:]
i=s.index("function mcPartido(cid,h,a,gh,ga){");j=s.index("const valorJug=t=>",i);s=s[:i]+s[j:]
# suspendidos: no pueden jugar, igual que los lesionados
rep("s+=j&&!mcLes(m.on[i])?","s+=j&&!mcNo(m.on[i])?");rep("if(k&&mcJ(k)&&!mcLes(k)&&!usa.has(k)){","if(k&&mcJ(k)&&!mcNo(k)&&!usa.has(k)){");rep("mcL().filter(j=>!mcLes(jk(j)));","mcL().filter(j=>!mcNo(jk(j)));")
rep("m.on.some((k,i)=>!k||!mcJ(k)||mcLes(k))","m.on.some((k,i)=>!k||!mcJ(k)||mcNo(k))");rep("if(m.on.includes(q)||mcLes(q)||mcEn(q)<60)continue;","if(m.on.includes(q)||mcNo(q)||mcEn(q)<60)continue;")
rep("m.pg=[];m.al={};","m.pg=[];m.al={};m.gl={};m.am={};m.sus={};")
rep("const k=jk(j),l=mcLes(k);return`<button class=\"jf\" data-act=\"mcSup\"","const k=jk(j),su=mcSus(k),l=mcLes(k)||su;return`<button class=\"jf\" data-act=\"mcSup\"")
rep("${l?`<small>Lesionado, ","${su?`<small>Suspendido, ${mcSu(k)===1?'1 partido':mcSu(k)+' partidos'}</small>`:l?`<small>Lesionado, ")
rep(":mcEn(k)<68?'<small>Cansado</small>':''}",":mcEn(k)<68?'<small>Cansado</small>':mcAm(k)===4?'<small>Al límite, 4 amarillas</small>':''}")
rep("+jugNv(Math.round(mcRinde(j,p))):'<span>Vacío</span>'}","+jugNv(Math.round(mcRinde(j,p)))+(mcAm(k)===4?'<i class=\"ta\" title=\"Una amarilla más y se pierde un partido\"></i>':''):'<span>Vacío</span>'}")
rep("  for(const n of m.nov.filter(n=>n.k==='les').slice(0,2))","  for(const k of mcL().map(jk).filter(k=>mcSus(k)).slice(0,2))f.push(`<div class=\"mc-f\"><span>${esc(k.split('|')[0])} está suspendido${mcSu(k)>1?' por '+mcSu(k)+' partidos':' y no juega este partido'}</span></div>`);\n  for(const n of m.nov.filter(n=>n.k==='vuelve'&&m.on.includes(n.j)).slice(0,2))f.push(`<div class=\"mc-f\"><span>${esc(n.j.split('|')[0])} volvió al equipo<small>Sale ${esc(n.s.split('|')[0])}, que lo reemplazaba</small></span></div>`);\n  for(const n of m.nov.filter(n=>n.k==='les').slice(0,2))")
# los goles con el autor y el minuto que se vieron
rep("function goles(cid,clave,a,b,ga,gb){\n","function goles(cid,clave,a,b,ga,gb,fe){\n  if(S.mc&&(mcMio(a)||mcMio(b))){const g=pvGoles(cid,clave,a,b,ga,gb,fe);if(g)return g;}\n")
rep("if(L){for(const m of L.rounds.flat())if(m[2]!=null&&!(ocultos&&ocultos.has(m)))out.push(['',m[0],m[1],m[2],m[3]]);return out;}","if(L){L.rounds.forEach((r,i)=>r.forEach(m=>{if(m[2]!=null&&!(ocultos&&ocultos.has(m)))out.push(['',m[0],m[1],m[2],m[3],i+1]);}));return out;}")
s=s.replace("const[cl,a,b,ga,gb]of jugadosDe(","const[cl,a,b,ga,gb,fe]of jugadosDe(").replace("goles(cid,cl,a,b,ga,gb)","goles(cid,cl,a,b,ga,gb,fe)")
rep("const g=goles(cid,clave,m[0],m[1],m[2],m[3]);","const Lg=S.se.ligas[cid],g=goles(cid,clave,m[0],m[1],m[2],m[3],Lg?Lg.rounds.findIndex(r=>r.includes(m))+1:0);")
# jugar la fecha y repetirla
rep("    case'jugar':ui.etapa={};ui.rCopa=null;tiAntes();jugarFecha();","    case'jugar':if(S.mc&&pvAbrir()){guardar();break;}ui.etapa={};ui.rCopa=null;tiAntes();jugarFecha(true);")
rep("P.t=JSON.stringify(S);P.n++;P.u=null;TI_R={m:P.m,re:true,i:{}};jugarFecha();tiDespues();ui.rev=null;ui.ronda={};ui.tab=tab;ui.ti='res';guardar();","P.t=JSON.stringify(S);P.n++;P.u=null;P.re=true;ui.rev=null;ui.ronda={};ui.tab=tab;ui.ti=null;ui.pvf=null;pvAbrir();guardar();")
rep("  if(/^rt[A-Z]/.test(a)){","  if(/^pv[A-Z]/.test(a)){if(pvAct(a,v))render();return;}\n  if(/^rt[A-Z]/.test(a)){")
# la pantalla: tapa todo menos el inicio
rep("const ini=ui.tab==='inicio'||tiPant();","if(ui.pvf&&!S.mc)ui.pvf=null;const pv=!tiPant()&&S.mc&&(ui.pvf||pvA()&&ui.tab!=='inicio'),ini=ui.tab==='inicio'||tiPant()||!!pv;")
rep("tiPant()?vTi():rtCartel()","tiPant()?vTi():pv?vPv():rtCartel()")
rep("  ui.irFecha=false;ui.recien=false;","  if(ui.irCopa){const q=[...document.querySelectorAll('#vista h2')].find(h=>/^(Fecha \\d+ de grupos|Eliminatorias)/.test(h.textContent));if(q)q.scrollIntoView({block:'start'});}ui.irCopa=false;\n  ui.irFecha=false;ui.recien=false;")
rep("renderPanel();tick();logPortal();","renderPanel();tick();pvTic();logPortal();")
rep("  if(!R||R.pausa||ui.tab!=='ligas'","  if(!R||R.pausa||ui.pvf||ui.tab!=='ligas'") if s.count("  if(!R||R.pausa||ui.tab!=='ligas'") else rep("if(!R||R.pausa||ui.tab!=='ligas'","if(!R||R.pausa||ui.pvf||ui.tab!=='ligas'")
# el titular que faltó por lesión, suspensión o cansancio vuelve solo. m.fal: [lugar, titular, quién lo reemplaza, formación]
rep("}if(b){on[i]=b;usa.add(b);}});\n  const cam=on.filter((k,i)=>k!==m.on[i]&&m.on[i]);m.on=on;return cam;","}if(b){on[i]=b;usa.add(b);}});\n  const cam=on.filter((k,i)=>k!==m.on[i]&&m.on[i]);if(solo)on.forEach((k,i)=>{if(k!==m.on[i]&&m.on[i]&&k)mcFalta(i,m.on[i],k);});else m.fal=[];m.on=on;return cam;")
rep("if(b){m.on[i]=b;m.nov.push({k:'rota',j:b,s:k});}});}","if(b){mcFalta(i,k,b);m.on[i]=b;m.nov.push({k:'rota',j:b,s:k});}});}")
rep("m.pg=[];m.al={};m.gl={};","mcVuelven();m.pg=[];m.al={};m.gl={};")
s=s.replace("ms.map(x=>x+\"'\")","ms.map(mTx)").replace("m.map(x=>x+\"'\")","m.map(mTx)")
# el interruptor de sonido vuelve cuando haya sonidos (SON_SI en mipart.js)
#rep("<div class=\"cr2\"><span>Animaciones</span>","<div class=\"cr2\"><span>Sonido</span><button class=\"sw\" role=\"switch\" aria-checked=\"${!AJ.mudo}\" data-act=\"cfSon\" aria-label=\"Sonido\"><i></i></button></div><div class=\"cr2\"><span>Animaciones</span>")
rep("  if(a==='cfPacks'){","  if(a==='cfSon'){AJ.mudo=!AJ.mudo;try{localStorage.setItem(AJ_CLAVE,JSON.stringify(AJ));}catch(e){}if(AJ.mudo)sonFondo(false);else son('pito');return true;}\n  if(a==='cfPacks'){")
i=s.index("/* --- lo que se ve --- */\nconst MCE_T");s=s[:i]+open('/home/claude/scripts/mipart.js').read()+s[i:]
i=s.index("</style>");s=s[:i]+open('/home/claude/scripts/mipart.css').read()+s[i:]
open(f,'w').write(s);print('partido ok')
