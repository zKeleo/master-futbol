# lienzo: hoja "Prensa, eliminatorias y Mundial". Antes: t_maqsel2.py 844x390 Peñarol y 1180x820 Peñarol
import json
exec(open('/home/claude/scripts/lienzo.py').read().split("B=[")[0])
A='mundial';F='/home/claude/lienzo/project/canvas.json';N=[('prensa','La prensa'),('elim','Las eliminatorias'),('grupos','El Mundial: los grupos'),('llaves','El Mundial: las llaves')]
B=[(f'm-{n}-844',f'mu-{n}.dc.html',t,(i%2)*924,(i//2)*470,844,390) for i,(n,t) in enumerate(N)]+[(f'm-{n}-1180',f'mu-{n}-tab.dc.html',t+', en tablet',(i%2)*1260,1290+(i//2)*900,1180,820) for i,(n,t) in enumerate(N)]
c=json.load(open(F));c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Prensa, eliminatorias y Mundial'}];c['launch']={'view':'canvas','page':A}
for src,dst,t,x,y,w,h in B:
    hoja(src,dst,t,w,h);c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']:c['order'].append(dst)
c['notes'].update({'muT':{'x':0,'y':-280,'text':'La prensa, las eliminatorias y el Mundial','kind':'title1','maxW':2440,'page':A},'muU':{'x':0,'y':1010,'text':'En tablet','kind':'title1','maxW':2440,'page':A},
'muS':{'x':1880,'y':0,'w':560,'size':'m','fill':'green','page':A,'text':'La prensa sale con la campera y los escudos de cada club.\nLos países, los puntos y los resultados son de ejemplo.'}})
json.dump(c,open(F,'w'),ensure_ascii=False,indent=1);print([os.path.getsize(O+b[1])//1024 for b in B])
