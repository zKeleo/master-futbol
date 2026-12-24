# Las dos temporadas anteriores de las ligas con promedios: {liga:{año:{club:[puntos,partidos]}}}. 2025 y 2026, terminadas (Colombia, a una fecha del final del descenso)
import json
T={t['id']:t['n'] for t in json.load(open('/home/claude/pq/sudamerica.json'))['equipos']};O={'uru1':{2025:{},2026:{}},'arg1':{2025:{},2026:{}},'par1':{2025:{},2026:{}},'col1':{2025:{},2026:{}}}
u25=dict(t1=78,t2=79,t3=65,t5=53,t6=49,t11=61,t4=61,t7=55,t10=49,t12=46,t9=31,t8=43,t14=39)
tot=dict(t1=147,t2=141,t3=127,t13=63,t5=117,t6=114,t4=104,t11=102,t15=49,t7=95,t16=44,t12=88,t9=88,t10=87,t8=76,t14=76)
for k,v in tot.items():
    if k in u25:O['uru1'][2025][k]=[u25[k],37]
    O['uru1'][2026][k]=[v-u25.get(k,0),37]
A="t32 62 63|t31 53 55|t37 66 62|t39 57 60|t35 40 56|t40 50 50|t33 53 36|t38 47 47|t42 47 44|t34 42 47|t54 43 57|t36 34 39|t49 49 47|t45 38 47|t47 38 57|t51 34 55|t50 39 42|t41 51 41|t43 37 49|t59 - 41|t48 35 36|t44 49 39|t57 52 23|t46 33 38|t53 34 32|t55 42 27|t56 35 40|t52 35 33|t58 33 19|t60 - 14"
for x in A.split('|'):
    k,a,b=x.split();a!='-' and O['arg1'][2025].__setitem__(k,[int(a),32]);O['arg1'][2026][k]=[int(b),32]
P="t121 59 49+51|t122 85 69|t123 70 31+40|t124 83 65|t125 60 39+41|t127 67 67|t131 59 28+20|t128 51 22+31|t129 48 33+23|t126 47 20+25|t132 - 23+17|t249 - 15+15"
for x in P.split('|'):
    k,a,b=x.split();a!='-' and O['par1'][2025].__setitem__(k,[int(a),44]);O['par1'][2026][k]=[eval(b),44]
C="t282 - 31 36|t166 36 33 36|t281 - 37 35|t164 58 35 36|t162 24 48 36|t167 45 42 36|t159 46 27 36|t161 55 34 36|t158 45 60 36|t160 48 51 36|t165 48 49 36|t157 60 57 36|t155 72 52 36|t151 72 51 36|t150 64 52 35|t156 66 52 36|t153 64 57 35|t152 68 67 35|t154 74 54 36|t149 72 76 36"
for x in C.split('|'):
    k,a,b,n=x.split();a!='-' and O['col1'][2025].__setitem__(k,[int(a),40]);O['col1'][2026][k]=[int(b),int(n)]
for l,y in O.items():
    for a,v in y.items(): print(l,a,len(v),sorted(((round(p/n,2),T[k]) for k,(p,n) in v.items()))[:3])
open('previas.json','w').write(json.dumps(O,separators=(',',':')))
