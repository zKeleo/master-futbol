import cv2,numpy as np
im=cv2.imread('/mnt/user-data/uploads/96fd1d72-image.jpg').astype(np.float32);H,W=im.shape[:2]
x0,y0,x1,y1=190,636,836,842;c=im[y0:y1,x0:x1];S=3
c=cv2.resize(c,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4).clip(0,255)
mx=c.max(2)
b=(mx>92).astype(np.uint8)
n,l,st,ce=cv2.connectedComponentsWithStats(b,8);keep=np.zeros_like(b)
for i in range(1,n):
    x,y,w,h,a=st[i];cx,cy=x/S+x0,y/S+y0;hh=h/S;ww=w/S
    ok=a>2000 and hh<115 and ww<140 and (x>3 and y>3 and x+w<b.shape[1]-3 and y+h<b.shape[0]-3)
    if a>300: print(i,round(cx),round(cy),round(ww),round(hh),a,ok)
    if ok: keep[l==i]=1
# relleno de los huecos (el metal tiene partes oscuras) y borde suave
cn,hi=cv2.findContours(keep,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);m=keep*255
m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6);al=np.clip((m-70)/115,0,1)
cv2.imwrite('nm_mask.png',(al*255).astype(np.uint8))
# contorno azul oscuro atrás, para que se lea arriba de las tribunas
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27));P=40
al=cv2.copyMakeBorder(al,P,P,P,P,cv2.BORDER_CONSTANT);c=cv2.copyMakeBorder(c,P,P,P,P,cv2.BORDER_CONSTANT)
o=cv2.GaussianBlur(cv2.dilate(al,k),(0,0),1.4);navy=np.array([40,18,9],np.float32)
A=al+o*(1-al);rgb=(c*al[...,None]+navy*(o*(1-al))[...,None])/np.maximum(A,1e-4)[...,None]
out=np.dstack([rgb.clip(0,255),A*255]).astype(np.uint8);ys,xs=np.where(A>.02);out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
cv2.imwrite('nombre.png',out);print(out.shape)
