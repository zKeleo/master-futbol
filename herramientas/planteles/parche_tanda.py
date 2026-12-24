# La tanda de penales (mitanda.js/css) y el resultado de los penales a la vista. Va después de parche_kit.py
f='/home/claude/master-futbol/index.html';s=open(f).read();R='/home/claude/scripts/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("function vPvFin(p,t){",open(R+'mitanda.js').read()+"function vPvFin(p,t){")
rep("ui.pvf=pvCierra();sonFinal();","pvTermina();",3)
rep("if(p.st==='fin')return S.mj&&","if(p.st==='fin')return tnVa()?vTanda(p):S.mj&&")
rep("mjFijo();mjMonta();pvTic();","mjFijo();mjMonta();tnMonta();pvTic();")
# el grito de campeón espera a que termine la tanda
rep("son('pito3');if(p&&p.c&&","son('pito3');if(p&&p.c&&!tnVa()&&")
rep("if(a==='pvSeg'){","if(a==='pvTn'){if(!ui.pvf&&p&&p.tj)tjCierra(p);const q=ui.pvf;if(q&&q.tn){q.tn.ok=1;if(!q.tn.so&&/^¡Campeones/.test(pvCopa(q))){son('campeon');sonCalla(10);}}return true;}if(a==='pvSeg'){")
# en los playoffs por etapas la frase del final sale de la tanda
i=s.index("function pvCopa(p){");j=s.index("\n}",i);k=s[i:j];assert k.rstrip().endswith("return'';")and k.count("if(!c)return'';")==1
s=s[:i]+k.replace("if(!c)return'';","if(!c)return p.tn?tnTx(p):'';")[:-len("return'';")]+"return p.tn?tnTx(p):'';"+s[j:]
# el marcador del final
rep("p.st==='fin'?'Final':","p.st==='fin'?p.tn?`${(p.loc?p.tn.pen:[p.tn.pen[1],p.tn.pen[0]]).join(' - ')} en penales`:'Final':")
# el resultado de la tanda que se jugó manda
rep("function penales(a,b){return","function penales(a,b){const p=PV_H[0],m=S.mc&&S.mc.club;if(p&&p.tp&&(a===m&&b===p.r||b===m&&a===p.r)){const q=a===m?p.tp:[p.tp[1],p.tp[0]];return{w:q[0]>q[1]?a:b,pen:q.slice()};}return")
rep("else{const pa=.5+(S.teams[t.a].lv-S.teams[t.b].lv)/400,ga1=Math.random()<pa;let x=3+Math.floor(Math.random()*3),y=x-1-Math.floor(Math.random()*2);t.w=ga1?t.a:t.b;t.pen=ga1?[x,Math.max(0,y)]:[Math.max(0,y),x];}","else Object.assign(t,penales(t.a,t.b));")
rep("x.pen=ci.rp.pen=ciPen()","x.pen=ci.rp.pen=x.tp||ciPen()");rep("{x.pen=ciPen();[f[4]","{x.pen=x.tp||ciPen();[f[4]")
rep("  x.res=[p.gm,p.gr];x.g=","  x.res=[p.gm,p.gr];x.tp=p.tp||null;x.g=")
# mientras se juega la tanda el reloj del partido no hace nada
rep("function pvTic(ms=0){","function pvTic(ms=0){\n  if(tnVa())return;")
# en una serie al mejor de varios, cada partido empatado también tiene sus penales
rep("g[0]!==g[1]?(g[0]>g[1]?t.a:t.b):penales(t.a,t.b).w;","g[0]!==g[1]?(g[0]>g[1]?t.a:t.b):(q=>(t.pu=q.pen,q.w))(penales(t.a,t.b));")
# las llaves: los penales al lado del resultado
rep("j?m[2]+' – '+m[3]:'vs'}</div>","j?m[2]+' – '+m[3]+(o.pen?`<small>${o.pen[0]} – ${o.pen[1]} pen.</small>`:''):'vs'}</div>")
i=s.index("function vCopa") if "function vCopa" in s else 0
a="${partido(m,{gl:llGoles(m,m[0]===t.a?g:[";rep(a,"${partido(m,{pen:t.pen&&k===t.legs.length-1?m[0]===t.a?t.pen:[t.pen[1],t.pen[0]]:null,gl:llGoles(m,m[0]===t.a?g:[")
a="${partido(m,{gl:llGoles(m,goles(cid,'',m[0],m[1],m[2]";rep(a,"${partido(m,{pen:t.pen&&t.w&&k===ro.n-1&&ro.n<3?m[0]===t.a?t.pen:[t.pen[1],t.pen[0]]:null,gl:llGoles(m,goles(cid,'',m[0],m[1],m[2]")
# se baja la animación antes de que haga falta
rep("m.pv=pvCon(()=>pvNuevo(x.c,x.h,x.a,x.n));}","m.pv=pvCon(()=>pvNuevo(x.c,x.h,x.a,x.n));if(S.se.copas[x.c])mjCarga();}")
i=s.index("</style>");s=s[:i]+open(R+'mitanda.css').read()+s[i:]
open(f,'w').write(s);print('tanda ok')
