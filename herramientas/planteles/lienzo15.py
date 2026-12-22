exec(open('/home/claude/scripts/lienzo7.py').read().split("A='palmares'")[0])
A='inicio3'
c=json.load(open(O+'canvas.json'));c['launch']={'view':'canvas','page':A}
c['boards']={k:v for k,v in c['boards'].items() if v.get('page')!=A};c['order']=[k for k in c['order'] if k in c['boards']]
for src,dst,t,x,y,w,h in [('n-c844','i-logo-carga.dc.html','1. Carga',0,0,844,390),('n-h844','i-logo-tel.dc.html','2. Inicio',0,470,844,390),('n-ipa','i-logo-partidas.dc.html','3. Mis partidas',0,940,844,390),('n-inm','i-logo-modo.dc.html','4. Nueva partida: elegís el modo',0,1410,844,390),
 ('n-perfil','i-logo-perfil.dc.html','5. Mi perfil (datos de ejemplo)',924,940,844,390),('n-config','i-logo-config.dc.html','6. Configuración',924,1410,844,390),('n-h1180','i-logo-tab.dc.html','Inicio en tablet',924,0,1180,820),('n-c1180','i-logo-cargatab.dc.html','Carga en tablet',2184,0,1180,820)]:
    hoja(src,dst,t,w,h);c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A};c['order'].append(dst)
c['notes']['l3T']={'x':0,'y':-280,'text':'Carga, inicio, perfil y configuración','kind':'title1','maxW':3364,'page':A}
c['notes']['l3S']={'x':1848,'y':940,'w':820,'size':'m','fill':'blue','page':A,'text':'Los botones toman del logo la inclinación, los dos tonos y el borde fino. Cada uno tiene su color: lima para jugar, celeste para tus partidas, dorado para la tienda.\nLa carga y el inicio usan el mismo estadio: cuando termina de cargar, el escudo se va y aparecen los botones.\nEntrar con Google Play y recuperar compras funcionan recién en la app de Android.\nFalta tu ok para pasarlo al juego.'}
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
