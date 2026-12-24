# Cada dibujo contra todos los estilos: gana el que mejor explica los colores. Deja auto.json {id:[estilo,a,b,c,mangas,pantalón,medias,cuánto explica]}
import numpy as np,json,sys
from dib import *
W,H=38,59;YY,XX=np.mgrid[0:H,0:W];xc=XX-18.5;R=(YY>=13)&(YY<=55)&(XX>=3)&(XX<=34)&~((abs(xc)<8)&(YY<17));P=R.sum();x=XX[R]-18.5;y=YY[R].astype(float)
T=[];K=[]
def ag(e,l,pen=0):
    l=np.asarray(l).astype(int)
    n=np.bincount(l,minlength=3)
    if (n[:l.max()+1]<P*.04).any():return
    T.append(np.stack([l==k for k in range(3)]).astype(np.float32));K.append((e,l,pen))
ag('l',np.zeros(P))
for p in np.arange(4,19,.5):
    for f in np.arange(0,p,.5 if p<9 else 1):
        for d in(.2,.3,.4,.5,.6):
            l=((x-f+40*p)%p)<p*d;e='f' if d<=.25 or p<5.5 and d<.45 else 'g' if p>=13.5 else 'r';ag(e,l,.02)
for p in np.arange(7,26,.5):
    for f in np.arange(0,p,1):
        for w,g in((.42,.08),(.36,.14),(.34,0),(.28,.22)):
            q=((x-f+40*p)%p)/p;ag('t',np.where(q<w,1,np.where((q>=w+g)&(q<2*w+g),2,0)),.06)
for p in np.arange(4,22,.5):
    for f in np.arange(0,p,.5 if p<9 else 1):
        for d in(.2,.3,.4,.5,.6):l=((y-f+40*p)%p)<p*d;ag('o' if p<7.5 or d<.25 and p<9 else 'a',l,.03)
for w in np.arange(3,10.5,.5):
    ag('v',abs(x)<w)
    for b in(1.5,2,3):ag('w',np.where(abs(x)<w,1,np.where(abs(x)<w+b,2,0)),.02)
for a in np.arange(15,40,1):
    for h in np.arange(4,22,1):
        if a+h<50:
            ag('h',(y>=a)&(y<a+h))
            for b in(1.5,2.5):ag('i',np.where((y>=a)&(y<a+h),1,np.where((y>=a-b)&(y<a+h+b),2,0)),.02)
            if h<10:
                for g in(0,1.5,3):ag('j',np.where((y>=a)&(y<a+h),1,np.where((y>=a+h+g)&(y<a+2*h+g),2,0)),.03)
for s,e in((1,'x'),(-1,'z')):
    for m in(.8,1,1.25,1.5,1.8):
        for o in np.arange(22,48,1.5):
            for w in(3,4,5,6,8,10):ag(e,abs(y-(o+s*m*x))<w,.01)
ag('m',x>0);
for o in np.arange(28,46,2):
    ag('q',(x>0)==(y<o));
    for m in(.8,1.2,1.5):ag('d',y>o+m*x,.02);ag('d2',y>o-m*x,.02)
for o in np.arange(28,52,2):
    for m in(.8,1.1,1.4):
        for w in(3,4.5,6,8):ag('y',abs(y-(o-m*abs(x)))<w,.01)
for a in np.arange(17,30,1):ag('u',y<a,.03)
for w in np.arange(10,14.5,.5):ag('s',abs(x)>w,.03)
for w in(2,3,4,5):
    for o in(24,28,32,36):
        for h in(2,3,4,5):ag('k',(abs(x)<w)|(abs(y-o)<h),.02)
for p in(5,6,7,8,9.5,11):
    for f in(0,p/2):
        for g in(0,p/2):ag('c',(((x-f+99*p)//p)+((y-g+99*p)//p))%2,.02)
T=np.stack(T);N=T.sum(2);TT=T.reshape(-1,P)
def hexa(c):return ''.join(f'{int(round(min(255,max(0,v)))):02x}' for v in c)
def moda(Q): # el color que más aparece, juntando los parecidos
    q=(Q//24).astype(int);u,i,n=np.unique(q,axis=0,return_inverse=True,return_counts=True);k=n.argmax();c=Q[i.ravel()==k].mean(0);return np.median(Q[np.abs(Q-c).sum(1)<70],0)
def clasifica(e):
    f=ficha(e)
    if not f:return None
    b,a=camiseta(f);B=np.asarray(b,float);Y=B[R].astype(np.float32);S0=(Y**2).sum();S=(TT@Y).reshape(len(K),3,3);M=S/np.maximum(N,1)[...,None];ss=S0-(S*M).sum((1,2));pen=np.array([k[2] for k in K])
    r=1-ss/max(ss[0],1);C=np.sqrt(((M[:,0]-M[:,1])**2).sum(1));ok=r-pen;ok[C<45]=-1;ok[0]=-.5
    i=int(ok.argmax());sst=ss[0]/P
    if ok[i]<(.42 if K[i][0] in 'rfgta' else .5) or sst*r[i]<420:i=0
    es,l,_=K[i];cols=[moda(Y[l==k]) for k in range(l.max()+1)]
    A=np.asarray(a,float)[14:34,12:24].reshape(-1,3);mg=moda(A);GEN=('','_shorts','_socks','_blackstripes','_whitestripes');pa=lambda c,p:hexa(hx(c)) if hx(c) and not(hx(c)==(255,255,255) and p.strip() not in GEN) else ''
    return [es,*[hexa(c) for c in cols]]+['']*(3-len(cols))+[hexa(mg),pa(f.get('shorts1'),f.get('pattern_sh1')or''),pa(f.get('socks1'),f.get('pattern_so1')or''),round(float(r[i]),2),bool(I.get('body'+(f.get('pattern_b1')or'').strip()))]
if __name__=='__main__':
    O={}
    for e in E:
        c=clasifica(e)
        if c:O[e['id']]=c
    json.dump(O,open('auto.json','w'));import collections;print(len(K),len(O),collections.Counter(v[0] for v in O.values()))
