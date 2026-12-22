exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
A='elegir-jugadores'
B=[('elec1','y-elec1-tel.dc.html','1. Con jugadores (viene elegido)',0,0,844,390),('elec2','y-elec2-tel.dc.html','2. Solo clubes, como hasta ahora',924,0,844,390)]
c=json.load(open(O+'canvas.json'))
c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Con o sin jugadores'}]
c['launch']={'view':'canvas','page':A}
for src,dst,t,x,y,w,h in B:
    hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']: c['order'].append(dst)
c['notes'].update({'yT':{'x':0,'y':-280,'text':'Con jugadores o solo clubes','kind':'title1','maxW':1768,'page':A},'yS':{'x':0,'y':470,'w':820,'size':'m','fill':'green','page':A,'text':'Se elige una vez, al empezar la partida, en la misma pantalla del país.\nCambiar de paquete pasó arriba a la derecha para dejar el lugar.'}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
