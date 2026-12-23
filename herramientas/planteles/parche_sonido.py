# Los sonidos: el festejo del título al dibujar la pantalla y los créditos. El motor está en mipart.js; los archivos los arma arma_sonidos.py
P='/home/claude/master-futbol/index.html';s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
rep("mjMonta();pvTic();logPortal();","mjMonta();pvTic();sonTitulo();logPortal();")
rep("El logo y el ícono se hicieron con inteligencia artificial.</p>","Los sonidos son grabaciones reales de uso libre: la hinchada, de Philipp Feit para Sound of Sankt Pauli, Sandermotions y D.jones; el pito, de SpliceSound; la pelota, de Nicolas4677 y Kiano.ow (freesound.org), y los botones, de Kenney. El logo y el ícono se hicieron con inteligencia artificial.</p>")
rep("if(AJ.mudo)sonFondo(false);else son('gol')","if(AJ.mudo)sonFondo();else son('gol')")
open(P,'w').write(s);print('sonido ok')
g='/home/claude/master-futbol/sw.js';w=open(g).read()
if 'tribuna.mp3' not in w:
    assert w.count("'sonidos/gol.mp3',")==1;w=w.replace("'sonidos/gol.mp3',",' '.join(f"'sonidos/{n}.mp3'," for n in 'gol contra uh pito pito2 pito3 tribuna campeon patea toca abre'.split()));open(g,'w').write(w)
