# Personajes de Nano Banana -> capas para el juego. La ropa blanca pasa a ser sombra (negro transparente) y abajo va el color del club, recortado con un trazo.
# Salen: out/*.webp y trazos.json. Entradas: f1..f4 (futbolistas), t (técnicos), d1..d3 (debut), p (la prueba), o (la oficina)
import cv2,numpy as np,json
from PIL import Image
K=2;TR={}
def lee(f):
    im=cv2.imread(f+'.jpg');return cv2.resize(im,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4)
def ropa(im,zona,cierra=7,minimo=900,gris=30):
    z=np.zeros(im.shape[:2],np.uint8)
    for p in zona:cv2.fillPoly(z,[np.int32(np.array(p)*K)],255)
    b,g,r=[im[...,i].astype(int) for i in range(3)];mx=np.maximum(np.maximum(b,g),r);mn=np.minimum(np.minimum(b,g),r)
    m=((mx-mn<gris)&(mx>105)).astype(np.uint8)*255&z
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(cierra*K)+1,)*2))
    n,l,s,_=cv2.connectedComponentsWithStats(m);o=np.zeros_like(m)
    for i in range(1,n):
        if s[i,4]>minimo*K*K:o[l==i]=255
    # tapa agujeros chicos
    inv=cv2.bitwise_not(o);n,l,s,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,n):
        if s[i,4]<120*K*K:o[l==i]=255
    return o
def trazo(m,x0=0,y0=0,eps=.55,minimo=150):
    m=cv2.dilate(m,np.ones((3,3),np.uint8));cs,_=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);d=''
    for c in cs:
        if cv2.contourArea(c)<minimo*K*K:continue
        a=cv2.approxPolyDP(c,eps*K,True)[:,0]/K-[x0,y0];d+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in a)+'Z'
    return d
def clave(im): # el verde afuera, sin borde verde
    b,g,r=[im[...,i].astype(float) for i in range(3)];e=g-np.maximum(r,b);a=1-np.clip((e-28)/62,0,1);a=cv2.GaussianBlur(a.astype(np.float32),(0,0),.7);a=np.clip((a-.25)/.62,0,1)
    o=im.astype(float).copy();t=np.maximum(r,b)+6;o[...,1]=np.minimum(g,t);return o,a
def capa(im,a,m): # donde hay ropa, solo queda la sombra
    m=cv2.dilate(m,np.ones((3,3),np.uint8))
    lum=im.astype(float).mean(2);f=cv2.GaussianBlur(m,(0,0),.8).astype(float)/255
    som=np.clip(1-(lum-12)/(243-12),0,1);som[som<.025]=0
    o=np.dstack([im[...,2]*(1-f),im[...,1]*(1-f),im[...,0]*(1-f),255*(a*(1-f)+som*a*f)]);return np.clip(o,0,255).astype(np.uint8)
def guarda(o,n,caja=None,q=84):
    if caja:x0,y0,x1,y1=[int(v*K) for v in caja];o=o[y0:y1,x0:x1]
    Image.fromarray(o,'RGBA').save(f'out/{n}.webp',quality=q,alpha_quality=90,method=6)
import os
# --- futbolistas: caja de 300x480, igual para todos
COR=[0,325,649,974];CJ=(35,140,335,620)
base=lee('f1');m1=ropa(base,[[(38,295),(332,295),(332,756),(38,756)]])
hem=665
cam=m1.copy();cam[int(664*K):]=0;TR['camiseta']=trazo(cam,CJ[0],CJ[1])
o,a=clave(base);kit=capa(o,a,m1);md1=cv2.dilate(m1,np.ones((3,3),np.uint8));kit=capa(o,a,md1);s=kit.copy();s[...,3]=(s[...,3]*(cv2.GaussianBlur(md1,(0,0),.8)/255.)).astype(np.uint8);s[...,:3]=0;guarda(s,'ropa',CJ,80)
nf=0
for i in range(1,5):
    im=lee(f'f{i}');o,a=clave(im)
    for dx in COR:
        x0=int(dx*K);H=im.shape[0];M=np.zeros((H,im.shape[1]),np.uint8);w=im.shape[1]-x0;M[:,x0:]=m1[:,:w]
        M[:,x0+int(338*K):]=0
        M=cv2.dilate(M,np.ones((3,3),np.uint8))
        f=cv2.GaussianBlur(M,(0,0),.8)/255.;q=np.dstack([o[...,2],o[...,1],o[...,0],255*a*(1-f)]);q=np.clip(q,0,255).astype(np.uint8)
        guarda(q,f'f{nf}',(CJ[0]+dx,CJ[1],CJ[2]+dx,CJ[3]));nf+=1
# --- técnicos
im=lee('t');o,a=clave(im);mt=ropa(im,[[(30,285),(340,285),(340,756),(30,756)]]);c=mt.copy();c[int(664*K):]=0;TR['campera']=trazo(c,CJ[0],CJ[1])
mtd=cv2.dilate(mt,np.ones((3,3),np.uint8));kit=capa(o,a,mtd);s=kit.copy();s[...,3]=(s[...,3]*(cv2.GaussianBlur(mtd,(0,0),.8)/255.)).astype(np.uint8);s[...,:3]=0;guarda(s,'ropat',CJ,80)
mg=ropa(im,[[(1105,150),(1212,150),(1212,234),(1160,222),(1105,234)]],5,300);TR['gorra']=trazo(mg,CJ[0]+974,CJ[1])
for j,dx in enumerate(COR):
    x0=int(dx*K);M=np.zeros(mt.shape,np.uint8);M[:,x0:]=mt[:,:mt.shape[1]-x0];M[:,x0+int(338*K):]=0;M=cv2.dilate(M,np.ones((3,3),np.uint8));f=cv2.GaussianBlur(M,(0,0),.8)/255.
    q=np.dstack([o[...,2],o[...,1],o[...,0],255*a*(1-f)]).clip(0,255).astype(np.uint8)
    if j==3:
        g=capa(o,a,mg);w=mg>0;w=cv2.dilate(mg,np.ones((3,3),np.uint8))>0;q[w]=g[w]
    guarda(q,f't{j}',(CJ[0]+dx,CJ[1],CJ[2]+dx,CJ[3]))
o2,a2=clave(lee('t2')) # los otros cuatro, misma pose y misma campera
for j,dx in enumerate(COR):
    x0=int(dx*K);M=np.zeros(mt.shape,np.uint8);M[:,x0:]=mt[:,:mt.shape[1]-x0];M[:,x0+int(338*K):]=0;M=cv2.dilate(M,np.ones((3,3),np.uint8));f=cv2.GaussianBlur(M,(0,0),.8)/255.
    guarda(np.dstack([o2[...,2],o2[...,1],o2[...,0],255*a2*(1-f)]).clip(0,255).astype(np.uint8),f't{4+j}',(CJ[0]+dx,CJ[1],CJ[2]+dx,CJ[3]))
# la misma escena con otro futbolista: solo la cabeza y las manos, con borde difuso y sin la ropa
def parche(base,otra,mr,zonas,caja,n):
    A,B=lee(base),lee(otra);d=(cv2.GaussianBlur(np.abs(A.astype(int)-B).max(2).astype(np.float32),(0,0),3)>9).astype(np.uint8)*255;z=np.zeros_like(d)
    for x0,y0,x1,y1 in zonas:z[y0*K:y1*K,x0*K:x1*K]=255
    d=cv2.morphologyEx(d&z,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)));k,l,st,_=cv2.connectedComponentsWithStats(d);d[~np.isin(l,[i for i in range(1,k) if st[i,4]>700*K*K])]=0
    p=cv2.GaussianBlur(cv2.dilate(d,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21))).astype(np.float32)/255,(0,0),4);p=np.clip(p*1.6,0,1);f=cv2.GaussianBlur(cv2.dilate(mr,np.ones((3,3),np.uint8)),(0,0),.8)/255.
    guarda(np.dstack([B[...,2],B[...,1],B[...,0],255*p*(1-f)]).clip(0,255).astype(np.uint8),n,caja,82)
# --- el debut
CP=(622,216,790,612)
ZD=[[(690,298),(742,298),(764,316),(778,394),(759,402),(764,497),(768,580),(645,580),(655,497),(668,402),(644,394),(652,332),(666,312)],[(656,590),(706,590),(706,650),(700,716),(664,716),(658,650)],[(724,584),(774,584),(774,640),(768,702),(736,702),(728,650)]]
ds=[lee(f'd{i}') for i in (1,2,3)];md=ropa(ds[0],ZD,.5,260) # sin cerrar huecos: el contorno negro separa la ropa del fondo claro
mb=np.zeros_like(md);cv2.fillPoly(mb,[np.int32(np.array([(946.5,305.3),(1090,295.6),(1228,285.6),(1229,315.8),(1090,325),(1010,331),(946.5,332.3)])*K)],255)
# la escena entera es la del primero; los otros dos son un parche de borde difuso, sin la ropa
guarda(capa(ds[0],np.ones(ds[0].shape[:2]),cv2.bitwise_or(md,mb)),'debut',None,76)
n,l,st,ce=cv2.connectedComponentsWithStats(md) # cada pieza suelta va a la prenda que le toca por altura
for k,(p,q) in {'dCam':(0,508),'dSho':(508,585),'dMed':(585,756)}.items():TR[k]=trazo(np.isin(l,[i for i in range(1,n) if p*K<=ce[i][1]<q*K]).astype(np.uint8)*255,minimo=20)
print('ropa',[(round(ce[i][1]/K),st[i,4]//4) for i in range(1,n)]);TR['dBan']=trazo(mb)
x0,y0,x1,y1=[v*K for v in CP];pl=np.zeros(md.shape,np.float32);pl[y0+16:y1-16,x0+16:x1-16]=1;pl=cv2.GaussianBlur(pl,(0,0),6)
f=cv2.GaussianBlur(cv2.dilate(md,np.ones((3,3),np.uint8)),(0,0),.8)/255.
for i in (1,2):guarda(np.dstack([ds[i][...,2],ds[i][...,1],ds[i][...,0],255*pl*(1-f)]).clip(0,255).astype(np.uint8),f'debut{i}',CP)
if os.path.exists('out/debut0.webp'):os.remove('out/debut0.webp')
# --- la oficina
im=lee('o');mo=ropa(im,[[(135,275),(330,275),(420,330),(545,520),(500,590),(620,600),(618,756),(185,756),(135,560)]],7,600,13);cv2.fillPoly(mo,[np.int32(np.array([(208,596),(245,618),(247,632),(255,745),(231,745),(214,640)])*K)],0);guarda(capa(im,np.ones(im.shape[:2]),mo),'oficina',None,72);TR['oPibe']=trazo(mo)
for i in (1,2):parche('o',f'o{i+1}',mo,[(235,110,430,345),(265,540,400,665),(470,540,595,645)],(230,110,600,670),f'oficina{i}')
# --- la prensa: r1 castaño, r2 negro con rulos y r3 rubio (de estos, solo el parche)
im=lee('r1');mr=ropa(im,[[(560,255),(720,255),(800,320),(875,520),(875,650),(400,650),(400,520),(440,340)]],3,300,20);guarda(capa(im,np.ones(im.shape[:2]),mr),'prensa',None,76);TR['rPibe']=trazo(mr)
for i in (1,2):parche('r1',f'r{i+1}',mr,[(550,65,780,350),(600,555,810,665)],(545,65,810,670),f'prensa{i}')
for i in (0,1,2):
 im=lee(f'r{i+1}');bb,gg,rr=[im[...,q].astype(int) for q in range(3)];fo=((bb-rr>26)&(gg-rr>6)&(bb>46)).astype(np.uint8)*255;fo[int(560*K):]=0;fo=cv2.morphologyEx(fo,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));cv2.fillPoly(fo,[np.int32(np.array([(958,490),(1022,490),(1022,650),(958,650)])*K)],0)
 n,l,st,_=cv2.connectedComponentsWithStats(fo);fo[~np.isin(l,[q for q in range(1,n) if st[q,4]>1500*K*K])]=0;TR['rFon'+(str(i) if i else '')]=trazo(cv2.erode(fo,np.ones((3,3),np.uint8)),eps=.8)
# la mesa sola, con micrófonos y botella: para las caras que no tienen su escena, el futbolista va de frente detrás
g=cv2.imread('r1.jpg');H,W=g.shape[:2];yt=lambda x:632.5-49.5*x/1343;ym=lambda x:725-65*x/1343;yb=lambda x:755-60*x/1343;out=g.copy();x0=345
for x in range(x0,1000):
    for y in range(int(yt(x))-1,H):
        a=[yt(x),ym(x),yb(x),yb(x)+140];b=[yt(x0),ym(x0),yb(x0),yb(x0)+140];q=min(H-1,max(0,int(round(np.interp(y,a,b)))));out[y,x]=g[q,x0]
b_,g_,r_=[g[...,q].astype(int) for q in range(3)];ne=((np.maximum(np.maximum(b_,g_),r_)<118)&(b_-r_<20)).astype(np.uint8)*255;z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[np.int32([(826,405),(876,405),(935,560),(996,640),(1000,756),(975,756),(966,665),(862,665),(862,620),(905,610),(905,560)])],255);ne&=z
ne=cv2.morphologyEx(ne,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(ne);ne=(l==1+np.argmax(st[1:,4])).astype(np.uint8)*255
bo=np.zeros((H,W),np.uint8);cv2.fillPoly(bo,[np.int32([(977,497),(1001,497),(1002,515),(1013,535),(1015,630),(1007,641),(973,641),(964,630),(965,535),(976,515)])],255)
me=np.zeros((H,W),np.uint8);cv2.fillPoly(me,[np.int32([(0,yt(0)),(W-1,yt(W-1)),(W-1,H),(0,H)])],255)
mi=cv2.warpAffine(ne,np.float32([[-1,0,1345],[0,1,18]]),(W,H));gi=cv2.warpAffine(g,np.float32([[-1,0,1345],[0,1,18]]),(W,H)) # el otro micrófono, espejado
for m,o in((ne,g),(bo,g),(mi,gi)):out[m>0]=o[m>0]
a=cv2.GaussianBlur(np.maximum.reduce([me,ne,bo,mi]),(0,0),.7);Image.fromarray(np.dstack([out[...,2],out[...,1],out[...,0],a])).save('out/mesa.webp',quality=86,alpha_quality=92,method=6)
# --- la prueba: 8 pibes
im=lee('p');o,a=clave(im);CX=[(50,205),(208,356),(358,517),(520,668),(673,820),(824,980),(985,1138),(1140,1295)]
for j,(x0,x1) in enumerate(CX):
    m=ropa(im,[[(x0,205),(x1,205),(x1,660),(x0,660)]],5,150);cj=(x0,110,x1,690);guarda(capa(o,a,m),f'p{j}',cj,80)
    # camiseta arriba, short en el medio, medias abajo: se separan por alto
    TR[f'p{j}']=trazo(m,x0,110,.5,60);TR[f'p{j}w']=x1-x0;TR[f'p{j}y']=round(min(float(v) for v in __import__('re').findall(r'[\d.]+ ([\d.]+)',TR[f'p{j}'])))
# --- el vestuario del entretiempo: cada pieza de ropa se elige por un punto; el pantalón se corta de la camiseta por el dobladillo
im=lee('v1')
mv=ropa(im,[[(100,275),(230,275),(300,330),(320,470),(320,660),(145,640),(140,500),(100,480)],[(325,275),(440,275),(500,330),(480,370),(530,420),(520,600),(355,600),(325,460)],[(795,275),(910,275),(945,340),(955,460),(920,600),(765,560),(745,430)],[(970,275),(1100,275),(1125,370),(1115,460),(1085,600),(930,590),(920,440),(965,400)],[(1125,285),(1255,285),(1300,340),(1306,460),(1255,630),(1085,600),(1080,440),(1120,400)],[(600,150),(690,150),(740,190),(765,262),(772,225),(815,225),(822,262),(770,340),(720,400),(725,710),(560,710),(570,410),(535,410),(535,280),(565,200)]],.5,30,16)
n,l,_,_=cv2.connectedComponentsWithStats(mv)
def pieza(P):return np.isin(l,[l[y*K,x*K] for x,y in P if l[y*K,x*K]]).astype(np.uint8)*255
SHO=[[(105,448),(118,440),(136,434),(140,438),(185,436),(212,427),(222,421),(235,424),(262,428),(262,515),(100,515)],[(325,440),(333,431),(349,416),(356,418),(400,425),(413,416),(425,412),(437,407),(450,403),(492,410),(492,480),(325,480)],[(815,399),(838,401),(850,405),(862,409),(880,415),(912,415),(920,407),(930,409),(943,425),(943,472),(810,472)],[(948,418),(1000,416),(1006,415),(1030,422),(1042,423),(1062,420),(1080,422),(1096,433),(1100,482),(955,482)],[(1146,425),(1180,425),(1195,433),(1210,436),(1250,444),(1262,440),(1271,436),(1290,452),(1290,512),(1140,512)]]
zs=np.zeros_like(mv)
for q in SHO:cv2.fillPoly(zs,[np.int32(np.array(q)*K)],255)
arr=pieza([(181,376),(402,356),(868,346),(1042,374),(1202,363),(345,436),(405,449),(931,416),(1271,449),(230,438),(205,472),(863,442),(836,411),(985,471),(1172,439),(1197,473)])
med=pieza([(172,550),(292,534),(381,522),(496,510),(789,499),(902,507),(953,520),(1052,528),(1110,537),(1229,551)])
TR['vCam']=trazo(arr&~zs,minimo=20);TR['vSho']=trazo(arr&zs,minimo=20);TR['vMed']=trazo(med,minimo=20);TR['vBuz']=trazo(pieza([(645,289)]),minimo=20);TR['vPan']=trazo(pieza([(600,480)]),minimo=20)
guarda(capa(im,np.ones(im.shape[:2]),cv2.bitwise_or(arr,pieza([(172,550),(292,534),(381,522),(496,510),(789,499),(902,507),(953,520),(1052,528),(1110,537),(1229,551),(645,289),(600,480)]))),'vestuario',None,74)
json.dump(TR,open('trazos.json','w'))
print({k:len(v) if isinstance(v,str) else v for k,v in TR.items()});print(sum(os.path.getsize('out/'+f) for f in os.listdir('out'))//1024,'KB',{f:os.path.getsize('out/'+f)//1024 for f in sorted(os.listdir('out'))})
