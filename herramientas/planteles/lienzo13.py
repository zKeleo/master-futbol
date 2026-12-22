exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
A='plata'
c=json.load(open(O+'canvas.json'));c['launch']={'view':'canvas','page':A}
for src,dst,t,x,y in [('n-g1','p-tienda-tel.dc.html','La tienda',0,0),('n-h3','p-repetir-tel.dc.html','Repetir un partido con un anuncio',924,1500-740),('n-h2c','p-retos-tel.dc.html','Retos: los dos extra en el verde de las notas',0,760),('n-h2','p-retos3-tel.dc.html','Con el verde fuerte del juego',0,1560),('n-h2b','p-retos2-tel.dc.html','Con un verde más suave',924,1560)]:
    w,h=844,390;hoja(src,dst,t,w,h);c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']: c['order'].append(dst)
c['notes']['pX']={'x':0,'y':1230,'w':820,'size':'m','fill':'green','page':A,'text':'Un reto es una carrera corta o larga con una regla propia y un final claro.\nLos ocho son gratis. Los dos verdes se abren con cualquier compra, sin pagar nada aparte.\nSe juegan con cualquier club. La medalla queda en la vitrina con el escudo del club con el que lo ganaste.'}
c['notes']['pZ']={'x':924,'y':1230,'w':820,'size':'m','fill':'blue','page':A,'text':'Repetir un partido: dos veces por partido y cinco por temporada. El resultado nuevo es el que vale, aunque sea peor.\nEn los retos no se puede, para que la medalla valga.'}
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
