import numpy as np,cv2,os
from PIL import Image
from scipy import ndimage as N
# 1. el futbolista, tres veces
for t in (0,1,2):
    rgb=np.array(Image.open(f'fig{t}.png'));src=np.array(Image.open(f'src{t}.png'));H,W=rgb.shape[:2];al=src[...,3]
    m=np.full((H,W),cv2.GC_BGD,np.uint8)
    caja=np.zeros((H,W),np.uint8)
    cv2.fillPoly(caja,[np.array([[125,25],[275,25],[285,170],[350,215],[366,370],[366,600],[335,625],[335,780],[338,1025],[240,1015],[215,1045],[55,1040],[60,990],[120,950],[120,700],[95,645],[48,620],[70,380],[85,260],[150,195],[120,140]])],1)
    ropa=(al<235).astype(np.uint8);ropa=cv2.morphologyEx(ropa,cv2.MORPH_OPEN,np.ones((5,5)))*caja
    m[caja>0]=cv2.GC_PR_BGD;m[cv2.dilate(ropa,np.ones((9,9)))>0]=cv2.GC_PR_FGD;m[ropa>0]=cv2.GC_FGD
    for pl in ([[205,60],[255,60],[250,130],[185,160],[160,140],[165,80]],[[95,380],[140,370],[110,520],[75,590]],[[320,370],[350,365],[345,480],[325,580]],[[90,1010],[180,1010],[185,1025],[95,1020]],[[262,980],[320,980],[320,1000],[275,995]],[[140,725],[185,725],[185,775],[140,775]],[[260,725],[300,725],[300,765],[270,765]]):cv2.fillPoly(m,[np.array(pl)],int(cv2.GC_FGD))
    m[caja==0]=cv2.GC_BGD
    cv2.grabCut(cv2.cvtColor(rgb,cv2.COLOR_RGB2BGR),m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    f=((m==1)|(m==3)).astype(np.uint8);f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((3,3)));f=cv2.morphologyEx(f,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    lb,n=N.label(f);s=N.sum(f,lb,range(1,n+1));f=(lb==1+int(np.argmax(s))).astype(np.uint8);f=N.binary_fill_holes(f).astype(np.float32) if t<0 else f.astype(np.float32)
    lu=rgb.max(2);os_=(lu<62)&(cv2.dilate(f,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))>0)&(caja>0);os_[:32]=0;f=np.maximum(f,os_.astype(np.float32));f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((3,3)))
    a=cv2.GaussianBlur(f,(0,0),1.1);a=np.clip((a-.45)*2.6,0,1)
    out=src.copy();out[...,3]=(src[...,3]*a).astype(np.uint8);Image.fromarray(out).save(f'capa{t}.png')
# 2. el tunel sin el futbolista
g=np.array(Image.open('/home/claude/master-futbol/docs/pedidos-imagenes/16-retiro.jpg').convert('RGB'))[206:658,48:428].astype(np.float32);H,W=g.shape[:2]
x0,x1=128,262
for y in range(62,H-8):
    a,b=(x0,x1) if y<285 else (145,232)
    if y>=305:a,b=(142,232)
    w=b-a;L=g[y,max(0,a-w):a][::-1];R=g[y,b:b+w][::-1]
    if len(L)<w:L=np.concatenate([L,np.repeat(L[-1:],w-len(L),0)])
    if len(R)<w:R=np.concatenate([np.repeat(R[:1],w-len(R),0),R])
    k=np.linspace(0,1,w)[:,None];k=k*k*(3-2*k)
    if y<285: # no meter la pared del tunel en la tribuna
        n=32;L=np.tile(np.concatenate([g[y,a-n:a][::-1],g[y,a-n:a]]),(3,1))[:w];R=np.tile(np.concatenate([g[y,b:b+n],g[y,b:b+n][::-1]]),(3,1))[-w:]
    e=min(1,(y-61)/14);g[y,a:b]=(L*(1-k)+R*k)*e+g[y,a:b]*(1-e)
g=np.clip(g,0,255).astype(np.uint8)[4:-6,6:-6];H,W=g.shape[:2];g=cv2.resize(g,(W*2,H*2),interpolation=cv2.INTER_LANCZOS4)
g=cv2.edgePreservingFilter(g,flags=1,sigma_s=14,sigma_r=.22)
Image.fromarray(g).save('tunel.png');print(g.shape)
o=Image.new('RGB',(1260+800,1080),'#9aa');[o.paste(c,(i*420,0),c) for i,c in enumerate(Image.open(f'capa{t}.png') for t in range(3))];o.paste(Image.open('tunel.png'),(1270,0));o.save('ver.png')

import shutil;os.makedirs('per',exist_ok=True)
for t in range(3):Image.open(f'capa{t}.png').save(f'per/adios{t}.webp',quality=86,method=6,alpha_quality=90)
Image.open('tunel.png').save('per/tunel.webp',quality=74,method=6);print({f:os.path.getsize('per/'+f)//1024 for f in os.listdir('per')},Image.open('tunel.png').size)
