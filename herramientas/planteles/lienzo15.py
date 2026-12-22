exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
A='inicio3'
c=json.load(open(O+'canvas.json'));c['launch']={'view':'canvas','page':A}
if not any(p['id']==A for p in c['pages']):c['pages'].append({'id':A,'name':'Inicio con el logo'})
c['boards'].pop('i-logo-chico.dc.html',None);c['order']=[k for k in c['order'] if k!='i-logo-chico.dc.html']
for src,dst,t,x,y,w,h in [('n-i844','i-logo-tel.dc.html','1. Inicio',0,0,844,390),('n-ipa','i-logo-partidas.dc.html','2. Mis partidas',0,470,844,390),('n-inm','i-logo-modo.dc.html','3. Nueva partida: elegís el modo',0,940,844,390),('n-i1180','i-logo-tab.dc.html','Inicio en tablet',924,0,1180,820)]:
    hoja(src,dst,t,w,h);c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']:c['order'].append(dst)
c['notes']['l3T']={'x':0,'y':-280,'text':'Inicio con el nombre del logo','kind':'title1','maxW':2104,'page':A}
c['notes']['l3S']={'x':924,'y':940,'w':844,'size':'m','fill':'blue','page':A,'text':'Continuar mi partida entra directo a la última que jugaste, del modo que sea.\nMis partidas muestra las guardadas y la opción de crear una nueva. Ahí elegís el modo y después sigue como siempre.\nFalta tu ok para pasarlo al juego.'}
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
