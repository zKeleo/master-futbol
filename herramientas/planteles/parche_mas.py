# Lo que un paquete puede sumar (mimas.js): suplente, telas, logos, importancia, banderas, selecciones de países inventados, contratos, caras, técnico, instalaciones, cambios y mercado.
# Va después de parche_audita.py y ANTES de parche_csp.py. python3 parche_mas.py [index]
import sys,os,re
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f,encoding='utf-8',newline='').read();A=os.path.dirname(os.path.abspath(__file__))+'/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
assert 'function msPaises(' not in s,'este parche ya está puesto'
rep("/* ---------- render y eventos ---------- */\n",open(A+'mimas.js',encoding='utf-8').read().rstrip()+"\n\n/* ---------- render y eventos ---------- */\n")
i=s.index("</style>",s.index("Master Fútbol, dirección A"));s=s[:i]+open(A+'mimas.css',encoding='utf-8').read().rstrip()+"\n"+s[i:]

# --- 1. los países: las tablas fijas se corrigen con lo que diga el paquete -------------------------------------------------------
rep("const PAISES={},ORDEN=[];\nfunction usarPaises(p){","const PAISES={},ORDEN=[],FICHAS={};\nfunction usarPaises(p,f){msPaises(p,f);")
rep("  usarPaises(s.paises);\n  return s;","  msNormal(s);usarPaises(s.paises,s.fichas);\n  return s;")
rep("  usarPaises(st.paises);\n  return st;","  msEstado(st);usarPaises(st.paises,st.fichas);\n  return st;")
rep("usarPaises(S0?S0.paises:{})","usarPaises(S0?S0.paises:{},S0&&S0.fichas)",2)
rep("const contClub=p=>CONT_CLUB[p]||'A';","const contClub=p=>{const f=FICHAS[p];return f&&f.conf?f.conf==='O'?'A':f.conf:CONT_CLUB[p]||'A';};")
rep("function apellidoJ(n,c){\n","function apellidoJ(n,c){\n  c=msNomDe(c);")
rep("t.p==='ENG'&&t.lv>=62?1.271:/^(ESP|ITA|GER|FRA)$/.test(t.p)&&t.lv>=62?1:.8;\n  return","t.p==='ENG'&&t.lv>=62?1.271:/^(ESP|ITA|GER|FRA)$/.test(t.p)&&t.lv>=62?1:.8,fp=FICHAS[t.p];\n  if(fp&&fp.plata)return inter(V,lv+(te-lv)*.4,1)*inter(A,e)*MS_PLATA[fp.plata-1];\n  return")
rep("function nombreNuevo(p,r=Math.random){return ","function nombreNuevo(p,r=Math.random){p=msNomDe(p);return ")
rep("function nombreAntes(p,r=Math.random){","function nombreAntes(p,r=Math.random){p=msNomDe(p);")
rep("function mmNombre(p,r){","function mmNombre(p,r){p=msNomDe(p);")
rep("const t=S.teams[tid],br=!!t&&t.p==='BRA',eu=t&&NOM_PAIS[t.p],","const t=S.teams[tid],pn=t&&msNomDe(t.p),br=!!t&&pn==='BRA',eu=t&&NOM_PAIS[pn],")
rep("(br?'b':eu?t.p:'')","(br?'b':eu?pn:'')")
n=s.count("(TALENTO[T.p]||.6)");assert n>=1;s=s.replace("(TALENTO[T.p]||.6)","msTal(T.p)")
for a in re.findall(r"\(TALENTO\[[^\]]+\]\|\|\.6\)",s):
    if a=="(TALENTO[k]||.6)":continue # los de mimas.js
    s=s.replace(a,"msTal("+a[9:-6]+")")
rep("const bandera=(p,k='')=>{","const bandera=(p,k='')=>{const q=msBan(p,k);if(q)return q;") if "const bandera=(p,k='')=>{" in s else rep("bandera=(p,k='')=>{","bandera=(p,k='')=>{const q=msBan(p,k);if(q)return q;")
R="/^(KSA|USA|MEX|QAT|UAE|JPN|CHN)$/.test("
rep("!"+R+"T.p)","!msRico(T.p,"+R+"T.p))");rep(R+"S.teams[b].p)","msRico(S.teams[b].p,"+R+"S.teams[b].p))");rep("lejos="+R+"l.p)","lejos=msRico(l.p,"+R+"l.p))")
# las eliminatorias de Sudamérica son de diez: con un país inventado de más, sale el más flojo
rep("if(c==='S'){eq=N;","if(c==='S'){eq=N.length>10?[p,...N.filter(q=>q!==p).slice(0,9)]:N;")
rep("function sCam(p){const[a,b]=SEL_COL[p]||['#7DB9E8','#fff'];return kitCam(","function sCam(p){const[a,b]=SEL_COL[p]||['#7DB9E8','#fff'];return kitCam(msSel(p)||")
rep("cam=kitCam(!M.pu?KIT_ARQ:{e:SEL_KIT[M.p]","cam=kitCam(!M.pu?KIT_ARQ:msSel(M.p)||{e:SEL_KIT[M.p]")

# --- 2. de paquete a partida y al revés -------------------------------------------------------------------------------------------
rep("  if(typeof cf.localia==='boolean')st.config.localia=cf.localia;\n","  if(typeof cf.localia==='boolean')st.config.localia=cf.localia;msConfig(cf,st.config);\n  if(pk.fichas){const f=msFichas(pk.fichas,st.paises);if(f)st.fichas=f;}\n")
rep("t.info=clone(e.info);\n    st.teams[t.id]=t;","t.info=clone(e.info);msTeam(t,e);\n    st.teams[t.id]=t;")
rep("if(j[10])r[12]=''+j[10];return r;","if(j[10])r[12]=''+j[10];const x=j[11]&&msJx(j[11],st.year);if(x)r[14]=x;return r;")
rep("  if(!pk.sinPlanteles)armarPlanteles(st);","  usarPaises(st.paises,st.fichas);\n  if(!pk.sinPlanteles)armarPlanteles(st);")
rep("if(t.info)e.info=clone(t.info);if(S.jug&&S.jug[t.id])e.pl=S.jug[t.id].map(j=>[...j.slice(0,10),puDe(j)]);","if(t.info)e.info=clone(t.info);msSaca(t,e);if(S.jug&&S.jug[t.id])e.pl=S.jug[t.id].map(j=>[...j.slice(0,10),puDe(j),...msSacaJ(j,t.id)]);")
rep("localia:S.config.localia},\n    equipos:eqs,competiciones:clone(S.comps),","localia:S.config.localia,...msConfig(S.config,{})},...msSacaF(),\n    equipos:eqs,competiciones:msSacaC(S.comps),")
# las imágenes: la misma caja que los escudos
rep("ids=Object.keys(S.teams).filter(k=>S.teams[k].escudo==='db');if(!ids.length)return;","ids=msClaves(S);if(!ids.length)return;")
rep("const st=S,n=de.length+1,","const st=S,va=new Set(msClaves(S)),n=de.length+1,");rep("if(st.teams[id]&&st.teams[id].escudo==='db')m[id]=v[i];","if(va.has(id))m[id]=v[i];")

# --- 3. las camisetas -------------------------------------------------------------------------------------------------------------
rep("k=[t.p,t.n,a,b,t.ck||0,t.sel||0,t.k||'',t.kit||''].join();let o=KIT_M.get(k);if(o)return o;const f=","sl=t.sel?msSel(t.p):null;if(sl)return sl;const k=[t.p,t.n,a,b,t.ck||0,t.sel||0,t.k||'',t.kit||'',...(t.ropa?[JSON.stringify(t.ropa)]:[]),...(t.tela?[t.id]:[])].join();let o=KIT_M.get(k);if(o)return o;const f=")
rep("  const osc=figLum(o.a)<figLum(o.b)?o.a:o.b;o.sh??=o.e==='l'?b:osc;o.so??=o.a;o.c??=o.e==='j'?o.b:figLum(o.b)>.5?'#16244A':'#F2F4F8';KIT_M.set(k,o);return o;","  msViste(o,t.ropa);if(t.tela==='db'&&!t.ck)o.te=t.id+'~1';kitCierra(o,b);KIT_M.set(k,o);return o;")
rep("const id='cam'+(++kitN),cl=figLum(k.a)>.62,","if(k.am)k={...k,m:null};const te=msTela(k),id='cam'+(++kitN),cl=figLum(k.a)>.62,")
rep("<g clip-path=\"url(#${id})\">${kitSvg(k,KIT_CF,-96,96,62)}${KIT_CM.map(([m,A,B],i)=>kitManga(k,i,m,A,B,id+'m'+i,-.01)).join('')}${m0.r||m0.h?'':","<g clip-path=\"url(#${id})\">${te?`<image href=\"${te}\" x=\"6\" y=\"5\" width=\"48\" height=\"42\" preserveAspectRatio=\"xMidYMid slice\"/>`:kitSvg(k,KIT_CF,-96,96,62)+KIT_CM.map(([m,A,B],i)=>kitManga(k,i,m,A,B,id+'m'+i,-.01)).join('')}${te||m0.r||m0.h?'':")
rep("function kitFrente(k){const id='kf'+(++figN),","function kitFrente(k){if(k.am)k={...k,m:null};const te=msTela(k),id='kf'+(++figN),")
rep("  return`${kitSvg(k,KIT_FR,-90,90,24,4)}${KIT_FM.map(([m,A,B],i)=>kitManga(k,i,m,A,B,id+i)).join('')}<path d=\"M101","  return`${te?`<image href=\"${te}\" x=\"-37\" y=\"156\" width=\"374\" height=\"327\" preserveAspectRatio=\"xMidYMid slice\"/>`:kitSvg(k,KIT_FR,-90,90,24,4)+KIT_FM.map(([m,A,B],i)=>kitManga(k,i,m,A,B,id+i)).join('')}<path d=\"M101")
rep("fill=\"${v}\"/>${m0.r?'':`<path d=\"M4 311","fill=\"${v}\"/>${te||m0.r?'':`<path d=\"M4 311")
rep("return kitCam(arq?KIT_ARQ:kitT(S.teams[tid]),","return kitCam(arq?KIT_ARQ:kitDe(tid),")
rep("  const T=S.teams[tid],K=kitT(T),a=K.a,b=K.b,k='fv'","  const T=S.teams[tid],K=kitDe(tid),a=K.a,b=K.b,k='fv'")
rep("k=arq&&t?KIT_ARQ:t?kitT(t):null","k=arq&&t?KIT_ARQ:t?kitDe(tid):null")
rep("const mjKit=t=>{const k=kitT(S.teams[t]);","const mjKit=(t,p)=>{const q=pvKits(p),k=q&&q[t]||kitT(S.teams[t]);")
n=s.count("mjKit(S.mc.club)");assert n>=2;s=s.replace("mjKit(S.mc.club)","mjKit(S.mc.club,p)");s=s.replace("mjKit(p.r)","mjKit(p.r,p)")
rep("function vPv(){\n","function vPv(){KH=pvKits(ui.pvf||pvA());try{return vPvK();}finally{KH=null;}}\nfunction vPvK(){\n")
rep("function pvFesteja(p,mio){\n","function pvFesteja(p,mio){KH=pvKits(p);try{pvFestejaK(p,mio);}finally{KH=null;}}\nfunction pvFestejaK(p,mio){\n")

# --- 4. los torneos ---------------------------------------------------------------------------------------------------------------
rep("poner(i,CU_COL[c.id]||CU_OT[k%4],l);","poner(i,msCol(c.id)||CU_COL[c.id]||CU_OT[k%4],l);")
rep("segm('liga',delPais.map(l=>[l.id,esc(l.name)]),ui.liga)","segm('liga',delPais.map(l=>[l.id,msLogo(l.id,'ch')+esc(l.name)]),ui.liga)")
rep("<div class=\"cab liga-cab\"><h1>${esc(d.name)}</h1>","<div class=\"cab liga-cab\"><h1>${msLogo(d.id)}${esc(d.name)}</h1>")
rep("  h+=`<div class=\"cab\"><h1>${esc(d.name)}</h1>`;","  h+=`<div class=\"cab\"><h1>${msLogo(d.id)}${esc(d.name)}</h1>`;")
rep("`<div class=\"campeon\">${icoCopa}<span class=\"cc-t\">","`<div class=\"campeon\"${msTono(d.id)}>${msLogo(d.id,'md')||icoCopa}<span class=\"cc-t\">")
rep("function vCuadro(clave,rondas,ver){","function vCuadro(clave,rondas,ver,cid){");rep("<div class=\"ll-f\">${LL_COPA}${w?","<div class=\"ll-f\">${cid?msCopa(cid):LL_COPA}${w?")
rep("gl:llGoles(m,m[0]===t.a?g:[g[1],g[0]])})}</div>`;}).join('');});\n}","gl:llGoles(m,m[0]===t.a?g:[g[1],g[0]])})}</div>`;}).join('');},id);\n}")
rep("`<header><h2>Portal de la fecha</h2>","`<header><h2>${msLogo(lid,'ch')}Portal de la fecha</h2>")
rep("<div class=\"pt-item\"><b>${esc(x.titulo)}</b>","<div class=\"pt-item\"><b>${x.cid?msLogo(x.cid,'ch'):''}${esc(x.titulo)}</b>")
rep("out.push({tipo:'copa',titulo,texto:txt.join(' '),equipos:[...new Set(eqs)].filter(Boolean),peso});","out.push({tipo:'copa',titulo,texto:txt.join(' '),equipos:[...new Set(eqs)].filter(Boolean),peso:peso+impP(cup.def),cid:id});")
rep("${textoFinal(cp.fin)}.`,equipos:[cp.champ,cp.sub],peso:70});","${textoFinal(cp.fin)}.`,equipos:[cp.champ,cp.sub],peso:70+impP(comp(cid)),cid});")
rep("<span class=\"heroe-tag\">Campeón de","<span class=\"heroe-tag\"${msCartel(fid)}>${msLogo(fid,'ch')}Campeón de")
rep("  const cps=Object.values(h.copas).filter(c=>!c.promo);\n","  const cps=impOrden(Object.keys(h.copas).filter(k=>!h.copas[k].promo)).map(k=>({...h.copas[k],id:k}));\n")
rep("<div class=\"copa-camp\">${icoCopa}<div>","<div class=\"copa-camp\"${msTono(c.id)}>${msLogo(c.id,'md')||icoCopa}<div>")
rep("aria-expanded=\"${!!ui.cajaPal}\"><span><small>","aria-expanded=\"${!!ui.cajaPal}\">${msLogo(cur,'md')}<span><small>")
rep("  const cols=[...new Set(filas.flatMap(f=>Object.keys(f.cp)))];\n","  const cols=impOrden([...new Set(filas.flatMap(f=>Object.keys(f.cp)))]);\n")
rep("`Fecha ${x.f}`}, ${esc(nomComp(x.c))}</h2><div class=\"mc-duelo\">","`Fecha ${x.f}`}, ${msLogo(x.c,'ch')}${esc(nomComp(x.c))}</h2><div class=\"mc-duelo\">")
# en la vitrina del club, los títulos de antes de los torneos propios
rep("  return['liga','copa',...S.comps.filter(mmCopa).map(c=>c.id),","  const V0=['liga','copa',...S.comps.filter(mmCopa).map(c=>c.id),")
i=s.index("'copaliga','segunda'].map(k=>{const v=+I[k]||0");j=s.index("\n",i);x=s[i:j];assert x.endswith(".join('');")
s=s[:i]+"'copaliga','segunda'];for(const c of S.comps)if(+I[c.id]&&!V0.includes(c.id)){V0.splice(-1,0,c.id);nom[c.id]=c.name;mias[c.id]=(T[c.id]||[]).length;}\n  return V0"+x[len("'copaliga','segunda']"):]+s[j:]
# la importancia
rep(".some(c=>c.def.p==='INT'&&c.teams&&c.teams.includes(id))?.82:.75",".some(c=>impO(c.def)>=4&&c.teams&&c.teams.includes(id))?.82:.75")
rep("(cl?1.35:c&&!int?.8:int?1.15:1)","(cl?1.35:c?impV(c.def,'gente',int?1.15:.8):1)")
rep("p[0]*(int?.035:.012)*","p[0]*impV(c.def,'ronda',int?.035:.012)*")
rep("p[0]*(c.def.p==='INT'?.13:.05),`Campeón, ${nomComp(cid)}`);d+=.05;","p[0]*impV(c.def,'camp',c.def.p==='INT'?.13:.05),`Campeón, ${nomComp(cid)}`);d+=impV(c.def,'hin',.05);")
rep("mcMover('premios',ecPremioLiga(e,pos,n)*(ca?1.4:1),","mcMover('premios',ecPremioLiga(e,pos,n)*impL(comp(Object.keys(h.ligas).find(k=>h.ligas[k]===l)))*(ca?1.4:1),")
rep("ecPremioLiga(e,p?p[0]:Math.min(S.mc.pide.pos,L.teams.length),L.teams.length)","ecPremioLiga(e,p?p[0]:Math.min(S.mc.pide.pos,L.teams.length),L.teams.length)*impL(L)")
rep("ecPremioLiga(e,Math.min(S.mc.pide.pos,l.teams.length),l.teams.length)","ecPremioLiga(e,Math.min(S.mc.pide.pos,l.teams.length),l.teams.length)*impL(l)")
rep("cop=Object.values(h.copas).filter(c=>c.champ===m.club).map(c=>c.name);\n","cop=Object.values(h.copas).filter(c=>c.champ===m.club).map(c=>c.name),cf=impGano(h,m.club);\n")
rep("+cop.length*15));","+(cf==null?cop.length:cf)*15));");rep("cop,b:m.bal.slice(),ok,pd:m.pide.t});","cop,b:m.bal.slice(),ok,pd:m.pide.t,...(cf==null?{}:{cf})});")
rep("m.his.reduce((s,h)=>s+h.cop.length*.2,0)","m.his.reduce((s,h)=>s+(h.cf==null?h.cop.length:h.cf)*.2,0)")
rep("(cop&&cop.def.p!=='INT'?2:0)","(cop&&impO(cop.def)<4?2:0)");rep("||!M.pu&&cop&&cop.def.p!=='INT'))P.ti=P.ch=1;","||!M.pu&&cop&&impO(cop.def)<4))P.ti=P.ch=1;")
rep(".sort((a,b)=>(b.p==='INT')-(a.p==='INT')).find(c=>{",".sort((a,b)=>impO(b)-impO(a)).find(c=>{")
rep("return C.find(c=>va(c,1))||C.find(c=>va(c,99))||null;}","if(C.some(impD))C.sort((a,b)=>impO(b)-impO(a));return C.find(c=>va(c,1))||C.find(c=>va(c,99))||null;}")
rep("Math.random()>(pe?.85:.45))","Math.random()>(pe?.85:.45)+(impD(comp(p.c))?(impD(comp(p.c))-3)*.12:0))")
# en qué parte del año se juega
rep("repartir(plan(c,ts.length).slots.length,se.L)","msFechas(plan(c,ts.length).slots.length,se.L,c.tramo)")

# --- 5. los clubes ----------------------------------------------------------------------------------------------------------------
rep("const mcCaja=t=>Math.max(1e5,Math.round(valorJug(t)*.12/5e4)*5e4);","const mcCaja=t=>{const v=Math.max(1e5,Math.round(valorJug(t)*.12/5e4)*5e4),f=S.teams[t].pf;return f?Math.max(1e5,Math.round(v*f)):v;};")
rep("T.cj=Math.round(valorJug(t)*.25)","T.cj=Math.round(valorJug(t)*.25*(T.pf||1))")
rep("T.cj=Math.min(total[t]*.35+2e5,(T.cj==null?total[t]*.2:T.cj*.8)+total[t]*.09+4e4);","T.cj=T.pf?Math.min((total[t]*.35+2e5)*T.pf,(T.cj==null?total[t]*.2*T.pf:T.cj*.8)+(total[t]*.09+4e4)*T.pf):Math.min(total[t]*.35+2e5,(T.cj==null?total[t]*.2:T.cj*.8)+total[t]*.09+4e4);")
rep("cap=+(T.info&&T.info.cap)||0;\n","cap=+(T.info&&T.info.cap)||0,hn=+(T.info&&T.info.hin)||0,yi=T.info&&T.info.ins||{};\n")
rep("if(cap)g=Math.min(g,cap*.9);\n","if(hn)g=hn;if(cap)g=Math.min(g,cap*(hn?1:.9));\n")
rep("ins[k]=v?Math.min(ecTope(k),v.ins[k]+(v.ob[k]?1:0)):ecEntre(","ins[k]=v?Math.min(ecTope(k),v.ins[k]+(v.ob[k]?1:0)):yi[k]||ecEntre(")
rep("return{n:nombreNuevo(S.teams[t].p,r),p:S.teams[t].p,e:48,","const I=S.teams[t].info;return{n:S.hist.length<2&&I&&I.dt||nombreNuevo(S.teams[t].p,r),p:S.teams[t].p,e:48,")
rep("<span><small>La directiva te pidió</small>","<span><small>${(S.teams[t].info||{}).pres?esc(S.teams[t].info.pres):'La directiva'} te pidió</small>")
rep("['Estadio',I.estadio?esc(I.estadio)+","['Técnico',I.dt&&!mcMio(id)&&S.hist.length<2?esc(I.dt):''],['Presidente',I.pres?esc(I.pres):''],['Socios',I.socios?mil(I.socios):''],['Estadio',I.estadio?esc(I.estadio)+")
rep("delete S.mcN;ui.mcn=null;ui.mcModo=false;ui.tab='mcSem';ui.eqPais=T.p;\n}","delete S.mcN;ui.mcn=null;ui.mcModo=false;ui.tab='mcSem';ui.eqPais=T.p;if(S.jug)msSueldos(t);\n}")

# --- 6. los jugadores -------------------------------------------------------------------------------------------------------------
rep("const valorJ=(j,tid)=>valorDe(j[5],j[6],edadJ(j),S.teams[tid]);","const valorJ=(j,tid)=>{const v=valorDe(j[5],j[6],edadJ(j),S.teams[tid]);return j[14]&&j[14].vf?v*j[14].vf:v;};")
rep("let a=j[11]?j[11]+L-1:2026+Math.floor(ctH(t,j,'f')*5);while(a<S.year)a+=L;return a","const x=jxC(j);let a=j[11]?j[11]+L-1:x&&x.con?x.con:2026+Math.floor(ctH(t,j,'f')*5);while(a<S.year)a+=L;return x&&x.con?a:a")
rep("function ctCl(t,j,v,fig){","function ctCl(t,j,v,fig){const x=jxC(j);if(x&&x.cl!=null)return x.cl;")
rep("const suCobra=(t,j)=>{const e=edadJ(j);","const suCobra=(t,j)=>{const e=edadJ(j),x=jxC(j);if(x&&x.su&&(!x.con||x.con>=S.year))return x.su;")
rep("car:hash(x.j[0])%16","car:carJ(x.j)");rep(":hash(j[0])%16}))(mcJ(q.k))",":carJ(j)}))(mcJ(q.k))")
rep("car=n=>hash(n)%16,","");rep("car:x.k===y?S.mj.c%16:car(x.j[0])","car:x.k===y?S.mj.c%16:carJ(x.j)");rep("num:j[1],car:car(j[0])})","num:j[1],car:carJ(j)})")
rep("function rnCara(j){","function rnCara(j){if(j[14]&&j[14].car!=null)return j[14].car;")
rep("(j[9]/100).toFixed(2).replace('.',',')+' m':''].filter(Boolean)","(j[9]/100).toFixed(2).replace('.',',')+' m':'',jxPie(j)].filter(Boolean)")

# --- 7. los ajustes ---------------------------------------------------------------------------------------------------------------
rep("gr:0,act:0,cam:5,","gr:0,act:0,cam:S.config.cambios||5,");rep("`Cambios, ${q===1?'queda 1':'quedan '+q} de 5`","`Cambios, ${q===1?'queda 1':'quedan '+q} de ${S.config.cambios||5}`")
rep("function mrcVentana(){\n","""function mrcVentana(){
  const q=S.config.mercado;if(q){const se=S.se,f=se.fecha,id=f<Math.round(se.L/2)?'a':'b',ab=!se.fin&&(q==='siempre'||f===0);
    return{ab,id,cierra:q==='siempre'?se.total+1:1,tx:q==='siempre'?ab?'Mercado abierto toda la temporada':'El mercado vuelve a abrir la próxima temporada.':ab?'Mercado abierto hasta que juegues la fecha 1':'El mercado ya cerró. Vuelve a abrir antes de la próxima temporada.'};}
""")

# --- 8. la entrada segura (mipaq.js) ----------------------------------------------------------------------------------------------
rep("cf.localia=F.localia;if(Object.keys(cf).length)pk.config=cf;","cf.localia=F.localia;msConfig(F,cf);if(Object.keys(cf).length)pk.config=cf;{const z=msFichas(o.fichas,pk.paises,p=>Mp.get(p));if(z){pk.fichas=z;for(const p in z)if(z[p].img&&!/^data:image\\//i.test(z[p].img)){delete z[p].img;A.sinImg++;if(!msVacio(z[p]))delete z[p];}}}")
rep("A={cortos:0,links:0,malas:0,sueltos:0}","A={cortos:0,links:0,malas:0,sueltos:0,sinImg:0}")
rep("ti[Mc.get(w)||w]=x;}if(z)r.tit=ti;","ti[Mc.get(w)||w]=x;}if(z)r.tit=ti;msInfo(I,r,T);{const a=msRopa(t.ropa),b=msKit2(t.k2);if(a)e.ropa=a;if(b)e.k2=b;for(const q of['tela','tela2'])if(typeof t[q]==='string'&&t[q]&&(q==='tela'||b)){if(/^data:image\\//i.test(t[q]))e[q]=t[q];else A.sinImg++;}}")
rep("    pk.competiciones.push(d);\n  }\n","    msComp(c,d);if(typeof c.logo==='string'&&c.logo){if(/^data:image\\//i.test(c.logo))d.logo=c.logo;else A.sinImg++;}\n    pk.competiciones.push(d);\n  }\n")
rep("  if(pu)r.push(pu);return r;\n}\n// un cupo","  const x=msJx(j[11],an);if(pu||x)r.push(pu);if(x)r.push(x);return r;\n}\n// un cupo")
rep("  const T=pk.equipos.filter(t=>t.escudo),M=new Map(),P={px:0,nuevas:0},L=[...new Set(T.map(t=>t.escudo))];","  const T=msImagenes(pk),M=new Map(),P={px:0,nuevas:0},L=[...new Set(T.map(([t,k])=>t[k]))];")
rep("  for(const t of T){const d=M.get(t.escudo);if(d)t.escudo=d;else{delete t.escudo;A.malas++;}}","  for(const[t,k]of T){const d=M.get(t[k]);if(d)t[k]=d;else{delete t[k];if(k==='escudo')A.malas++;else A.sinImg++;}}")
rep("const liv={...pk,equipos:pk.equipos.map(({escudo,...t})=>t)}","const liv={...pk,equipos:pk.equipos.map(({escudo,tela,tela2,...t})=>t),competiciones:pk.competiciones.map(({logo,...c})=>c),...(pk.fichas?{fichas:Object.fromEntries(Object.entries(pk.fichas).map(([p,{img,...f}])=>[p,f]))}:{})}")
rep("c(A.sueltos,","c(A.sinImg,'Una camiseta, un logo o una bandera no era una imagen válida: va el dibujo del juego.','# camisetas, logos o banderas no eran imágenes válidas: va el dibujo del juego.');c(A.sueltos,")
rep("for(const t of pk.equipos)if(t.escudo&&!(SEG_IMG.test(t.escudo)&&t.escudo.length<2e6))delete t.escudo;","for(const[t,k]of msImagenes(pk))if(!(SEG_IMG.test(t[k])&&t[k].length<2e6))delete t[k];")

# --- 9. el creador (micreador.js) -------------------------------------------------------------------------------------------------
rep("orden cuando fuentes efecto sin inicio cada'.split(' ')","orden cuando fuentes efecto sin inicio cada logo col metal imp tramo'.split(' ')")
rep("  if(!pu)r[10]=puDe(r.slice(0,10));return r;\n","  if(!pu)r[10]=puDe(r.slice(0,10));const x=msJx(j[11],an);if(x)r.push(x);return r;\n")
rep("H[k]=clone(pk[k]);H.clasicos=","H[k]=clone(pk[k]);{const z=msFichas(pk.fichas,H.paises);if(z)H.fichas=z;for(const p in z||{})if(z[p].img&&!SEG_IMG.test(z[p].img))delete z[p].img;}H.clasicos=")
rep("if(Object.keys(i).length)t.info=i;\n","msInfo(I,i,cdpTx);{const a=msRopa(e.ropa),b=msKit2(e.k2);if(a)t.ropa=a;if(b)t.k2=b;for(const q of['tela','tela2'])if(typeof e[q]==='string'&&SEG_IMG.test(e[q])&&(q==='tela'||b))t[q]=e[q];}if(Object.keys(i).length)t.info=i;\n")
rep("for(const k of CDP_KC)if(c[k]!=null)o[k]=clone(c[k]);","for(const k of CDP_KC)if(c[k]!=null)o[k]=clone(c[k]);for(const k of['logo','col','metal','imp','tramo'])delete o[k];msComp(c,o);if(typeof c.logo==='string'&&SEG_IMG.test(c.logo))o.logo=c.logo;")
rep("return{e,a,b,c:c?'#'+c:e==='j'?b:figLum(b)>.5?'#16244A':'#F2F4F8',m:null,sh:e==='l'?b:A,so:a};}","return msViste({e,a,b,c:c?'#'+c:e==='j'?b:figLum(b)>.5?'#16244A':'#F2F4F8',m:null,sh:e==='l'?b:A,so:a,...(t.tela?{te:t.tela}:{})},t.ropa);}")
rep("kit:cdpKit({...t,k:e+","kit:cdpKit({...t,tela:null,k:e+")
rep("function cdpInventa(t){const L=plantelInventado({...t},CDP.p.H.anio).map(j=>j.slice());","function cdpInventa(t){const L=msCon(CDP.p.H,()=>plantelInventado({...t},CDP.p.H.anio)).map(j=>j.slice());")
rep("mm=typeof mmZona==='function'&&MM_C[p]?p:","pn=((CDP.p.H.fichas||{})[p]||{}).nom||p,mm=typeof mmZona==='function'&&MM_C[pn]?pn:")
rep("cdpTx(nombreNuevo(j[3]),CDP_LIM.jugador)","cdpTx(msCon(CDP.p.H,()=>nombreNuevo(j[3])),CDP_LIM.jugador)");rep("cdpTx(nombreNuevo(t.p),CDP_LIM.jugador)","cdpTx(msCon(CDP.p.H,()=>nombreNuevo(t.p)),CDP_LIM.jugador)")
rep("if(ca)cdpPE(t,'info',Object.keys(I).length?I:null);","{const q=msClubCdp(t,c,I);if(q&&q.mal)return q;if(q)ca=1;}if(ca)cdpPE(t,'info',Object.keys(I).length?I:null);")
rep("for(const k of['c1','c2','k','escudo'])cdpPE(d,k,t[k]);","for(const k of['c1','c2','k','escudo','ropa','k2','tela','tela2'])cdpPE(d,k,t[k]);")
rep("if(c.nac!=null&&/^[A-Z]{3}$/.test(c.nac))r[3]=c.nac;return r;}","if(c.nac!=null&&/^[A-Z]{3}$/.test(c.nac))r[3]=c.nac;return msJugCdp(r,c);}")
rep("v?v[9]:null,pu]);i++;}","v?v[9]:null,pu,...(v&&v[11]?[v[11]]:[])]);i++;}")
rep("cdpPC(o,'p',c.p);}\n  if(o.type==='liga'){","cdpPC(o,'p',c.p);}{const q=msCompCdp(o,c);if(q)return q;}\n  if(o.type==='liga'){")
rep("return cdpMal('Tiene que quedar al menos un país.');cdpPH('paises',o);","return cdpMal('Tiene que quedar al menos un país.');cdpPH('paises',o);if(P.H.fichas&&P.H.fichas[k]){const F={...P.H.fichas};delete F[k];cdpPH('fichas',msVacio(F));}")
rep("filter(([k])=>pp.has(k))),continentes:","filter(([k])=>pp.has(k))),fichas:pk.fichas?Object.fromEntries(Object.entries(pk.fichas).filter(([k])=>pp.has(k))):undefined,continentes:")
rep("for(const k of['k','s','escudo','loc','filial','info','pl'])if(t[k]!=null)e[k]=t[k];","for(const k of['k','s','escudo','loc','filial','info','pl','ropa','k2','tela','tela2'])if(t[k]!=null)e[k]=t[k];")
rep("for(const k of['continentes','config','campeones','previas'])if(H[k])o[k]=H[k];return o;}","for(const k of['continentes','config','campeones','previas','fichas'])if(H[k])o[k]=H[k];return o;}")
rep("n+=60+(c.teams||[]).length*2;return Math.round(n);}","n+=60+(c.teams||[]).length*2;return Math.round(n+msPesa(P,.77));}");rep("(c.etapas||[]).length*90;return n;}","(c.etapas||[]).length*90;return n+msPesa(CDP.p,1);}")
rep("if(pr)di('ev','mal',`${t.n}: parece haber ${pr}`,a);","if(pr)di('ev','mal',`${t.n}: parece haber ${pr}`,a);msRevisa(t,a,di);")
rep("for(const t of pk.equipos)delete t.escudo;S=estadoDesdePack(pk);","for(const[t,k]of msImagenes(pk))delete t[k];S=estadoDesdePack(pk);")
open(f,'w',encoding='utf-8',newline='').write(s);print('más datos ok',len(s))
