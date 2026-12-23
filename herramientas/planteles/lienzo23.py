exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
c=json.load(open(O+'canvas.json'));A='jugador';c['launch']={'view':'canvas','page':A}
for k in ('jugada','jugadagol','jugadadef','jugadaarq','jugadavol'):hoja(f'n-mj-{k}',f'j-{k}.dc.html',c['boards'][f'j-{k}.dc.html']['title'],844,390)
dst='j-poses.dc.html';t='Los futbolistas, de cerca';hoja('n-mj-poses',dst,t,844,390);c['boards'][dst]={'x':1848,'y':2700,'w':844,'h':390,'title':t,'page':A}
if dst not in c['order']:c['order'].append(dst)
n=c['notes']['mjPn'];n['text']=n['text'].replace('Los futbolistas están rehechos: brazos y piernas miden siempre lo mismo en cualquier pose.','Los futbolistas están rehechos copiando las posiciones de fotos reales: corriendo con la pelota, un golero parado y un defensor marcando.')
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
