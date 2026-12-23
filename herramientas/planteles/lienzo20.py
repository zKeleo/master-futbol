exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
c=json.load(open(O+'canvas.json'))
X,Y,A=924,470,'jugador'
if not any(p['id']==A for p in c['pages']):c['pages'].append({'id':A,'name':'Mi jugador'})
c['launch']={'view':'canvas','page':A}
c['boards']={k:v for k,v in c['boards'].items() if v.get('page')!=A};c['order']=[k for k in c['order'] if k in c['boards']]
L=[('crear','1. Creás tu futbolista'),('semana','2. La semana'),('jugada','3. En el partido: te llega la pelota y elegís'),('jugadagol','4. Si sale bien'),('final','5. Después del partido'),('ficha','6. Mi jugador'),('ofertas','7. Fin de temporada: te quieren'),('seleccion','8. La selección'),('carrera','9. Mi carrera')]
for i,(k,t) in enumerate(L):
    dst=f'j-{k}.dc.html';hoja(f'n-mj-{k}',dst,t,844,390);c['boards'][dst]={'x':(i%2)*X,'y':(i//2)*Y,'w':844,'h':390,'title':t,'page':A};c['order'].append(dst)
c['notes']['mjT']={'x':0,'y':-280,'text':'Mi jugador, primera vuelta','kind':'title1','maxW':1768,'page':A}
c['notes']['mjS']={'x':X,'y':4*Y,'w':844,'size':'m','fill':'blue','page':A,'text':'La semana: elegís una sola cosa y jugás la fecha.\nEl partido: se mira como en Mi club y se frena unas pocas veces, cuando te llega la pelota. Lo difícil de cada opción sale de tus cualidades y de la jugada.\nLas piernas, el técnico y la hinchada suben y bajan con lo que hacés, y deciden si sos titular y qué clubes te buscan.\nLos números son de ejemplo. Falta tu ok para pasarlo al juego.'}
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
