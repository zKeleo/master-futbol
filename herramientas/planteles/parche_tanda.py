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
# --- el penal en medio del partido, y nunca dos goles en el mismo minuto ---
rep("// un minuto de partido. solo:",open(R+'mipenal.js').read()+"// un minuto de partido. solo:")
rep("{D:1,M:3,A:2.2}[sl[i][0]]):null;p.gm++;","{D:1,M:3,A:2.2}[sl[i][0]]):null;if(peSale(p,0,'gol',x))r='pen';else{p.gm++;")
rep(".replace('X',`<b>${pvAp(x[0])}</b>`));r='gol';}",".replace('X',`<b>${pvAp(x[0])}</b>`));r='gol';}}")
rep("{const x=mios(pvW);p.ti[0]++;p.ar[0]++;if(x&&az()<.9){","{const x=mios(pvW);if(peSale(p,0,'at',x))r='pen';else{p.ti[0]++;p.ar[0]++;}if(r!=='pen'&&x&&az()<.9){")
rep("{const x=mios(pvW);p.ti[0]++;if(x&&az()<.5){","{const x=mios(pvW);if(peSale(p,0,'ti',x))r='pen';else p.ti[0]++;if(r!=='pen'&&x&&az()<.5){")
rep("if(az()<c*w&&p.gr<9){let x=suyo(o=>o.w);","const rg=(az()<c*w||p.pd)&&p.gr<9;if(rg&&(r==='gol'||r==='pen')){p.pd=1;if(ex&&p.xt>=p.ag)p.ag++;}\n  else if(rg){p.pd=0;let x=suyo(o=>o.w);")
rep("if(!x)x={x:0,j:[P[0].n,0,'A',S.teams[p.r].p]};p.gr++;","if(!x)x={x:0,j:[P[0].n,0,'A',S.teams[p.r].p]};if(peSale(p,1,'gol',x))r='pen';else{p.gr++;")
rep("pvDi(p,'gol',1,tx('golr',ap(x)));r='golr';}","pvDi(p,'gol',1,tx('golr',ap(x)));r='golr';}}")
rep("{const x=suyo(o=>o.w);p.ti[1]++;p.ar[1]++;if(x&&az()<.9){","{const x=suyo(o=>o.w),pe=peSale(p,1,'at',x);if(pe)r='pen';else{p.ti[1]++;p.ar[1]++;}if(!pe&&x&&az()<.9){")
rep("{const x=suyo(o=>o.w);p.ti[1]++;if(x&&az()<.5){","{const x=suyo(o=>o.w),pe=peSale(p,1,'ti',x);if(pe)r='pen';else p.ti[1]++;if(!pe&&x&&az()<.5){")
# el reloj: en Mi club
rep("const n=p.ev.length,g0=p.gm,g1=p.gr;let r=pvCon(()=>pvMin(p));","const n=p.ev.length,g0=p.gm,g1=p.gr;p.mira=1;let r;try{r=pvCon(()=>pvMin(p));}finally{delete p.mira;}\n    const sig=pe=>{if(r==='pen')r='';")
rep("if(gl)sonPasa(gl==='gol'?'gol':'contra');else sonMinuto(p,n);\n    if(gl&&","if(!pe)gl?sonPasa(gl==='gol'?'gol':'contra'):sonMinuto(p,n);\n    if(gl&&")
rep("    pvPinta(p,n,r);pvTic(de);},PV_MS+ms);","    pvPinta(p,n,r);pvTic(de);};\n    if(p.pe){guardarYa();peVe(p,()=>{if(pvA()===p&&$('.ptd.viv'))sig(1);});}else sig(0);},PV_MS+ms);")
rep("!ui.pvc&&!!$('.ptd.viv');sonFondo();if(!va)return;","!ui.pvc&&!!$('.ptd.viv');sonFondo();if(!va||peEn())return;if(p.pe){peVe(p,()=>{render();});return;}")
# y en Mi jugador
rep("g0=p.gm,g1=p.gr;let r=pvCon(()=>mjMin(p));if(r!=='jug'","g0=p.gm,g1=p.gr;p.mira=1;let r;try{r=pvCon(()=>mjMin(p));}finally{delete p.mira;}\n    const sig=pe=>{if(r==='pen')r='';if(r!=='jug'")
rep("if(r==='gol'||r==='golr')sonPasa(r==='gol'?'gol':'contra');else sonMinuto(p,n);\n    if(p.st","if(!pe)r==='gol'||r==='golr'?sonPasa(r==='gol'?'gol':'contra'):sonMinuto(p,n);\n    if(p.st")
rep("pvPinta(p,n,r);mjTic(de);},PV_MS+ms);","pvPinta(p,n,r);mjTic(de);};\n    if(p.pe){guardarYa();peVe(p,()=>{if(pvA()===p&&$('.ptd.viv'))sig(1);});}else sig(0);},PV_MS+ms);")
rep("va=!!p&&p.st==='viv'&&!p.pa&&!!$('.ptd.viv');sonFondo();if(!va)return;","va=!!p&&p.st==='viv'&&!p.pa&&!!$('.ptd.viv');sonFondo();if(!va||peEn())return;if(p.pe){peVe(p,()=>{render();});return;}")
# ir al final con un penal pendiente: se anota lo que iba a pasar
rep("function pvSolo(p){","function pvSolo(p){if(p.pe){if(PE_X){PE_X.ya=1;try{Jugadas.tandaSaca();PE_X.el.remove();}catch(e){}PE_X=null;}pvCon(()=>peAnota(p));}")
i=s.index("</style>");s=s[:i]+open(R+'mitanda.css').read()+s[i:]
open(f,'w').write(s);print('tanda ok')
