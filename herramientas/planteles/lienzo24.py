# lienzo: hoja "Cantera y convocados" (ideas de Nano Banana del 23/12). Antes: python3 t_maqcan.py 844x390 y 1180x820
import json
exec(open('/home/claude/scripts/lienzo.py').read().split("B=[")[0])
A='cantera2'
B=[('m-reserva-844','ca-reserva-tel.dc.html','1. La reserva',0,0,844,390),('m-convocados-844','ca-conv-tel.dc.html','2. Los convocados',924,0,844,390),('m-reserva-1180','ca-reserva-tab.dc.html','La reserva, en tablet',0,470,1180,820),('m-convocados-1180','ca-conv-tab.dc.html','Los convocados, en tablet',1260,470,1180,820)]
c=json.load(open('/home/claude/canvas.json'))
c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Cantera y convocados'}];c['launch']={'view':'canvas','page':A}
for src,dst,t,x,y,w,h in B:
    hoja(src,dst,t,w,h);c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']:c['order'].append(dst)
c['notes'].update({'caT':{'x':0,'y':-280,'text':'La reserva y los convocados','kind':'title1','maxW':1768,'page':A},
'caR':{'x':0,'y':1370,'w':820,'size':'m','fill':'green','page':A,'text':'La reserva juega sola cada fecha. Reemplaza a la lista de Juveniles, así no hay una pestaña más.\nLa flecha dice si el pibe viene subiendo o bajando. El resultado y las notas son de ejemplo.'},
'caC':{'x':924,'y':1370,'w':820,'size':'m','fill':'blue','page':A,'text':'Va en lugar de «Los once»: 11 en la cancha, 12 al banco y el resto afuera. Tocás a dos y se cambian.\nEl ayudante la deja armada. Si no la tocás, no tenés que confirmar nada.'}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1);print([os.path.getsize(O+b[1])//1024 for b in B])
