import re,html,base64,json,os
exec(open('/home/claude/scripts/lienzo.py').read().split("B=[")[0])
B=[('tel-uru-cl','r-uru-tel.dc.html','Uruguay: se juega el Clausura (celular)','etapas',0,0,844,390),
('tel-uru-fin','r-urufin-tel.dc.html','Uruguay: la final','etapas',0,470,844,390),
('tel-arg-po','r-argpo-tel.dc.html','Argentina: playoffs del Apertura (celular)','etapas',0,940,844,390),
('tab-uru-int','r-uruint-tab.dc.html','Uruguay: el Intermedio, con sus dos zonas (tablet)','etapas',924,0,1180,820),
('tab-arg-cl','r-argcl-tab.dc.html','Argentina: zonas del Clausura (tablet)','etapas',924,900,1180,820),
('tel-ed1','r-editor.dc.html','Armar un torneo: modelos y etapas','etapas',2184,0,620,1720),
('tel-ed2','r-editor2.dc.html','Editar una etapa por dentro','etapas',2884,0,620,2300),
('tab-ficha1','r-ficha-tab.dc.html','Ficha del club (tablet)','ficha',0,0,1180,820),
('tel-ficha2','r-ficha-tel.dc.html','Ficha del club (celular)','ficha',1260,0,844,390)]
c=json.load(open(O+'canvas.json'))
c['pages']=[p for p in c['pages'] if p['id'] not in('etapas','ficha')]+[{'id':'etapas','name':'Torneos por etapas'},{'id':'ficha','name':'Ficha del club'}]
c['launch']={'view':'canvas','page':'etapas'}
for src,dst,t,pg,x,y,w,h in B:
    hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':pg}
    if dst not in c['order']: c['order'].append(dst)
c['notes'].update({
'rT':{'x':0,'y':-280,'text':'Torneos por etapas: Apertura, Clausura, zonas, playoffs, finales','kind':'title1','maxW':2104,'page':'etapas'},
'rS':{'x':0,'y':1410,'w':820,'size':'m','fill':'green','page':'etapas','text':'La fila de arriba es la temporada entera: cada parte muestra quién la ganó, por qué fecha va o cuánto falta. Tocás una y ves su tabla o sus cruces.\nAl final están la tabla anual y los promedios para el descenso.'},
'rE':{'x':2184,'y':-280,'text':'Armar tu propio torneo','kind':'title1','maxW':1320,'page':'etapas'},
'rF':{'x':0,'y':-280,'text':'La historia de cada club','kind':'title1','maxW':2104,'page':'ficha'},
'rG':{'x':1260,'y':470,'w':820,'size':'m','fill':'green','page':'ficha','text':'Se abre al tocar cualquier club. La vitrina suma los títulos de la vida real con los que gana en tu partida (en lima).\nCambiar nivel, nombre y colores queda abajo de todo, plegado.'}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
