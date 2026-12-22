# Los atajos salen del inicio. En Mi club, Palmarés y Armar torneos se abren desde la pestaña Copas (en el Simulador ya son pestañas).
import re
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:100]);s=s.replace(a,b)
n=len(re.findall(r'<nav class="ini-atajos".*?</nav>',s));assert n==1
s=re.sub(r'<nav class="ini-atajos".*?</nav>',lambda m:"""${tiHay()?'<nav class="ini-atajos" aria-label="Tienda"><button data-act="tiAbrir">Tienda</button></nav>':''}""",s)
rep("tiPant()?vTi():rtCartel()?vRtFin():({inicio:vInicio","tiPant()?vTi():rtCartel()?vRtFin():mcOtras()+({inicio:vInicio")
rep("const vTabs=()=>(S.mc?MC_TABS:TABS).map(([k,t])=>`<button data-act=\"tab\" data-v=\"${k}\" aria-current=\"${ui.tab===k}\">","""const MC_SUB=[['copas','Copas'],['palmares','Palmarés'],['armado','Armar torneos']];
const mcOtras=()=>S.mc&&MC_SUB.some(x=>x[0]===ui.tab)?`<div class="seg mc-otras">${MC_SUB.map(([k,t])=>`<button data-act="tab" data-v="${k}" aria-pressed="${ui.tab===k}">${t}</button>`).join('')}</div>`:'';
const vTabs=()=>(S.mc?MC_TABS:TABS).map(([k,t])=>`<button data-act="tab" data-v="${k}" aria-current="${ui.tab===k||k==='copas'&&!!S.mc&&MC_SUB.some(x=>x[0]===ui.tab)}">""")
i=s.index("/* Mi club: los retos */");s=s[:i]+".mc-otras{margin:0 0 12px}.mc-otras button{min-height:44px}\n"+s[i:]
rep("Jugá la primera hasta el final, o simulá varias de una desde la pestaña Temporada.</p>`","Jugá la primera hasta el final${S.mc?'':', o simulá varias de una desde la pestaña Temporada'}.</p>`")
open(f,'w').write(s);print('atajos ok')
