exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
c=json.load(open(O+'canvas.json'))
def pone(A,L):
    c['boards']={k:v for k,v in c['boards'].items() if v.get('page')!=A};c['order']=[k for k in c['order'] if k in c['boards']]
    for src,dst,t,x,y,w,h in L:
        hoja(src,dst,t,w,h);c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A};c['order'].append(dst)
X,Y=924,470
pone('inicio3',[('n-c844','i-logo-carga.dc.html','1. Carga',0,0,844,390),('n-h844','i-logo-tel.dc.html','2. Inicio',0,Y,844,390),('n-ipa','i-logo-partidas.dc.html','3. Mis partidas',0,2*Y,844,390),('n-inm','i-logo-modo.dc.html','4. Nueva partida: elegís el modo',0,3*Y,844,390),('n-perfil','i-logo-perfil.dc.html','5. Mi perfil (datos de ejemplo)',X,2*Y,844,390),('n-config','i-logo-config.dc.html','6. Configuración',X,3*Y,844,390),('n-h1180','i-logo-tab.dc.html','Inicio en tablet',X,0,1180,820),('n-c1180','i-logo-cargatab.dc.html','Carga en tablet',2184,0,1180,820)])
A='estilo'
if not any(p['id']==A for p in c['pages']):c['pages'].append({'id':A,'name':'Estilo nuevo en el juego'})
c['launch']={'view':'canvas','page':A}
pone(A,[('n-e-sem','e-semana.dc.html','La semana',0,0,844,390),('n-e-eq','e-equipo.dc.html','Equipo',X,0,844,390),('n-e-merc','e-mercado.dc.html','Mercado',0,Y,844,390),('n-e-tab','e-tabla.dc.html','Tabla',X,Y,844,390),('n-e-can','e-cantera.dc.html','Cantera',0,2*Y,844,390),('n-e-ins','e-instal.dc.html','Mi club, instalaciones',X,2*Y,844,390),('n-e-tienda','e-tienda.dc.html','Tienda',0,3*Y,844,390),('n-et-merc','e-mercado-tab.dc.html','Mercado en tablet',1848,0,1180,820)])
c['notes']['esT']={'x':0,'y':-280,'text':'El estilo del logo en todo el juego','kind':'title1','maxW':3028,'page':A}
c['notes']['esS']={'x':1848,'y':940,'w':1180,'size':'m','fill':'blue','page':A,'text':'De las imágenes de Nano Banana quedaron: las pestañas y botones inclinados, los títulos en lengüeta, el nivel en una chapa de color, el resultado como marcador de TV, la ficha del jugador con los colores de su club y el estadio de fondo.\nColores del nivel: gris azulado hasta 59, celeste de 60 a 69, verde de 70 a 79, dorado desde 80.\nLas demás pantallas, incluido el Simulador, ya toman el mismo estilo.\nFalta tu ok para pasarlo al juego.'}
c['notes']['l3S']['text']='Los botones toman del logo la inclinación, los dos tonos y el borde fino.\nMi perfil es la cuenta del juego: suma lo que jugaste en todos los modos y guarda los logros.\nConectar Google Play y recuperar compras funcionan recién en la app de Android.\nFalta tu ok para pasarlo al juego.'
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
