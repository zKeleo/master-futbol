# pone las jugadas del guion en la página, intercalando los puestos
import json
s=open('/home/claude/guion/guiones.json').read().strip();J=json.loads(s) if s[0]=='[' else [json.loads(l) for l in s.split('\n') if l.strip()]
FAV=['d02','v03','x08','g06','d06','v05','x10','g01','d11','v09','x12','g08'];J=[j for j in J if j['id']!='d16'] # d16 termina en falta: falta la caída
J.sort(key=lambda j:FAV.index(j['id']) if j['id'] in FAV else 99)
P={p:[j for j in J if j['puesto']==p] for p in('delantero','volante','defensa','golero')};o=[]
while any(P.values()):
    for p in P:
        if P[p]:o.append(P[p].pop(0))
json.dump(o,open('/home/claude/img/guiones_eleg.json','w'),ensure_ascii=False,separators=(',',':'));print(len(o),[j['id'] for j in o][:12])
