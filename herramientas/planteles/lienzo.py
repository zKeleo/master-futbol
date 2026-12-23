import re,html,base64,json,os
G='/home/claude/master-futbol/';O='/home/claude/lienzo/project/';os.makedirs(O,exist_ok=True)
def fuente(m): return 'url(data:font/woff2;base64,'+base64.b64encode(open(G+m.group(1),'rb').read()).decode()+')'
def hoja(src,dst,tit,w,h):
    s=open(f'/home/claude/img/{src}.html').read()
    s=re.sub(r'url\("?(fuentes/[^)"]+)"?\)',fuente,s)
    s=s.replace('</head>','<style>.bv-esc.llega{animation:none}</style></head>')
    d=f'<!doctype html>\n<html lang="es"><head><meta charset="utf-8"><title>{tit}</title><script src="./support.js"></script></head>\n<body><x-dc><helmet><style>body{{margin:0}}</style></helmet>\n<iframe title="{tit}" width="{w}" height="{h}" style="display:block;border:0;width:{w}px;height:{h}px" srcdoc="{html.escape("<!doctype html>"+s)}"></iframe>\n</x-dc></body></html>'
    open(O+dst,'w').write(d)
B=[('tel-1oferta','q-oferta-tel.dc.html','1. Al abrir el juego (celular)',0,0,844,390),
('tel-2baja','q-bajando-tel.dc.html','2. Mientras se baja',0,470,844,390),
('tel-3listo','q-listo-tel.dc.html','3. Terminó: aparecen los escudos',0,940,844,390),
('tel-5pais','q-pais-tel.dc.html','4. Elegís tu país',0,1410,844,390),
('tab-1oferta','q-oferta-tab.dc.html','Al abrir el juego (tablet)',924,0,1180,820),
('tel-4error','q-error-tel.dc.html','Si se corta internet',924,940,844,390),
('tel-6inv','q-sin-tel.dc.html','Jugar sin paquete: clubes inventados',924,1410,844,390)]
c=json.load(open('/home/claude/canvas.json'))
c['pages']=[p for p in c['pages'] if p['id']!='paquete']+[{'id':'paquete','name':'Descargar paquete'}]
c['launch']={'view':'canvas','page':'paquete'}
for src,dst,t,x,y,w,h in B:
    hoja(src,dst,t,w,h); c['boards'][dst]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':'paquete'}
    if dst not in c['order']: c['order'].append(dst)
c['notes']['qT']={'x':0,'y':-280,'text':'Descargar el paquete al empezar','kind':'title1','maxW':2104,'page':'paquete'}
c['notes']['qS']={'x':0,'y':1880,'w':820,'size':'m','fill':'green','page':'paquete','text':'El botón lima baja el paquete. Los escudos de colores se prenden a medida que avanza la descarga y al final se cambian por los de verdad.\nSin paquete, el juego inventa clubes, colores y niveles distintos en cada partida.\nEsta pantalla sale en una partida nueva. Las partidas que ya tenés empezadas siguen igual.'}
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
