# lienzo: hoja "Personajes nuevos". Antes: t_maqper.py 844x390 Peñarol y 1180x820 Rentistas
import json
exec(open('/home/claude/scripts/lienzo.py').read().split("B=[")[0])
A='personajes';F='/home/claude/lienzo/project/canvas.json'
B=[('m-crear-844','pe-crear.dc.html','Tu futbolista: 16 caras',0,0,844,390),('m-semana-844','pe-semana.dc.html','La semana, en Mi jugador',924,0,844,390),('m-dt-844','pe-dt.dc.html','Tu ficha de técnico',1848,0,844,390),
('m-prueba-844','pe-prueba.dc.html','La prueba',0,820,844,390),('m-debut-844','pe-debut.dc.html','El debut',924,820,844,390),('m-decision-844','pe-decision.dc.html','La decisión',1848,820,844,390),
('m-prueba-1180','pe-prueba-tab.dc.html','La prueba, en tablet',0,1290,1180,820),('m-debut-1180','pe-debut-tab.dc.html','El debut, en tablet',1260,1290,1180,820),('m-decision-1180','pe-decision-tab.dc.html','La decisión, en tablet',2520,1290,1180,820)]
c=json.load(open(F));c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Personajes nuevos'}];c['launch']={'view':'canvas','page':A}
for src,dst,t,x,y,w,h in B:
    hoja(src,dst,t,w,h);c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']:c['order'].append(dst)
c['notes'].update({'peT':{'x':0,'y':-280,'text':'Los personajes nuevos','kind':'title1','maxW':2692,'page':A},'peU':{'x':0,'y':540,'text':'Las escenas de la cantera','kind':'title1','maxW':2692,'page':A},
'peS':{'x':0,'y':2190,'w':820,'size':'m','fill':'green','page':A,'text':'Un solo dibujo sirve para todos los clubes: el juego pone el color, las franjas, el escudo y el número.\nEn el debut también cambian el cartel del cambio y la bandera de la tribuna.\nLos nombres y los números son de ejemplo.'}})
json.dump(c,open(F,'w'),ensure_ascii=False,indent=1);print([os.path.getsize(O+b[1])//1024 for b in B])
