import json,re
exec(open('/home/claude/scripts/lienzo.py').read().split("B=[")[0])
A='palmares'
B=[('pal-1','x-palma1-tel.dc.html','1. Cerrado: dice qué estás mirando',0,0,844,390),('pal-2','x-palma2-tel.dc.html','2. Lo tocás y se abre',924,0,844,390),('pal-3','x-palma3-tel.dc.html','3. Elegís y sigue abierto',0,470,844,390),('pal-5','x-palma5-tel.dc.html','En la tabla histórica, solo ligas',924,470,844,390)]
c=json.load(open(O+'canvas.json'))
c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Palmarés'}]
c['launch']={'view':'canvas','page':A}
for src,dst,t,x,y,w,h in B:
    hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']: c['order'].append(dst)
c['notes'].update({'xT':{'x':0,'y':-280,'text':'Elegir la competición en Palmarés','kind':'title1','maxW':1768,'page':A},'xS':{'x':0,'y':940,'w':820,'size':'m','fill':'green','page':A,'text':'El mismo cajón que en Copas: continente, país y competición.\nSe cierra tocando el botón de nuevo, y nada vuelve al principio.'}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
