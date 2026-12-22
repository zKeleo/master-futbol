exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
A='tecnico';X2,X3=924,1848
B=[('n-d1','z-tecnico-tel.dc.html','1. Creás tu director técnico',0,0),('n-e1','z-fundar1-tel.dc.html','2. Fundar un club: el escudo',X2,0),('n-e2','z-fundar2-tel.dc.html','3. Fundar un club: a quién reemplazás y tu clásico',X3,0),
('n-e3','z-contrato-tel.dc.html','4. Firmás el contrato',0,470),('n-e4','z-ofertas2-tel.dc.html','5. Otro club te quiere y paga la cláusula',X2,470),
('n-e5','z-cantera1-tel.dc.html','1. Tus juveniles',0,1220),('n-e6','z-cantera2-tel.dc.html','2. Qué hacés con cada uno',X2,1220),('n-e7','z-cantera3-tel.dc.html','3. Dónde buscan los ojeadores',X3,1220),('n-e8','z-cantera4-tel.dc.html','4. Los que salieron de tu cantera',0,1690),
('n-e9','z-libro1-tel.dc.html','Los pases',0,2440),('n-e10','z-libro2-tel.dc.html','Retiros y cantera',X2,2440)]
B=[b+(844,390) for b in B]
c=json.load(open(O+'canvas.json'))
viejos=[k for k,v in c['boards'].items() if v.get('page')==A]
for k in viejos:
    if k not in [b[1] for b in B]: c['boards'].pop(k);c['order'].remove(k) if k in c['order'] else 0;os.path.exists(O+k) and os.remove(O+k);print('saco',k)
c['notes']={k:v for k,v in c['notes'].items() if v.get('page')!=A}
c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Técnico, club propio y cantera'}]
c['launch']={'view':'canvas','page':A}
for src,dst,t,x,y,w,h in B:
    hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if dst not in c['order']: c['order'].append(dst)
T=lambda x,y,t:{'x':x,'y':y,'text':t,'kind':'title1','maxW':1768,'page':A}
N=lambda x,y,t:{'x':x,'y':y,'w':820,'size':'m','fill':'green','page':A,'text':t}
c['notes'].update({'zT':T(0,-280,'Tu técnico y tu club'),'zC':T(0,940,'La cantera'),'zL':T(0,2160,'Libro de pases'),
'zS':N(X3,470,'La cláusula es un ida y vuelta: baja, te vas fácil; alta, el club te da más plata para fichar.\nSi el que te quiere no llega a pagarla, tu club puede decir que no.\nLa imagen propia del escudo es una función normal, sin pagar.'),
'zP':N(X2,1690,'Lo que le faltaba: decidir algo con cada juvenil, saber hasta dónde puede llegar sin tener la respuesta exacta, elegir dónde buscar y seguir a los que vendiste.')})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
