import json,re
exec(open('/home/claude/scripts/lienzo.py').read().split("B=[")[0])
A='planteles'
B=[('n-p1','v-plantel-tel.dc.html','1. El plantel, en la ficha del club',0,0,844,390),('n-p2','v-jugador-tel.dc.html','2. La ficha de un jugador',0,470,844,390),('n-p3','v-pases-tel.dc.html','3. Los pases, entre una temporada y otra',0,940,844,390),
('n-c1','v-elegir-tel.dc.html','1. Elegir club',924,0,844,390),('n-c2','v-semana-tel.dc.html','2. La semana',924,470,844,390),('n-c3','v-equipo-tel.dc.html','3. Armar el equipo',924,940,844,390),
('n-c4','v-mercado-tel.dc.html','4. El mercado',1848,0,844,390),('n-c5','v-oferta-tel.dc.html','5. Hacer una oferta',1848,470,844,390),('n-c6','v-responder-tel.dc.html','6. Te quieren comprar a uno',1848,940,844,390),
('n-c3t','v-equipo-tab.dc.html','Armar el equipo, en tablet',924,1410,1180,820)]
c=json.load(open(O+'canvas.json'))
c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Planteles y Mi club'}]
c['launch']={'view':'canvas','page':A}
for src,dst,t,x,y,w,h in B:
    hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']: c['order'].append(dst)
c['notes'].update({'vT':{'x':0,'y':-280,'text':'Planteles en el simulador','kind':'title1','maxW':844,'page':A},'vM':{'x':924,'y':-280,'text':'Mi club','kind':'title1','maxW':1768,'page':A},
'vS':{'x':0,'y':1410,'w':820,'size':'m','fill':'green','page':A,'text':'Los nombres, números y edades son los que juntó la página nueva. El nivel, el valor y los pases son de ejemplo.\nEl valor lo calcula el juego con el nivel y la edad del jugador.\nEn lugar de la cara va la camiseta con su número.'},
'vN':{'x':2184,'y':1410,'w':508,'size':'m','fill':'blue','page':A,'text':'La previa, con los dos escudos enormes, queda para los clásicos y las finales. La semana común es esta, más tranquila.'}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
print(sum(os.path.getsize(O+b[1]) for b in B)//1024,'KB')
