exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
c=json.load(open(O+'canvas.json'));A='jugador';c['launch']={'view':'canvas','page':A}
for k in ('jugada','jugadagol','jugadadef','jugadaarq','jugadavol'):hoja(f'n-mj-{k}',f'j-{k}.dc.html',c['boards'][f'j-{k}.dc.html']['title'],844,390)
for k,t,x,y in [('tienda','Tienda: lo de Mi jugador',0,3990),('tiendagen','Tienda: lo que vale para todo el juego',924,3990),('vestuario','Vestuario',0,4460),('repetir','Anuncio: repetir la última jugada',924,4460),('temporada','Anuncio: el fin de temporada, desde los 33',0,4930),('lesion','Anuncio: recuperarte de una lesión',924,4930)]:
    dst=f'j-{k}.dc.html';hoja(f'n-mj-{k}',dst,t,844,390);c['boards'][dst]={**c['boards'].get(dst,{}),'x':x,'y':y,'w':844,'h':390,'title':t,'page':A}
    if dst not in c['order']:c['order'].append(dst)
n=c['notes']
n['mjPn']['text']=n['mjPn']['text'].replace('Falta tu ok.','Los futbolistas están rehechos: brazos y piernas miden siempre lo mismo en cualquier pose.')
n['mjVn']={**n['mjVn'],'x':0,'y':5400,'w':844,'text':'Los anuncios, siempre porque vos querés: repetir la última jugada, recuperarte de una lesión, que los años te saquen la mitad, hacer una cosa más en la semana o pedir una oferta más.\nSin anuncios y Editor se compran una vez y valen para todo el juego.\nBotines y festejos: algunos gratis, otros se ganan jugando y otros a US$ 0,99.\nFalta tu ok.'}
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
