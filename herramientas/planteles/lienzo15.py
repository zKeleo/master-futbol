exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
A='inicio3'
c=json.load(open(O+'canvas.json'));c['launch']={'view':'canvas','page':A}
if not any(p['id']==A for p in c['pages']):c['pages'].append({'id':A,'name':'Inicio con el logo'})
for src,dst,t,x,y,w,h in [('n-i1','i-logo-tel.dc.html','Celular',0,0,844,390),('n-i3','i-logo-chico.dc.html','Celular más chico',0,470,667,331),('n-i2','i-logo-tab.dc.html','Tablet',924,0,1180,820)]:
    hoja(src,dst,t,w,h);c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']:c['order'].append(dst)
c['notes']['l3T']={'x':0,'y':-280,'text':'Inicio con el nombre del logo','kind':'title1','maxW':2104,'page':A}
c['notes']['l3S']={'x':0,'y':900,'w':844,'size':'m','fill':'blue','page':A,'text':'El nombre sale de tu logo, recortado. Tu partida queda dentro del modo que estás jugando, y los otros dos modos al lado.\nFalta tu ok para pasarlo al juego.'}
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
