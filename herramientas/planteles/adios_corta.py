# el futbolista del debut, recortado de su fondo (con los huecos de la ropa), para la despedida en el tunel
import numpy as np,cv2
from PIL import Image
P='/home/claude/master-futbol/per/'
D=np.array(Image.open(P+'debut.webp').convert('RGBA'));X0,Y0,X1,Y1=1200,420,1620,1500
base=D[Y0:Y1,X0:X1].copy();outs=[]
for t in (0,1,2):
    im=base.copy()
    if t:
        q=Image.open(P+f'debut{t}.webp').convert('RGBA');q=q.resize((336,792),Image.LANCZOS);c=Image.fromarray(im);c2=Image.new('RGBA',c.size);c2.paste(q,(1244-X0,432-Y0))
        a=np.array(c2).astype(float);b=im.astype(float);f=a[...,3:]/255;im=np.dstack([(a[...,:3]*f+b[...,:3]*(1-f)),np.where(a[...,3]>200,a[...,3],b[...,3])]).astype(np.uint8)
    al=im[...,3]
    rgb=im[...,:3].astype(float)*(al[...,None]/255.)+np.array([230,20,200])*(1-al[...,None]/255.)
    Image.fromarray(rgb.astype(np.uint8)).save(f'fig{t}.png');Image.fromarray(im).save(f'src{t}.png');outs.append(Image.fromarray(rgb.astype(np.uint8)))
o=Image.new('RGB',(1260,1080));[o.paste(x,(i*420,0)) for i,x in enumerate(outs)];o.save('figs.png')
