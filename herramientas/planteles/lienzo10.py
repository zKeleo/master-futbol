exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
A='estrategia'
B=[('n-f1','w-idea-tel.dc.html','1. Al crear tu técnico: tu idea de juego',0,0),('n-f2','w-como-tel.dc.html','2. En Equipo: cómo jugamos',924,0),('n-f3','w-roles-tel.dc.html','3. El rol de cada jugador',0,470),('n-f4','w-quieta-tel.dc.html','4. Pelota quieta y planes',924,470)]
c=json.load(open(O+'canvas.json'))
c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Estrategia'}];c['launch']={'view':'canvas','page':A}
for src,dst,t,x,y in B:
    w,h=844,390;hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']: c['order'].append(dst)
c['notes'].update({'wT':{'x':0,'y':-280,'text':'Mi club: la estrategia','kind':'title1','maxW':1768,'page':A},'wS':{'x':0,'y':940,'w':820,'size':'m','fill':'green','page':A,'text':'Cada opción dice en una línea qué cambia, para el que no sabe de táctica.\nQuien no quiera tocar nada elige una idea de juego y listo: lo demás se acomoda solo.'},
'wR':{'x':924,'y':940,'w':820,'size':'m','fill':'blue','page':A,'text':'Roles por puesto\nArquero: de área, líbero\nZaguero: stopper, líbero, sale jugando\nLateral: se queda, pasa al ataque, carrilero\nVolante: cinco clásico, tapón, llega al área, armador, enganche\nPuntero: desborda, cierra al medio\nDelantero: nueve de área, falso nueve, pica al espacio, pivotea'}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
