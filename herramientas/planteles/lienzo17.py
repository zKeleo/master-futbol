exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
c=json.load(open(O+'canvas.json'))
def pone(A,L):
    c['boards']={k:v for k,v in c['boards'].items() if v.get('page')!=A};c['order']=[k for k in c['order'] if k in c['boards']]
    for src,dst,t,x,y,w,h in L:
        hoja(src,dst,t,w,h);c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A};c['order'].append(dst)
X,Y,A=924,470,'partido'
if not any(p['id']==A for p in c['pages']):c['pages'].append({'id':A,'name':'El partido en vivo'})
c['launch']={'view':'canvas','page':A}
pone(A,[('n-mprevia','v-previa.dc.html','1. La previa, al tocar Jugar la fecha',0,0,844,390),('n-mvivo','v-vivo.dc.html','2. El partido',X,0,844,390),('n-mcambios','v-cambios.dc.html','3. Los cambios (el partido se frena)',0,Y,844,390),('n-mfin','v-final.dc.html','4. El final',X,Y,844,390),('n-e-eq','v-puestos.dc.html','Un color por puesto, en Equipo',0,2*Y,844,390),('n-e-merc','v-puestos2.dc.html','Un color por puesto, en el Mercado',X,2*Y,844,390)])
c['notes']['paT']={'x':0,'y':-280,'text':'El partido en vivo, en Mi club','kind':'title1','maxW':1768,'page':A}
c['notes']['paS']={'x':0,'y':1410,'w':844,'size':'m','fill':'blue','page':A,'text':'Qué decide el resultado, minuto a minuto:\nel nivel y el puesto de tus once, el cansancio, tu idea de juego, los roles, la actitud y cómo juega el rival.\nSi metés un cambio o tocás la actitud, todo se recalcula desde ese minuto.\nLos otros partidos de la fecha se juegan como siempre y se ven al terminar el tuyo.'}
c['notes']['paP']={'x':X,'y':1410,'w':844,'size':'m','fill':'green','page':A,'text':'Colores por puesto: arquero naranja, defensa violeta, volante turquesa, delantero coral. No se repiten con los del nivel.\nFalta tu ok para pasarlo al juego.'}
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
