# Hoja "Contratos y cláusulas" del lienzo, con capturas del juego. Antes: canvas.json bajado en /home/claude/lz
import json,base64,io
from PIL import Image
O='/home/claude/lz/';A='contratos'
B=[('2-contratos','rn-lista','1. A quién se le termina el contrato',0,0,1),('3-renovar','rn-hablar','2. Renovarle',924,0,1),('4-clausula','rn-clausula','3. Pagaron la cláusula de uno tuyo',0,470,1),('4d-se-va','rn-seva','4. Si se va',924,470,1),('4c-se-queda','rn-queda','5. Si se queda',1848,470,1),('1-semana','rn-semana','El aviso en La semana',1848,0,1),('3-renovar-1180','rn-hablar-tab','Renovarle, en tablet',0,1220,0),('4-clausula-1180','rn-clausula-tab','La cláusula, en tablet',1260,1220,0)]
c=json.load(open(O+'canvas.json'));c['pages']=[p for p in c['pages'] if p['id']!=A]+[{'id':A,'name':'Contratos y cláusulas'}];c['launch']={'view':'canvas','page':A}
for f,n,t,x,y,tel in B:
    w,h=(844,390) if tel else (1180,820);b=io.BytesIO();Image.open(f'/home/claude/r66/{f}.png').convert('RGB').save(b,'WEBP',quality=88);k=n+'.dc.html'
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
c['notes'].update({'rnT':{'x':0,'y':-280,'text':'Contratos y cláusulas','kind':'title1','maxW':1768,'page':A},'rnU':{'x':0,'y':940,'text':'En tablet','kind':'title1','maxW':2440,'page':A}})
json.dump(c,open(O+'canvas.json','w'),ensure_ascii=False,indent=1)
