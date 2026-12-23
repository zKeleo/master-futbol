import json,io,base64,sys
import numpy as np
from PIL import Image
from contorno import contornear
from blanco import limpiar
O='/home/claude/datos/'
d=json.load(open('/mnt/user-data/uploads/46379376-mundo-completo.json'))
N={t['id']:t for t in d['equipos']}
e={k:t['escudo'] for k,t in N.items() if (t.get('escudo')or'').startswith('data:image/')}
print(len(N),'con imagen',len(e),'sin',[t['n'] for k,t in N.items() if k not in e])
lk={}
for a in('europa','norteamerica','asia','africa'):
    for x in json.load(open(O+a+'-links.json')): lk[x['id']]=(a,x['n'],x['p'])
print('ids que no coinciden',[(k,t['n'],lk.get(k)) for k,t in N.items() if k not in lk or lk[k][1]!=t['n']][:10])
ims={};malos=[];lim=con=0;por={}
for k,s in e.items():
    try: im=Image.open(io.BytesIO(base64.b64decode(s.split(',',1)[1]))).convert('RGBA')
    except Exception as x: malos.append((N[k]['n'],str(x)));continue
    a=np.asarray(im)
    if (a[...,3]>128).mean()<.02 or min(im.size)<12: malos.append((N[k]['n'],im.size,'vacio'));continue
    try: q=limpiar(s)
    except Exception: q=None
    if q: s=q;lim+=1
    q=contornear(s)
    if q: s=q;con+=1
    ims[k]=s;por.setdefault(lk[k][0],{})[k]=s
print('malos',malos,'fondo blanco sacado',lim,'contorno',con)
for a,m in por.items():
    v=json.load(open(O+f'escudos-{a}.json')) if a=='europa' else {}
    v.update(m);json.dump(v,open(O+f'escudos-{a}.json','w'));print(a,len(v))
ks=sorted(ims,key=lambda k:int(k[1:]));W=26
for h in range(0,len(ks),338):
    g=ks[h:h+338];c=Image.new('RGB',(W*60,((len(g)+W-1)//W)*72),'#172548')
    from PIL import ImageDraw
    dr=ImageDraw.Draw(c)
    for i,k in enumerate(g):
        im=Image.open(io.BytesIO(base64.b64decode(ims[k].split(',',1)[1]))).convert('RGBA');im.thumbnail((52,52));x,y=(i%W)*60,(i//W)*72
        c.paste(im,(x+(60-im.width)//2,y+(54-im.height)//2),im);dr.text((x+2,y+57),N[k]['n'][:10],fill='#A7B2C8')
    c.save(f'/home/claude/img/esc-mu{h//338}.png')
