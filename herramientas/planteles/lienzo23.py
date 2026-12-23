exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
c=json.load(open(O+'canvas.json'));A='jugador';c['launch']={'view':'canvas','page':A}
for k in ('jugada','jugadagol','jugadadef','jugadaarq','jugadavol'):hoja(f'n-mj-{k}',f'j-{k}.dc.html',c['boards'][f'j-{k}.dc.html']['title'],844,390)
dst='j-poses.dc.html';t='Los futbolistas, de cerca';hoja('n-mj-poses',dst,t,844,390);c['boards'][dst]={'x':1848,'y':2700,'w':844,'h':390,'title':t,'page':A}
if dst not in c['order']:c['order'].append(dst)
n=c['notes']['mjPn'];v='Los futbolistas están rehechos copiando las posiciones de fotos reales: corriendo con la pelota, un golero parado y un defensor marcando.'
w='Los futbolistas ahora son cuerpos en 3D parados en la cancha: cada uno mira hacia donde va la jugada y se dibuja con la misma cámara que las líneas.'
assert v in n['text'] or w in n['text'];n['text']=n['text'].replace(v,w)
v=w;x=w+' La pierna y el brazo del lado de la cámara van claros y los del otro lado, más oscuros. La pelota también es nueva.'
if x not in n['text']:n['text']=n['text'].replace(w,x) # Pereyra
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
