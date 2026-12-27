# Antes de recorta_copas.py cuando la lámina viene en JPG: el color del borde llega dentado. Rehace el contorno a 3 veces el tamaño, liso, y lo deja sobre verde puro. python3 alisa_copas.py LAMINA.jpg SALIDA.png
import sys,numpy as np
from PIL import Image
from scipy import ndimage as N
I=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)/255;K=3
V=np.median(np.concatenate([I[:6].reshape(-1,3),I[-6:].reshape(-1,3)]),0);ex=np.clip((I[...,1]-np.maximum(I[...,0],I[...,2]))/(V[1]-max(V[0],V[2])),0,1)
H,W=ex.shape;up=lambda m,o:np.asarray(Image.fromarray(m.astype(np.float32),'F').resize((W*K,H*K),o))
e=N.gaussian_filter(up(N.gaussian_filter(ex,.75),Image.BICUBIC),1.6);a=np.clip((.50-e)/.30+.5,0,1);a=a*a*(3-2*a)
C=np.stack([up(I[...,k],Image.LANCZOS) for k in range(3)],-1).clip(0,1)
# el color de la orilla se toma del punto limpio más cercano hacia adentro
li=e<.10;ix=N.distance_transform_edt(~li,return_distances=False,return_indices=True);o=(~li)&(a>0);C[o]=C[ix[0][o],ix[1][o]]
c=N.gaussian_filter(C,(1.1,1.1,0));C[o]=c[o];C[...,1]=np.where(o,np.minimum(C[...,1],C[...,0]*.8),C[...,1]);C[...,1]=np.minimum(C[...,1],np.maximum(C[...,0],C[...,2]))
R=C*a[...,None]+np.array([0,1,0],np.float32)*(1-a[...,None]);Image.fromarray((R*255).round().astype('uint8')).save(sys.argv[2])
