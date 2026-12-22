# Mi club: el partido en vivo (mipart.js y mipart.css), con amarillas, rojas y suspendidos
import re
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("return mcJugar(h,a,d,k);","return mcJugar(h,a,d,k,neutral);")
rep("const f=++se.fecha;if(S.mc)mcAntes();","const f=++se.fecha;if(S.mc&&!PV_YA)mcAntes();")
rep("if(S.mc){mcDespues();mrcFecha();ecFecha();rtFecha();}","if(S.mc){mcDespues();mrcFecha();ecFecha();rtFecha();if(S.mc)pvLlaves();}")
# el motor viejo se va
i=s.index("// un partido del club: 75 minutos con la idea de siempre");j=s.index("const mcPeso=(k,i)",i);s=s[:i]+s[j:]
i=s.index("function mcGoles(h,a,d,k)");j=s.index("const mcClave=",i);s=s[:i]+s[j:]
i=s.index("function mcPartido(cid,h,a,gh,ga){");j=s.index("const valorJug=t=>",i);s=s[:i]+s[j:]
# suspendidos: no pueden jugar, igual que los lesionados
rep("s+=j&&!mcLes(m.on[i])?","s+=j&&!mcNo(m.on[i])?");rep("if(k&&mcJ(k)&&!mcLes(k)&&!usa.has(k)){","if(k&&mcJ(k)&&!mcNo(k)&&!usa.has(k)){");rep("mcL().filter(j=>!mcLes(jk(j)));","mcL().filter(j=>!mcNo(jk(j)));")
rep("m.on.some((k,i)=>!k||!mcJ(k)||mcLes(k))","m.on.some((k,i)=>!k||!mcJ(k)||mcNo(k))");rep("if(m.on.includes(q)||mcLes(q)||mcEn(q)<60)continue;","if(m.on.includes(q)||mcNo(q)||mcEn(q)<60)continue;")
rep("if(m.en[k]>=100)delete m.en[k];}}}","if(m.en[k]>=100)delete m.en[k];}}if(m.on.some(k=>k&&mcSus(k))){S.se.fecha++;mcMejores(true);S.se.fecha--;}}")
rep("m.pg=[];m.al={};","m.pg=[];m.al={};m.gl={};m.am={};m.sus={};")
rep("const k=jk(j),l=mcLes(k);return`<button class=\"jf\" data-act=\"mcSup\"","const k=jk(j),su=mcSus(k),l=mcLes(k)||su;return`<button class=\"jf\" data-act=\"mcSup\"")
rep("${l?`<small>Lesionado, ","${su?`<small>Suspendido, ${m.sus[k]===1?'1 partido':m.sus[k]+' partidos'}</small>`:l?`<small>Lesionado, ")
rep(":mcEn(k)<68?'<small>Cansado</small>':''}",":mcEn(k)<68?'<small>Cansado</small>':(m.am||{})[k]===4?'<small>Al límite, 4 amarillas</small>':''}")
rep("+jugNv(Math.round(mcRinde(j,p))):'<span>Vacío</span>'}","+jugNv(Math.round(mcRinde(j,p)))+((m.am||{})[k]===4?'<i class=\"ta\" title=\"Una amarilla más y se pierde un partido\"></i>':''):'<span>Vacío</span>'}")
rep("  for(const n of m.nov.filter(n=>n.k==='les').slice(0,2))","  for(const k of Object.keys(m.sus||{}).filter(k=>mcJ(k)).slice(0,2))f.push(`<div class=\"mc-f\"><span>${esc(k.split('|')[0])} está suspendido${m.sus[k]>1?' por '+m.sus[k]+' partidos':' y no juega el próximo'}</span></div>`);\n  for(const n of m.nov.filter(n=>n.k==='les').slice(0,2))")
# los goles con el autor y el minuto que se vieron
rep("function goles(cid,clave,a,b,ga,gb){\n","function goles(cid,clave,a,b,ga,gb,fe){\n  if(S.mc&&(mcMio(a)||mcMio(b))){const g=pvGoles(cid,clave,a,b,ga,gb,fe);if(g)return g;}\n")
rep("if(L){for(const m of L.rounds.flat())if(m[2]!=null&&!(ocultos&&ocultos.has(m)))out.push(['',m[0],m[1],m[2],m[3]]);return out;}","if(L){L.rounds.forEach((r,i)=>r.forEach(m=>{if(m[2]!=null&&!(ocultos&&ocultos.has(m)))out.push(['',m[0],m[1],m[2],m[3],i+1]);}));return out;}")
s=s.replace("const[cl,a,b,ga,gb]of jugadosDe(","const[cl,a,b,ga,gb,fe]of jugadosDe(").replace("goles(cid,cl,a,b,ga,gb)","goles(cid,cl,a,b,ga,gb,fe)")
rep("const g=goles(cid,clave,m[0],m[1],m[2],m[3]);","const Lg=S.se.ligas[cid],g=goles(cid,clave,m[0],m[1],m[2],m[3],Lg?Lg.rounds.findIndex(r=>r.includes(m))+1:0);")
# jugar la fecha y repetirla
rep("    case'jugar':ui.etapa={};","    case'jugar':if(S.mc&&pvAbrir()){guardar();break;}ui.etapa={};")
rep("P.t=JSON.stringify(S);P.n++;P.u=null;TI_R={m:P.m,re:true,i:{}};jugarFecha();tiDespues();ui.rev=null;ui.ronda={};ui.tab=tab;ui.ti='res';guardar();","P.t=JSON.stringify(S);P.n++;P.u=null;P.re=true;ui.rev=null;ui.ronda={};ui.tab=tab;ui.ti=null;ui.pvf=null;pvAbrir();guardar();")
rep("  if(/^rt[A-Z]/.test(a)){","  if(/^pv[A-Z]/.test(a)){if(pvAct(a,v))render();return;}\n  if(/^rt[A-Z]/.test(a)){")
# la pantalla: tapa todo menos el inicio
rep("const ini=ui.tab==='inicio'||tiPant();","if(ui.pvf&&!S.mc)ui.pvf=null;const pv=!tiPant()&&S.mc&&(ui.pvf||pvA()&&ui.tab!=='inicio'),ini=ui.tab==='inicio'||tiPant()||!!pv;")
rep("tiPant()?vTi():rtCartel()","tiPant()?vTi():pv?vPv():rtCartel()")
rep("renderPanel();tick();logPortal();","renderPanel();tick();pvTic();logPortal();")
rep("  if(!R||R.pausa||ui.tab!=='ligas'","  if(!R||R.pausa||ui.pvf||ui.tab!=='ligas'") if s.count("  if(!R||R.pausa||ui.tab!=='ligas'") else rep("if(!R||R.pausa||ui.tab!=='ligas'","if(!R||R.pausa||ui.pvf||ui.tab!=='ligas'")
i=s.index("/* --- lo que se ve --- */\nconst MCE_T");s=s[:i]+open('/home/claude/scripts/mipart.js').read()+s[i:]
i=s.index("</style>");s=s[:i]+open('/home/claude/scripts/mipart.css').read()+s[i:]
open(f,'w').write(s);print('partido ok')
