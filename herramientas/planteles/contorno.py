import json,base64,io,numpy as np,cv2
from PIL import Image
def lin(c): c=c/255.;return np.where(c<=.03928,c/12.92,((c+.055)/1.055)**2.4)
def lum(a): return .2126*lin(a[...,0])+.7152*lin(a[...,1])+.0722*lin(a[...,2])
FON=float(lum(np.array([[0x17,0x25,0x48]],float))[0])
def contornear(uri,siempre=False):
    """si casi todo el escudo se confunde con el panel azul, le suma un contorno blanco"""
    im=Image.open(io.BytesIO(base64.b64decode(uri.split(',',1)[1]))).convert('RGBA');a=np.array(im);m=a[...,3]>128
    if not m.any(): return None
    L=lum(a[...,:3].astype(float));k=(np.maximum(L,FON)+.05)/(np.minimum(L,FON)+.05)
    bd=m&~(cv2.erode(np.pad(m,3).astype(np.uint8),np.ones((5,5),np.uint8))[3:-3,3:-3]>0)
    if not siempre and not((k[m]<1.75).mean()>.5 and (k[bd]<1.75).mean()>.55): return None
    p=4;b=np.pad(a,((p,p),(p,p),(0,0)));al=b[...,3].astype(np.float32)
    h=cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)));h=cv2.GaussianBlur(h,(3,3),.7);h=np.maximum(h,al)/255.
    f=al/255.;rgb=(b[...,:3]*f[...,None]+255*(h-f)[...,None])/np.maximum(h,1e-3)[...,None]
    o=Image.fromarray(np.dstack([np.clip(rgb,0,255),h*255]).astype(np.uint8));o.thumbnail((96,96),Image.LANCZOS)
    q=io.BytesIO();o.save(q,'WEBP',quality=90,method=6);return'data:image/webp;base64,'+base64.b64encode(q.getvalue()).decode()
