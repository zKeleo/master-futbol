exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
c=json.load(open(O+'canvas.json'))
def pone(A,L):
    c['boards']={k:v for k,v in c['boards'].items() if v.get('page')!=A};c['order']=[k for k in c['order'] if k in c['boards']]
    for src,dst,t,x,y,w,h in L:
        hoja(src,dst,t,w,h);c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A};c['order'].append(dst)
X,Y,A=924,470,'llaves'
if not any(p['id']==A for p in c['pages']):c['pages'].append({'id':A,'name':'Las llaves de las copas'})
c['launch']={'view':'canvas','page':A}
pone(A,[('n-ll-medio','k-medio.dc.html','1. Con la copa en juego',0,0,844,390),('n-ll-fin','k-fin.dc.html','2. Terminada',X,0,844,390),('n-ll-lista','k-lista.dc.html','3. Las rondas anteriores, en lista',0,Y,844,390)])
c['notes']['llT']={'x':0,'y':-280,'text':'Las llaves, enteras en la pantalla','kind':'title1','maxW':1768,'page':A}
c['notes']['llS']={'x':X,'y':Y,'w':844,'size':'m','fill':'blue','page':A,'text':'La final va en el medio y cada mitad del cuadro a un costado: entra desde octavos sin correr nada.\nTocás un cruce y abajo salen sus partidos, con los goles.\nTu club va en blanco y las líneas claras siguen al que fue pasando. El numerito al lado del resultado son los penales.\nLas copas con más de 16 equipos tienen botones para ver las rondas anteriores.\nRehecho con una idea de Nano Banana. Ya está en el juego (v38).'}
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
