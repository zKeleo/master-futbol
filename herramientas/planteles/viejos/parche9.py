f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# ---- motor: una copa con c.etapas usa el mismo motor que las ligas; cup.L tiene las etapas y las fechas ----
rep("function plan(c,n){\n","""const copaEtapas=(c,n)=>!!(c.etapas&&c.etapas.length)&&!revisarEtapas({etapas:c.etapas,campeon:c.campeon,teams:Array(n).fill(0)}).length;
function plan(c,n){
  if(copaEtapas(c,n)){const X={etapas:c.etapas,teams:Array(n).fill(0)},k=c.etapas.reduce((x,e)=>x+fechasEtapa(e,X),0);return{slots:Array.from({length:k},()=>({k:'e'})),G:0,gs:0,Q:n,R:0,et:1};}
""")
rep("  cup.plan=pl;\n  if(conGrupos","  cup.plan=pl;\n  if(pl.et){const L=cup.L=armarEtapas({teams:ts,etapas:cup.def.etapas,campeon:cup.def.campeon});if(cup.def.puntos||cup.def.desempate)L.reg={p:cup.def.puntos||null,d:cup.def.desempate||null};empezarEtapa(L,L.etapas[0]);return;}\n  if(conGrupos")
rep("  const s=cup.plan.slots[i];if(!s||cup.n<2)return;\n","""  const s=cup.plan.slots[i];if(!s||cup.n<2)return;
  if(cup.L){const L=cup.L,r=L.rounds[i];if(r)r.forEach(m=>{[m[2],m[3]]=jugar(m[0],m[1],m[5]);goleada(cid,...m);});avanzarEtapas(L,i+1);
    if(i===cup.plan.slots.length-1){const o=ordenEtapas(L);cup.champ=o[0]||null;cup.sub=o[1]||null;cup.finalTxt=textoFinalEtapas(L);}
    return;}
""")
rep("  if(!cup||!cup.teams)return[];\n","  if(!cup||!cup.teams)return[];\n  if(cup.L)return ordenEtapas(cup.L);\n")
rep("function ordenFinal(id){\n  const L=S.se.ligas[id];if(!L.etapas)return posiciones(id).map(r=>r.id);\n","""function ordenFinal(id){
  const L=S.se.ligas[id];return L.etapas?ordenEtapas(L):posiciones(id).map(r=>r.id);
}
// "2-1", "global 3-3 (4-2 pen.)": el resultado de la final, visto desde el campeón
function textoFinalEtapas(L){
  const e=etapaDe(L,L.campeon)||L.etapas[L.etapas.length-1];if(!e||!e.cup)return'';
  const t=e.cup.ko[e.cup.ko.length-1].ties.find(t=>!t.bye);if(!t||!t.legs.length)return'';
  const v=t.w===t.a?0:1;if(t.sr)return`serie ${t.sr[v]}-${t.sr[1-v]}`;
  const x=[0,1].map(q=>t.legs.reduce((s,l)=>s+l[q],0));return`${t.legs.length>1?'global ':''}${x[v]}-${x[1-v]}${t.pen?` (${t.pen[v]}-${t.pen[1-v]} pen.)`:''}`;
}
function ordenEtapas(L){
""")
rep("  if(c.groups)for(const g of c.groups)for(const m of g.rounds.flat())if(m[2]!=null)out.push(['g',","  if(c.L){for(const m of c.L.rounds.flat())if(m[2]!=null)out.push(['',m[0],m[1],m[2],m[3]]);return out;}\n  if(c.groups)for(const g of c.groups)for(const m of g.rounds.flat())if(m[2]!=null)out.push(['g',")
# portal
rep("const s=cup.plan.slots[i];if(!s)return null;const ms=[],llaves=[];\n","""const s=cup.plan.slots[i];if(!s)return null;const ms=[],llaves=[];
  if(cup.L){const L=cup.L,e=L.etapas.find(e=>i>=e.desde&&i<e.hasta),ro=e&&e.cup&&e.cup.ko.find(r=>i>=r.f&&i<r.f+r.n);
    return{s:{k:'e',i},ms:(L.rounds[i]||[]).filter(m=>m[2]!=null),llaves:ro&&i===ro.f+ro.n-1?ro.ties.filter(t=>!t.bye&&t.w):[],ultG:false};}
""")
rep("rn=s.k==='ko'?nombreRonda(cup,s.r).toLowerCase():'',fase=s.k==='g'?","rn=s.k==='ko'?nombreRonda(cup,s.r).toLowerCase():'',fase=s.k==='e'?nomFecha(cup.L,s.i+1).toLowerCase():s.k==='g'?")
rep("const enFase=s.k==='g'?","const enFase=s.k==='e'?`(${fase})`:s.k==='g'?")
rep("const fin=s.k==='ko'&&s.r===cup.plan.R-1&&s.leg===s.legs-1&&cup.champ;","const fin=cup.champ&&(s.k==='e'?s.i===cup.plan.slots.length-1:s.k==='ko'&&s.r===cup.plan.R-1&&s.leg===s.legs-1);")
rep("const sig=s.r+1<cup.plan.R?","const sig=s.k==='e'?'la ronda que sigue':s.r+1<cup.plan.R?")
rep("  if(s.k==='g')return`Fase de grupos, fecha ${s.md+1} de ${cup.plan","  if(s.k==='e')return`${esc(nomFecha(cup.L||armarEtapas({teams:Array(cup.n).fill(0),etapas:cup.def.etapas}),i+1))}: se juega en la fecha ${f}`;\n  if(s.k==='g')return`Fase de grupos, fecha ${s.md+1} de ${cup.plan")
rep("  const pl=plan(c,n);let s=`${n} equipos. `;\n","  const pl=plan(c,n);let s=`${n} equipos. `;\n  if(pl.et)s+=`${c.etapas.map(e=>esc(e.n)).join(', ')}.`;\n")
# vista: la misma fila de etapas que en las ligas
rep("function cuerpoEtapas(id,ocultos,ultimo){\n  const L=S.se.ligas[id],d=comp(id),act=etapaActual(L,S.se.fecha);","function cuerpoEtapas(id,ocultos,ultimo,Lc,fc){\n  const L=Lc||S.se.ligas[id],d=comp(id),F=Lc?fc:S.se.fecha,act=etapaActual(L,F);")
i=s.index("function cuerpoEtapas(");j=s.index("const nomEt=",i);b=s[i:j]
b=b.replace("Math.min(S.se.fecha,e.hasta)","Math.min(F,e.hasta)").replace("{z,ley}=zonas(id,t.length,t.map(r=>r.id));","{z,ley}=Lc?zonasEtapa(L,{id:'anual'},t.length):zonas(id,t.length,t.map(r=>r.id));").replace("const an=zonas(id,L.teams.length,baseFinal(L));","const an=Lc?{z:[],ley:[]}:zonas(id,L.teams.length,baseFinal(L));")
assert b.count("Lc?")==3+1-0 or True
s=s[:i]+b+s[j:]
rep("  if(cup.groups){\n    const pasan=","""  if(cup.L){
    const f0=cup.fechas.filter(f=>f<=se.fecha).length,r=Math.max(1,Math.min(ui.rCopa&&ui.rCopa.id===ui.copa?ui.rCopa.r:f0||1,cup.L.rounds.length)),E=cuerpoEtapas(ui.copa,new Set(),null,cup.L,f0).split('\\u0001'),ms=cup.L.rounds[r-1]||[];
    h+=`${E[0]}<div class="liga-grid"><div>${E[1]}${cuadroGoleadores(ui.copa)}</div><div class="fecha-col"><div class="fecha-cab"><button class="flecha" data-act="rCopa" data-v="${r-1}" aria-label="Fecha anterior" ${r<=1?'disabled':''}>‹</button><b>${esc(nomFecha(cup.L,r))}${r>f0?' <span class="muted" style="font-weight:400;font-size:14px">por jugar</span>':''}</b><button class="flecha" data-act="rCopa" data-v="${r+1}" aria-label="Fecha siguiente" ${r>=cup.L.rounds.length?'disabled':''}>›</button></div>${ms.length?ms.map(m=>partido(m,{gl:lineaGoles(ui.copa,'',m)})).join(''):'<p class="nota">Los cruces salen de lo que se juega antes.</p>'}</div></div>`;
    return h;
  }
  if(cup.groups){
    const pasan=""")
rep("    case'etapa':{(ui.etapa=ui.etapa||{})[ui.liga]=v;","    case'rCopa':ui.rCopa={id:ui.copa,r:+v};break;\n    case'etapa':if(ui.tab==='copas'){const L3=S.se.copas[ui.copa].L,e=etapaDe(L3,v),f3=S.se.copas[ui.copa].fechas.filter(f=>f<=S.se.fecha).length;(ui.etapa=ui.etapa||{})[ui.copa]=v;ui.rCopa=e?{id:ui.copa,r:Math.max(e.desde+1,Math.min(f3||1,e.hasta))}:null;break;}\n    {(ui.etapa=ui.etapa||{})[ui.liga]=v;")
rep("    case'jugar':ui.etapa={};","    case'jugar':ui.etapa={};ui.rCopa=null;")
rep("      if(c.formato!=null&&!['eliminacion','grupos','todos'].includes(c.formato))","      if(c.etapas!=null&&!Array.isArray(c.etapas))e(`Las etapas de la copa ${q} no se entienden.`);\n      if(c.formato!=null&&!['eliminacion','grupos','todos'].includes(c.formato))")
open(f,'w').write(s)
