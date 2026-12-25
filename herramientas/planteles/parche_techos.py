# Que el mundo siga parecido cuando se retiran los de verdad: arqueros y defensas no pasan a ser los mejores, las promesas llegan y siempre hay algún fenómeno.
import sys
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("function mercadoJugadores(antes){","""// en los planteles de verdad los de arriba tienen más nivel que los de atrás; medido en los 1634 clubes (mide_lin.js)
const LINEA={P:-2.4,D:-2.1,M:1.5,A:2.4},linOb=(p,ob)=>ob+LINEA[p]*Math.max(.4,Math.min(1,(ob-40)/28));
function mercadoJugadores(antes){""")
# crecer: al que le falta mucho y promete de verdad, crece más rápido
rep("(j[6]-j[5]>14?2:1)*(j[5]>=88?.8:1)","(j[6]>=(j[6]-j[5]>14?83:@T@)?1+(j[6]-j[5])*@G@:j[6]-j[5]>14?2:1)*(j[5]>=88?.8:1)")
# comprar: cada línea apunta a lo suyo
rep("f=ob-(x.reduce((a,b)=>a+b,0)+(ONCE[p]-x.length)*(ob-12))/ONCE[p]+az()*3;","f=linOb(p,ob)-(x.reduce((a,b)=>a+b,0)+(ONCE[p]-x.length)*(ob-12))/ONCE[p]+az()*3;")
rep("const lv=Math.round(ob-1.5+az()*(4+Math.max(0,dif)))","const lv=Math.round(linOb(pu,ob)-1.5+az()*(4+Math.max(0,dif)))")
# el trabajo del año, línea por línea
rep("const g=mcMio(t)&&!S.mj?0:ob-fuerzaJ(L),a=Math.sign(g)*Math.min(Math.abs(g)*.6,2.2);for(const j of L){if(j[13])continue;const d=","const g=mcMio(t)&&!S.mj?0:ob-fuerzaJ(L),aL={};for(const p in ONCE){const x=L.filter(j=>j[2]===p).map(j=>j[5]).sort((a,b)=>b-a).slice(0,ONCE[p]),q=g&&x.length?g*.5+(linOb(p,ob)-x.reduce((a,b)=>a+b,0)/x.length)*.5:0;aL[p]=Math.sign(q)*Math.min(Math.abs(q)*.6,2.2);}for(const j of L){if(j[13])continue;const a=aL[j[2]]*(aL[j[2]]<0&&j[6]>=@T@&&edadJ(j)<27?.3:1),d=")
rep("d=Math.floor((a>0&&(j[5]>=88||edadJ(j)>=31)?a*.25:a)+az())","d=Math.floor((a>0?a*(j[5]>=88||edadJ(j)>=31?.25:j[5]>=85?@W@:1):a)+az())")
# los que nacen
rep("ob+=ca;const e=17+","ob=linOb(p,ob)+ca;const e=17+")
rep("Math.random()<.012*(1+ca*.5)","Math.random()<@J@*(1+ca*.5)")
rep("if(joya)te=Math.max(te,81+Math.random()*15);if(te>90)te=90+(te-90)*.75;\n  L.push(","if(joya)te=Math.max(te,80+15*Math.pow(Math.random(),@E@));if(te>90)te=90+(te-90)*.75;if(joya&&Math.random()<@F@)te=94+Math.random()*3; // uno de esos que salen cada tanto\n  L.push(")
rep("joya?Math.max(lv,Math.min(68,lv+4)):lv,","joya?Math.max(lv,Math.round(Math.min(72,te-@L@+Math.random()*7))):lv,")
# a los que ya están muy arriba el techo se les corre menos: si no, con los años se juntan demasiados de 90
rep("if(e>=22&&e<=26&&x<.09*bien)","if(e>=22&&e<=26&&x<.09*bien*(j[6]>=85?@C@:1))")
V=dict(a.split('=') for a in sys.argv[2:])
for k,d in dict(G='.09',J='.004',E='1.3',F='.2',L='29',T='90',C='.4',W='.6').items():s=s.replace('@'+k+'@',V.get(k,d))
open(f,'w').write(s);print('techos ok')
