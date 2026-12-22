# Recorta el escudo entero del logo del usuario, con borde suave
import cv2,numpy as np
from PIL import Image
im=cv2.imread('/mnt/user-data/uploads/96fd1d72-image.jpg');K=4
D=[(512,172.5),(830,286),(829,330),(828.5,364),(836,372),(834,400),(829,430),(824,460),(812,515),(798,560),(784,602),(773,626),(861,626.5),(833,667),(856,777),(820,795),(771,787),(781,858.5),(750,870.5),(655,857),(620,880),(580,906),(545,927),(512,942.5)]
C=[(512,81),(540.5,118),(533,126),(530.5,137),(535,150),(547,161),(566,165.5),(584,161),(594,151),(596,143),(592,137.5),(633,120),(601,203),(600,215),(512,215)]
F=[(570,118),(575.5,135),(572.5,143),(578,157),(566,159.5),(552,157),(541.5,148.5),(555,142),(556,138),(555,130)]
m=np.zeros((1024*K,1024*K),np.uint8);esp=lambda P:[(1024-x,y) for x,y in P]
q=lambda P:np.round(np.array(P)*K).astype(np.int32)
cv2.fillPoly(m,[q(D+esp(D)[::-1])],255);cv2.fillPoly(m,[q(C+esp(C)[::-1])],255)
for P in(F,esp(F)):cv2.fillPoly(m,[q(P)],255)
m=cv2.erode(m,np.ones((3,3),np.uint8));m=cv2.resize(m,(1024,1024),interpolation=cv2.INTER_AREA)
o=np.dstack([im,m]);ys,xs=np.where(m>4);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]
i=Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGRA2RGBA));i=i.resize((round(i.width*.74),round(i.height*.74)),Image.LANCZOS);i.save('escudo.webp',quality=86,method=6,alpha_quality=92);i.save('escudo.png')
import os;print(i.size,os.path.getsize('escudo.webp')//1024,'KB')
