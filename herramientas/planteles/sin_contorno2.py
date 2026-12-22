import json,io,base64,sys,numpy as np,cv2
sys.path.insert(0,'/home/claude/scripts')
from PIL import Image
from contorno import lum,FON
from blanco import limpiar
C=json.load(open('/home/claude/img/contornos.json'))
im=lambda u:Image.open(io.BytesIO(base64.b64decode(u.split(',',1)[1]))).convert('RGBA')
def sale(i):
    q=io.BytesIO();i.thumbnail((96,96),Image.LANCZOS);i.save(q,'WEBP',quality=90,method=6);return'data:image/webp;base64,'+base64.b64encode(q.getvalue()).decode()
def fino(i,g=3):
    a=np.array(i);p=3;b=np.pad(a,((p,p),(p,p),(0,0)));al=b[...,3].astype(np.float32)
    h=cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(g,g)));h=np.maximum(cv2.GaussianBlur(h,(3,3),.6),al)/255.;f=al/255.
    rgb=(b[...,:3]*f[...,None]+np.array([226,232,243])*(h-f)[...,None])/np.maximum(h,1e-3)[...,None]
    return Image.fromarray(np.dstack([np.clip(rgb,0,255),h*255]).astype(np.uint8))
PIERDEN={'Athletico Paranaense','OH Leuven','Modena','Montego Bay United','Bolton Wanderers','NorthEast United','Universidad San Martín','Club Sando','Central Coast Mariners','Cumbayá','Real Sando','AC Port of Spain'}
OUT={};A=[];B=[]
for n,id,nom,act,ori,wa,wo in C:
    if wa<.5: continue # a este no se le puso contorno
    o=ori
    if wo>.5 or (np.array(im(ori))[...,3]>200).mean()>.97:
        try:o=limpiar(ori) or None
        except Exception:o=None
        if not o:continue
    i=im(o);a=np.array(i);m=a[...,3]>128;L=lum(a[...,:3].astype(float));k=(np.maximum(L,FON)+.05)/(np.minimum(L,FON)+.05)
    ve=(k[m]>=2.3).mean()
    if ve>=.24 and nom not in PIERDEN and not nom.startswith('Club Sando'): u=sale(i);A.append((nom,round(ve,2),u))
    else: u=sale(fino(i,5 if ve<.05 else 3));B.append((nom,round(ve,2),u))
    OUT.setdefault(n,{})[id]=u
print('sin contorno',len(A),'contorno fino',len(B));print([b[:2] for b in B]);print(sorted(A,key=lambda x:x[1])[:0])
json.dump(OUT,open('/home/claude/img/nuevos.json','w'))
A.sort(key=lambda x:x[1]);W=16;T=A+[None]*((-len(A))%W)+B
R=Image.new('RGB',(W*118,((len(T)-1)//W+1)*120),(20,33,68))
for q,t in enumerate(T):
    if t:
        i=im(t[2]);i.thumbnail((104,104));R.paste(i,(q%W*118+7,q//W*120+6),i)
R.save('/home/claude/img/esc.png')
