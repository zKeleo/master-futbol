import json
exec(open('/home/claude/scripts/lienzo.py').read().split("B=[")[0])
B=[('tel-cr0','s-inicio-tel.dc.html','1. Al abrir: con paquete o con lo tuyo',0,0,844,390),('tel-cr1','s-vacio-tel.dc.html','2. Todavía sin torneos',0,470,844,390),('tel-cr2','s-formato-tel.dc.html','3. Elegís el formato y la cantidad de clubes',0,940,844,700),
('tel-cr5','s-clubes-tel.dc.html','4. Tus clubes: nombre, colores y nivel',924,0,844,560),('tel-cr6','s-reglas-tel.dc.html','5. Reglas y divisiones',924,640,844,560),('tel-cr8','s-propio-tel.dc.html','6. Inventar el formato, parte por parte',924,1280,844,760),
('tel-cr9','s-copa-tel.dc.html','7. Una copa entre tus clubes',1848,0,844,620),('tel-cr10','s-lista-tel.dc.html','8. Todo lo que armaste, listo para empezar',1848,700,844,390),('tel-cr12','s-jugando-tel.dc.html','9. Jugando tu liga',1848,1170,844,700),
('tab-cr1','s-vacio-tab.dc.html','En tablet: sin torneos',2772,0,1180,820),('tab-cr7','s-formato-tab.dc.html','En tablet: elegir el formato',2772,900,1180,820)]
c=json.load(open(O+'canvas.json'))
c['pages']=[p for p in c['pages'] if p['id']!='crear']+[{'id':'crear','name':'Crear torneos'}]
c['launch']={'view':'canvas','page':'crear'}
for src,dst,t,x,y,w,h in B:
    hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':'crear'}
    if dst not in c['order']: c['order'].append(dst)
c['notes'].update({'sT':{'x':0,'y':-280,'text':'Sin paquete: creás tus torneos y tus clubes','kind':'title1','maxW':3900,'page':'crear'},
'sS':{'x':0,'y':1720,'w':820,'size':'m','fill':'green','page':'crear','text':'Cada formato se muestra con un dibujo: columnas de tablas y de cruces, en el orden en que se juegan. En celeste, los que pasan a lo que sigue; en dorado, el que sale campeón.\nEl dibujo cambia al instante cuando cambiás la cantidad de clubes o las etapas.'}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
