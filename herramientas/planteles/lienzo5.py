import json
exec(open('/home/claude/scripts/lienzo.py').read().split("B=[")[0])
B=[('w-tel-0','m-inicio-tel.dc.html','1. Elegir: el Mundo o un continente',0,0,844,390),('w-tel-2','m-pais-tel.dc.html','2. Tu país, por continente',0,470,844,390),('w-tel-3','m-paiseu-tel.dc.html','Con muchos países, la lista se desliza',0,940,844,390),
('w-tel-5','m-copas-tel.dc.html','3. Tus copas a la vista, el resto en «Otras copas»',924,0,844,390),('w-tel-7','m-ligas-tel.dc.html','4. Mirar la liga de otro país',924,470,844,390),('w-tel-8','m-equipos-tel.dc.html','5. Los clubes de cualquier país',924,940,844,390),
('w-tab-0','m-inicio-tab.dc.html','Elegir, en tablet',1848,0,1180,820)]
c=json.load(open(O+'canvas.json'))
c['pages']=[p for p in c['pages'] if p['id']!='mundo']+[{'id':'mundo','name':'El Mundo'}]
c['launch']={'view':'canvas','page':'mundo'}
for src,dst,t,x,y,w,h in B:
    hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':'mundo'}
    if dst not in c['order']: c['order'].append(dst)
c['notes'].update({'wT':{'x':0,'y':-280,'text':'Seis paquetes para elegir','kind':'title1','maxW':844,'page':'mundo'},'wP':{'x':924,'y':-280,'text':'El Mundo por dentro','kind':'title1','maxW':844,'page':'mundo'},
'wS':{'x':0,'y':1410,'w':820,'size':'m','fill':'green','page':'mundo','text':'El Mundo junta los otros cinco paquetes en una sola partida y suma la Copa Intercontinental y el Mundial de Clubes de 32 equipos, cada cuatro años (el próximo, en 2029).\nSi ya bajaste un continente, no se vuelve a bajar.'},
'wE':{'x':924,'y':1410,'w':820,'size':'m','fill':'blue','page':'mundo','text':'A los clubes nuevos les faltan los escudos: por ahora se ven con sus colores. El peso va a subir cuando estén.'}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
