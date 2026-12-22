# Vuelve a poner el escudo original en los clubes a los que se les había agregado un contorno blanco
import json,glob,io,base64,sys,numpy as np
sys.path.insert(0,'/home/claude/scripts')
from PIL import Image
O={}
for f in ['/mnt/user-data/uploads/'+x for x in('ecfb33c7-sudamerica-con-escudos.json','71b67951-sudamerica-completo.json','993eb068-europa-completo.json','46379376-mundo-completo.json')]:
    for t in json.load(open(f)).get('equipos',[]):
        e=t.get('escudo') or ''
        if e.startswith('data:'):O.setdefault((t['n'],t.get('p')),[]).append(e)
im=lambda u:Image.open(io.BytesIO(base64.b64decode(u.split(',',1)[1]))).convert('RGBA')
def blanco(i):
    a=np.array(i);m=a[...,3]>200
    from scipy import ndimage as nd
    b=m&~nd.binary_erosion(m,iterations=2,border_value=0);return (a[b][:,:3].min(1)>225).mean() if b.any() else 0
C=[]
for n in('sudamerica','europa','norteamerica','asia','africa'):
    d=json.load(open(f'/home/claude/pq/{n}.json'))
    for t in d['equipos']:
        e=t.get('escudo') or '';o=O.get((t['n'],t['p']))
        if not e.startswith('data:') or not o or e in o:continue
        C.append((n,t['id'],t['n'],e,o[0],round(blanco(im(e)),2),round(blanco(im(o[0])),2)))
print(len(C),'distintos del original');print([(c[0],c[2],c[5],c[6]) for c in C][:90])
json.dump(C,open('/home/claude/img/contornos.json','w'))
W=16;R=Image.new('RGB',(W*118,((len(C)-1)//W+1)*250),(20,33,68))
for k,c in enumerate(C):
    for q,u in((0,c[3]),(1,c[4])):
        i=im(u);i.thumbnail((104,104));R.paste(i,(k%W*118+7,k//W*250+6+q*118),i)
R.save('/home/claude/img/esc.png');print(R.size)
