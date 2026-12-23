import json
exec(open('/home/claude/scripts/lienzo.py').read().split("B=[")[0])
B=[('tel-pt0','u-inicio-tel.dc.html','1. En el inicio, el acceso a tus partidas',0,0,844,390),('tel-pt1','u-una-tel.dc.html','2. Con una partida: la nueva no borra la que tenés',0,470,844,390),('tel-pt3','u-dos-tel.dc.html','3. Con dos: cambiás de una a otra',0,940,844,390),
('tel-pt2','u-tengo-tel.dc.html','Un paquete que ya bajaste no se baja de nuevo',924,0,844,390),('tel-pt4','u-packs-tel.dc.html','Cuando haya más de un paquete',924,470,844,390),('tel-pt5','u-europa-tel.dc.html','Al elegir otro, cambian los colores de los clubes',924,940,844,390),
('tab-pt3','u-dos-tab.dc.html','Tus partidas en tablet',1848,0,1180,820)]
c=json.load(open(O+'canvas.json'))
c['pages']=[p for p in c['pages'] if p['id']!='partidas']+[{'id':'partidas','name':'Partidas y paquetes'}]
c['launch']={'view':'canvas','page':'partidas'}
for src,dst,t,x,y,w,h in B:
    hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':'partidas'}
    if dst not in c['order']: c['order'].append(dst)
c['notes'].update({'uT':{'x':0,'y':-280,'text':'Varias partidas guardadas','kind':'title1','maxW':844,'page':'partidas'},'uP':{'x':924,'y':-280,'text':'Varios paquetes','kind':'title1','maxW':844,'page':'partidas'},
'uS':{'x':0,'y':1410,'w':820,'size':'m','fill':'green','page':'partidas','text':'La idea para que deje plata: dos partidas gratis (una con un paquete y otra con tus torneos) y «Más lugares» con un pago único. La cantidad gratis se puede cambiar.\nHoy dice «Pronto» porque los pagos recién se pueden hacer en la versión de Google Play.'},
'uE':{'x':924,'y':1410,'w':820,'size':'m','fill':'blue','page':'partidas','text':'Los datos de Europa en estos dibujos (400 clubes, 14 países, 2,5 MB y los colores) son de ejemplo: los de verdad salen del paquete cuando esté.'}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
