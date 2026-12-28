# de lo bajado, a trofeos del paquete: recorta el fondo, da metal a las siluetas y deja 256 px como maximo
import json,os,io,hashlib,base64,sys
import numpy as np,cv2
from PIL import Image
from cand import CAND
F=json.load(open('archivos.json'));F.update({k:v for d in json.load(open('busca.json')).values() for k,v in d.items()});F.update(json.load(open('fotos_t.json')))
SIL={'uru1':'oro','bol1':'oro','mex1':'plata','copa-usa':'plata','ven1':None};ELIGE=json.load(open('elige.json')) if os.path.exists('elige.json') else {}
_s={}
def quita(im):
    from rembg import remove,new_session
    m=ELIGE.get('modelo','isnet-general-use');_s.setdefault(m,new_session(m));return remove(im.convert('RGB'),session=_s[m],post_process_mask=True)
def blanco(im):
    a=np.array(im.convert('RGB'));h,w=a.shape[:2];m=np.zeros((h+2,w+2),np.uint8)
    for p in [(0,0),(w-1,0),(0,h-1),(w-1,h-1),(w//2,0),(0,h//2),(w-1,h//2)]:
        if a[p[1],p[0]].min()>225:cv2.floodFill(a.copy(),m,p,0,(14,)*3,(14,)*3,cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    al=255-cv2.GaussianBlur(cv2.dilate(m[1:-1,1:-1],np.ones((2,2))),(0,0),.7);return Image.fromarray(np.dstack([a,al]))
def metal(im,t):
    a=np.array(im.convert('RGBA'));al=a[...,3] if (a[...,3]<100).mean()>.1 and a[...,:3][a[...,3]>200].std()<40 else 255-cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2GRAY)
    h,w=al.shape;L=np.zeros((h,w));al8=(al>120)
    for y in range(h):
        x=np.flatnonzero(al8[y])
        if len(x):
            u=(np.arange(w)-x[0])/max(1,x[-1]-x[0]);L[y]=np.interp(u,[0,.08,.28,.42,.6,.85,1],[.42,.62,1.12,1.25,.92,.6,.4])
    L=cv2.GaussianBlur(L,(0,0),2)*np.linspace(1.04,.86,h)[:,None];c=np.array({'oro':(226,176,62),'plata':(188,196,208)}[t])
    d=cv2.distanceTransform(al8.astype(np.uint8),cv2.DIST_L2,3);L*=np.clip(.55+d/(h*.012)*.45,0,1);return Image.fromarray(np.dstack([np.clip(c*L[...,None],0,255),al]).astype(np.uint8))
def rosa(im): # el circulo rosado de atras: se va todo lo de ese color
    a=np.array(im);q=a[a[...,3]>250][:,:3];c=np.median(q[(q[:,0]>220)&(q[:,2]>140)&(q[:,2]<200)],axis=0);d=np.abs(a[...,:3].astype(int)-c).max(2);k=np.clip((d-10)/22,0,1)
    m=(d<12).astype(np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats(m);g=np.isin(lb,[j for j in range(1,n) if st[j,4]>60]).astype(np.uint8);z=cv2.dilate(g,np.ones((5,5)));al=np.where(g>0,0,np.where(z>0,a[...,3]*k,a[...,3]));return Image.fromarray(np.dstack([a[...,:3],al.astype(np.uint8)]))
sal={};cre={}
for t,L in CAND.items():
    o=ELIGE.get(t,None)
    if o=='no' or t=='copa-aut':continue
    for i,x in enumerate(L):
        if o is not None and i!=o:continue
        d='img/'+hashlib.md5(x.encode()).hexdigest()[:10]
        if not os.path.exists(d):continue
        im=Image.open(d);im.load();v=F['File:'+x];rgba=im.convert('RGBA');A=np.array(rgba)[...,3]
        if t.endswith('bel') or t=='bel1':im=rosa(rgba)
        elif t=='copa-uru':q=np.array(rgba).astype(float);g=q[...,:3].mean(2,keepdims=True)*1.25+18;q[:292,:,:3]=g[:292]*np.array([.97,1,1.05]);im=Image.fromarray(np.clip(q,0,255).astype(np.uint8))
        elif SIL.get(t):im=metal(rgba,SIL[t])
        elif (A<20).mean()>.08:im=rgba
        elif np.mean([np.array(im.convert('RGB'))[y,x2].min()>225 for y in(0,-1) for x2 in(0,-1)])>.7:im=blanco(im)
        else:im=quita(im)
        if t=='libertadores':q=np.array(im).astype(float);g=q[...,:3].mean(2,keepdims=True)*1.08;h=q.shape[0];k=np.interp(np.arange(h)/h,[0,.5,.62,1],[.85,.8,.45,.35])[:,None,None];q[...,:3]=q[...,:3]*(1-k)+g*k;im=Image.fromarray(np.clip(q,0,255).astype(np.uint8))
        a=np.array(im);m=(a[...,3]>40).astype(np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats(m)
        if n<2:print('vacia',t);continue
        k=[j for j in range(1,n) if st[j,4]>.02*st[1:,4].max()];a[...,3]=np.where(np.isin(lb,k)|(a[...,3]<=40)&False,a[...,3],0);ys,xs=np.nonzero(a[...,3]>40);im=Image.fromarray(a[max(0,ys.min()-1):ys.max()+2,max(0,xs.min()-1):xs.max()+2])
        s=256/max(im.size);im=im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS) if s<1 or max(im.size)<200 else im
        b=io.BytesIO();im.save(b,'WEBP',quality=88,method=6);sal[t]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode();cre[t]={'archivo':x,'autor':v['aut'],'licencia':v['lic'],'pagina':v['pag']};im.save(f'sal/{t}.png');break
json.dump(sal,open('trofeos.json','w'));json.dump(cre,open('creditos.json','w'),ensure_ascii=False,indent=1);print(len(sal),'listos',sum(map(len,sal.values()))//1024,'KB')
