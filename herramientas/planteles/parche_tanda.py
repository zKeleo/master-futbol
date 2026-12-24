# La tanda de penales (mitanda.js/css) y el resultado de los penales a la vista. Va después de parche_kit.py
f='/home/claude/master-futbol/index.html';s=open(f).read();R='/home/claude/scripts/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("function vPvFin(p,t){",open(R+'mitanda.js').read()+"function vPvFin(p,t){")
rep("ui.pvf=pvCierra();sonFinal();","ui.pvf=pvCierra();tnAbre();sonFinal();",3)
rep("if(p.st==='fin')return S.mj&&","if(p.st==='fin')return tnVa()?vTanda(p):S.mj&&")
rep("mjFijo();mjMonta();pvTic();","mjFijo();mjMonta();tnMonta();pvTic();")
# el grito de campeón espera a que termine la tanda
rep("son('pito3');if(p&&p.c&&","son('pito3');if(p&&p.c&&!tnVa()&&")
rep("if(a==='pvSeg'){","if(a==='pvTn'){const q=ui.pvf;if(q&&q.tn){q.tn.ok=1;if(!q.tn.so&&/^¡Campeones/.test(pvCopa(q))){son('campeon');sonCalla(10);}}return true;}if(a==='pvSeg'){")
# el marcador del final
rep("p.st==='fin'?'Final':","p.st==='fin'?p.tn?`${(p.loc?p.tn.pen:[p.tn.pen[1],p.tn.pen[0]]).join(' - ')} en penales`:'Final':")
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
