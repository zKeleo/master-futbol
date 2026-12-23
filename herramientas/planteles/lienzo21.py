exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
c=json.load(open(O+'canvas.json'));A='jugador';c['launch']={'view':'canvas','page':A}
for k,t,x,y in [('jugadadef','Defensa: cerrar y cortar',0,2700),('jugadaarq','Arquero: mano a mano',924,2700),('jugadavol','Volante: el pase',0,3170),('tienda','Tienda de Mi jugador',0,3990),('vestuario','Vestuario',924,3990),('repetir','El anuncio, al terminar el partido',0,4460)]:
    dst=f'j-{k}.dc.html';hoja(f'n-mj-{k}',dst,t,844,390);c['boards'][dst]={'x':x,'y':y,'w':844,'h':390,'title':t,'page':A}
    if dst not in c['order']:c['order'].append(dst)
n=c['notes'];n['mjS']['text']=n['mjS']['text'].replace('Falta tu ok para pasarlo al juego.','Aprobado el 22/12.')
n['mjP']={'x':0,'y':2420,'text':'Las jugadas, según tu puesto','kind':'title1','maxW':1768,'page':A}
n['mjPn']={'x':924,'y':3170,'w':844,'size':'m','fill':'blue','page':A,'text':'Si atacás, el arco rival está a la derecha. Si defendés, el tuyo está a la izquierda.\nLos punteados blancos son lo que puede hacer el rival: eso es lo que hay que cortar.\nCada puesto usa otras cualidades: quite y marca el defensa, reflejos y salida el arquero, pase el volante.\nFalta tu ok.'}
n['mjV']={'x':0,'y':3710,'text':'Anuncios y compras','kind':'title1','maxW':1768,'page':A}
n['mjVn']={'x':924,'y':4460,'w':844,'size':'m','fill':'blue','page':A,'text':'Los anuncios, siempre porque vos querés: repetir la última jugada, hacer una cosa más en la semana, volver una fecha antes de una lesión o pedir una oferta más.\nEl vestuario tiene cosas gratis, cosas que se ganan jugando y cosas del pack.\nLos precios son de ejemplo. Falta tu ok.'}
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
