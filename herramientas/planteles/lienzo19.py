s=open('/home/claude/scripts/lienzo18.py').read();i=s.index("X,Y,A=")
exec(s[:i])
X,Y,A=924,470,'gol'
if not any(p['id']==A for p in c['pages']):c['pages'].append({'id':A,'name':'El partido: gol y piezas de arriba'})
c['launch']={'view':'canvas','page':A}
pone(A,[('n-pz-previa','g-previa.dc.html','1. La previa, con las piezas nuevas arriba',0,0,844,390),('n-pz-vivo','g-vivo.dc.html','2. El partido, con las piezas nuevas arriba',X,0,844,390),('n-pz-gol','g-gol.dc.html','3. Gol tuyo',0,Y,844,390),('n-pz-contra','g-contra.dc.html','4. Gol en contra',X,Y,844,390)])
c['notes']['goT']={'x':0,'y':-280,'text':'El festejo del gol y las piezas de arriba','kind':'title1','maxW':1768,'page':A}
c['notes']['goS']={'x':0,'y':2*Y,'w':1768,'size':'m','fill':'blue','page':A,'text':'Arriba: la fecha con local o visitante y los botones pasan a tener la misma forma que el resto del juego.\nGol tuyo: el partido se frena casi tres segundos, entra la franja con los colores del club y grita la tribuna. En contra, una franja más chica y corta.\nFalta tu ok para pasarlo al juego.'}
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
