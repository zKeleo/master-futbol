exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
A='plata'
c=json.load(open(O+'canvas.json'));c['launch']={'view':'canvas','page':A}
for k in('p-retos2-tel.dc.html','p-retos3-tel.dc.html'):
    c['boards'].pop(k,None);c['order']=[x for x in c['order'] if x!=k]
c['boards']['p-retos-tel.dc.html']['title']='Retos, dentro de Mi club'
dst,t,w,h='p-editor-tel.dc.html','Editor (falta tu ok)',844,390;hoja('n-e9',dst,t,w,h);c['boards'][dst]={'x':0,'y':1560,'w':w,'h':h,'title':t,'page':A}
if dst not in c['order']:c['order'].append(dst)
c['notes']['pE']={'x':924,'y':1560,'w':820,'size':'m','fill':'blue','page':A,'text':'El editor: elegís un club y un jugador, y le cambiás el nivel, el techo o la edad. También la plata de cualquier club.\nSiempre se puede dejar como estaba. En los retos no se usa.'}
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
