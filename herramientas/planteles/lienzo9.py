exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
A='tecnico'
B=[('n-d1','z-tecnico-tel.dc.html','1. Creás tu director técnico',0,0,844,390),('n-d2','z-fundar-tel.dc.html','2. Si querés, fundás un club',924,0,844,390),('n-d3','z-ofertas-tel.dc.html','3. Terminó la temporada: te buscan',0,470,844,390),('n-d4','z-cantera-tel.dc.html','4. La cantera de tu club',924,470,844,390),('n-d5','z-retiros-tel.dc.html','En el simulador: los que se van y los que llegan',0,1120,844,390)]
c=json.load(open(O+'canvas.json'))
c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Técnico, club propio y cantera'}]
c['launch']={'view':'canvas','page':A}
for src,dst,t,x,y,w,h in B:
    hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']: c['order'].append(dst)
c['notes'].update({'zT':{'x':0,'y':-280,'text':'Mi club: tu técnico, tu club y tu cantera','kind':'title1','maxW':1768,'page':A},'zS':{'x':924,'y':1120,'w':820,'size':'m','fill':'green','page':A,'text':'El técnico y los juveniles son inventados.\nPodés dirigir un club que ya existe o fundar uno. Al terminar cada temporada te pueden llamar otros clubes, y te llevás tu historial.\nLa cantera se maneja solo en Mi club. En el simulador los juveniles aparecen solos y se ven en el libro de pases.'}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
