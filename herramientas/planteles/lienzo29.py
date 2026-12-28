# Hoja "Carrera, retiro e historial" del lienzo, con capturas del juego. Antes: canvas.json bajado en /home/claude/lz
import json,base64,io
from PIL import Image
O='/home/claude/lz/';A='historia'
B=[('c-mjvit-844', 'hi-vitrina', '1. La vitrina de tu carrera', 0, 0, 1), ('c-mcvit-844', 'hi-vitrina-dt', 'La vitrina del técnico', 924, 0, 1), ('c-mjcar-844', 'hi-carrera', 'Mi carrera, con el botón para retirarte', 1848, 0, 1), ('c-mjadios-844', 'hi-retiro', '2. El retiro del futbolista', 0, 470, 1), ('c-mcadios-844', 'hi-retiro-dt', 'El retiro del técnico', 924, 470, 1), ('c-mjhist-844', 'hi-momentos', 'Ver mi historia: los momentos', 1848, 470, 1), ('c-lista-844', 'hi-historial', '3. Mi historial', 0, 940, 1), ('c-mjan-844', 'hi-anios', 'Ver mi historia: año por año', 924, 940, 1), ('c-p2-844', 'hi-trofeos', '4. El trofeo de cada copa, en el creador', 1848, 940, 1), ('c-mjadios-1180', 'hi-retiro-tab', 'El retiro, en tablet', 0, 1690, 0), ('c-lista-1180', 'hi-historial-tab', 'Mi historial, en tablet', 1260, 1690, 0)]
c=json.load(open(O+'canvas.json'));c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Vitrina, retiro e historial'}];c['launch']={'view':'canvas','page':A}
for f,n,t,x,y,tel in B:
    w,h=(844,390) if tel else (1180,820);b=io.BytesIO();Image.open(f'/home/claude/historial/{f}.png').convert('RGB').save(b,'WEBP',quality=88);k=n+'.dc.html'
    open(O+k,'w').write(f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{t}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: {w}px; height: {h}px; overflow: hidden; background: #0E1A36"><img src="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}" alt="{t}" style="display: block; width: {w}px; height: {h}px"></div>
</x-dc>
</body>
</html>
''')
    c['boards'][k]={'x':x,'y':y,'w':w,'h':h,'title':t,'page':A}
    if k not in c['order']:c['order'].append(k)
c['notes'].update({'hiT':{'x':0,'y':-280,'text':'Vitrina, retiro e historial','kind':'title1','maxW':1768,'page':A},'hiU':{'x':0,'y':1410,'text':'En tablet','kind':'title1','maxW':2440,'page':A}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)

