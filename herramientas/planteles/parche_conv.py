# Mi club: la energía que importa y la pantalla de los convocados (miconv.js y miconv.css). Va después de parche_sonido.py.
# Mi jugador comparte el motor pero no estas cuentas: todo lo que cambia pregunta antes por S.mj.
f='/home/claude/master-futbol/index.html';s=open(f).read();R='/home/claude/scripts/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
js=open(R+'miconv.js').read()
for k,v in {'EN_TI_':'83','EN_K_':'-0.7','EN_ROTA_':'58'}.items(): js=js.replace(k,v)
i=s.index("/* ---------- Mi jugador ----------");s=s[:i]+js+"\n"+s[i:]
# --- cuánto rinde según la energía ---
rep("return j[5]-q-Math.max(0,75-e)/6;}","return j[5]-q-(S.mj?Math.max(0,75-e)/6:enPesa(e));}")
rep("(j,c)=>mcRinde(j,c)-(mcEn(jk(j))<45?20:0),on.map(k=>k&&mcJ(k)));","enVale,on.map(k=>k&&mcJ(k)));")
# --- el partido: gasta de verdad, y lo que se ve es lo que queda ---
rep("p.pi[k]=!j?1:(10+mcPiernas()","p.pi[k]=!j?1:!S.mj?enGasta(j):(10+mcPiernas()")
rep("pvPiernas=(p,k)=>Math.max(6,","pvPiernas=(p,k)=>!S.mj?Math.round(enAhora(p,k)):Math.max(6,")
rep("p.r0[i]-pvDes(p.km[k])-(p.les.includes(k)?12:0);});\n","p.r0[i]-(S.mj?pvDes(p.km[k]):enCae(p,k))-(p.les.includes(k)?12:0);});\n  if(!S.mj)return s/Math.max(1,n)+Math.max(-1,(mcQuimica()-6)*.35)+enNorma(pvTk(p));\n")
rep("/90*ecMedico()*(mcEn(k)<60?2:1))return;","/90*ecMedico()*(S.mj?mcEn(k)<60?2:1:1+Math.max(0,50-enAhora(p,k))/15))return;")
rep("m.en[k]=Math.max(20,Math.round(mcEn(k)-(10+mcPiernas()+mcPiernasT()+Math.random()*4","m.en[k]=!S.mj?Math.max(5,Math.round(mcEn(k)-EN_90*(p.km[k]||p.pi[k]*mi)/EN_MIN)):Math.max(20,Math.round(mcEn(k)-(10+mcPiernas()+mcPiernasT()+Math.random()*4")
rep("Math.round(92-31*p.min/90),' %'));}","Math.round(S.mj?92-31*p.min/90:EN_TI-EN_90*p.min/EN_MIN),' %'));}")
# --- entre partido y partido ---
rep("m.en[k]=Math.min(100,m.en[k]+(edadJ(j)>32?10:11));","m.en[k]=Math.min(100,S.mj?m.en[k]+(edadJ(j)>32?10:11):Math.round(m.en[k]+enDescansa(j,m.en[k])));")
rep("const ecDescanso=n=>(n-1)*.5,","const ecDescanso=n=>(n-1)*.8,")
rep("m.en[k]=Math.min(100,m.en[k]+x);if","m.en[k]=Math.min(100,Math.round(m.en[k]+x));if")
i=s.index("fis:()=>`Recuperan ${String(11+ecDescanso(n))");j=s.index("}[k]();",i);s=s[:i]+"fis:()=>`Un titular llega con ${Math.round(100-(EN_90*.55-6-ecDescanso(n))/.45)} de energía`"+s[j:]
# --- el ayudante ---
i=s.index("  // el ayudante saca solo al que ya no da más");j=s.index("\nfunction mcDespues(){",i);s=s[:i]+"  mcRota();mcBco();}"+s[j:]
rep("m.on[i]=k;m.nov.push({k:'vuelve',j:k,s});","m.on[i]=k;bcoTrueque(k,s);m.nov.push({k:'vuelve',j:k,s});")
rep("if(k!==m.on[i]&&m.on[i]&&k)mcFalta(i,m.on[i],k);});else m.fal=[];","if(k!==m.on[i]&&m.on[i]&&k){mcFalta(i,m.on[i],k);bcoTrueque(k,m.on[i]);}});else m.fal=[];")
rep("va=(i)=>p.r0[i]-pvDes(p.km[p.on[i]]);","va=(i)=>p.r0[i]-enCae(p,p.on[i]);")
rep("const g=mcRinde(j,sl[i][0])-va(i);","const g=mcRinde(j,sl[i][3])-va(i);") # con la letra de la línea daba NaN y no refrescaba a nadie
# --- el banco: en el partido solo entran los convocados ---
rep("const m=S.mc;if(m.on.some(k=>k&&mcNo(k)))mcMejores(true);const loc=","const m=S.mc;if(m.on.some(k=>k&&mcNo(k)))mcMejores(true);mcBco();const loc=")
rep("ini:m.on.filter(Boolean),en:{},","ini:m.on.filter(Boolean),bco:S.mj?null:m.bco.slice(),en:{},")
rep("pvBanco=(p,pu)=>mcL().filter(j=>p.en[jk(j)]==null&&","pvBanco=(p,pu)=>mcL().filter(j=>p.en[jk(j)]==null&&(!p.bco||p.bco.includes(jk(j)))&&")
# --- liga y copa en la misma fecha ---
rep("i=cup?cup.fechas.indexOf(f):-1;if(i<0)return;PV_C=id;","i=cup?cup.fechas.indexOf(f):-1;if(i<0)return;PV_C=id;if(mias.includes(id)&&(mias[0]!==id||enLiga)){enEntre();mcAntes();}")
rep("CU_HOY.push(id);}while(","CU_HOY.push(id);if(S.mc&&!paso&&se.cop.length)enEntre();}while(")
rep("if(se.fin)return;CU_HOY=null;","if(se.fin)return;CU_HOY=null;let mias=[],enLiga=false;")
rep("x=S.mc&&mcProx()[0],f=++se.fecha;","x=S.mc&&mcProx()[0],f=++se.fecha;if(S.mc&&!S.mj&&x&&x.f===f){const X=X0.filter(q=>q.f===f).map(q=>q.c);enLiga=X.some(c=>se.ligas[c]);mias=X.filter(c=>se.copas[c]&&!ap.includes(c));}")
rep("    const ap=paso?copasAparte(se.fecha+1):[],","    const ap=paso?copasAparte(se.fecha+1):[],X0=S.mc&&!S.mj?mcProx():[],")
rep("if(ap.length){se.cop=ap;if(S.mc){","if(ap.length){se.cop=ap;if(S.mc){enEntre();")
rep("if(se.cop.length){if(S.mc)mcVuelven();return;}","if(se.cop.length){if(S.mc){enEntre();mcVuelven();}return;}")
# --- la pantalla ---
rep("[['once','Los once'],","[['once','Los convocados'],")
i=s.index("  if(t==='once')return vEstTabs(");j=s.index("\n",i);s=s[:i]+"  if(t==='once')return vCvCab()+cvCon(vMcConv);"+s[j:]
i=s.index("function vMcEq(){");j=s.index("\n}\n",i)+3;s=s[:i]+s[j:]
rep("const jugNom=(j,can)=>","const jugNom=j=>");rep("${can?' cans':''}","");s=s.replace("jugNom(j,false)","jugNom(j)")
i=s.index("    case'mcJu':{");j=s.index("    case'mcAuto':",i);k=s.index("\n",j);mid=s[i:j]
a=mid.index("    case'mcSup'");b=mid.index("\n",mid.index("    case'mcFor'"));mid2="    case'mcJu':cvToca(+v);break;\n    case'mcSup':cvToca(v);break;\n    case'mcFor':cvForma(v);guardar();break;\n    case'cvFor':ui.cvF=!ui.cvF;ui.cvN='';break;\n    case'cvPag':ui.cvP=(ui.cvP||0)+1;break;"
s=s[:i]+mid2+mid[b:]+"    case'mcAuto':cvArma();guardar();break;"+s[k:]
rep("case'mcCambiar':ui.mcSel=+v;","case'mcCambiar':ui.mcSel=+v;ui.cvN='';")
rep("case'estT':ui.estT=v;ui.estI=false;ui.mcSel=null;","case'estT':ui.estT=v;ui.estI=false;ui.mcSel=null;ui.cvN='';ui.cvF=false;")
rep("mcJ(k)&&mcEn(k)<68).sort(","mcJ(k)&&mcEn(k)<60).sort(");rep("${esc(k.split('|')[0])} está cansado</span>","${esc(k.split('|')[0])} está ${enTx(mcEn(k))}</span>")
# --- la barrita en todos lados ---
rep("""<u class="ener"><s class="${e<62?'ba':''}" style="width:${e}%"></s></u>${p.am[k]?""","${enBar(e)}${p.am[k]?")
rep("""`<u class="ener"><s style="width:${Math.round(mcEn(k))}%"></s></u>`""","enBar(mcEn(k))")
rep("s.style.width=e+'%';s.classList.toggle('ba',e<62);","s.style.width=e+'%';s.className=enCl(e);s.parentNode.setAttribute('aria-label',`Energía ${enN(e)} de 100, ${enTx(e)}`);")
rep("p.loc?L[i][1]:100-L[i][1],30):'')","p.loc?L[i][1]:100-L[i][1],30,pvEner(p,k)):'')")
rep("""${sa?'<small>Sale</small>':''}</span><b class="nv""","""${sa?'<small>Sale</small>':''}${enBar(sa?pvPiernas(p,k):mcEn(k))}</span><b class="nv""")
rep("""style="left:${L[i][0]}%;top:${L[i][1]}%" data-act="pvS\"""","""style="left:${cvX(L[i][0])};top:${L[i][1]}%" data-act="pvS\"""")
# en los cambios, el número de los que están jugando es el de ahora, con el cansancio encima
rep("+jugNv(Math.round(mcRinde(j,sl[i][3])))+puFuera(j,sl[i][3]):X.vac","+jugNv(Math.round(mcRinde(j,sl[i][3])-(S.mj?0:enCae(p,k))))+puFuera(j,sl[i][3]):X.vac")
# --- estilos ---
rep(".ju .cans{color:#FFD08A;padding-bottom:2px;background:linear-gradient(#FFB25B,#FFB25B) bottom/100% 1.5px no-repeat}","");rep(".ju .cans{color:#FFD7A0}","")
rep(".ener s{display:block;height:3px;background:#90E6A2}",".ener s{display:block;height:100%;background:var(--sube)}");rep(".ener s.ba{background:#FFB25B}",".ener s.c{background:#F2C230}.ener s.f{background:var(--baja)}")
i=s.index("</style>");s=s[:i]+open(R+'miconv.css').read()+s[i:]
open(f,'w').write(s);print('convocados y energía ok')
