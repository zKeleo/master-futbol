"""Los sonidos del partido, hechos desde cero (sin grabaciones de nadie): la tribuna son cientos de voces sintéticas con la forma de la "o" y ruido de fondo."""
import numpy as np,subprocess,sys
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
R=np.random.default_rng(7);S=32000;O='/home/claude/master-futbol/sonidos/'
def forma(x,F): # resonancias de la boca
    y=np.zeros_like(x)
    for f,b,g in F:
        r=np.exp(-np.pi*b/S);y+=g*lfilter([1-r],[1,-2*r*np.cos(2*np.pi*f/S),r*r],x)
    return y
def sala(x,t=1.5,m=.45): # la tribuna alrededor
    n=int(S*t);h=R.standard_normal(n)*np.exp(-np.linspace(0,6.5,n));h[:40]=0;h=sosfilt(butter(2,[180,3800],'band',fs=S,output='sos'),h);h/=np.sqrt((h**2).sum())
    return (1-m)*x+m*fftconvolve(x,h)[:len(x)]
A='o';VO={'o':[(520,90,1),(880,110,.9),(2500,260,.22),(3300,320,.1)],'u':[(380,80,1),(760,100,.55),(2300,260,.1)],'a':[(760,110,1),(1250,130,.8),(2600,280,.28),(3500,340,.12)]}
def voces(dur,n,voc,f=(190,75),ent=.35,sal=1.4,sube=1.12,rep=False):
    T=int(S*dur);t=np.arange(T)/S;G=[np.zeros(T) for _ in range(5)]
    for i in range(n):
        f0=max(95,R.normal(*f))*(1.65 if R.random()<.3 else 1);a=R.random()**1.6*ent;d=dur-a-.15-R.random()*sal
        if d<.5:continue
        q=np.clip((t-a)/d,0,1);p=f0*(1+(sube-1)*np.sin(np.pi*np.clip(q*1.15,0,1))**.7)*(1+.012*np.sin(2*np.pi*(4.5+R.random()*2)*t+R.random()*6)+.01*np.interp(t,np.linspace(0,dur,int(dur*9)+2),R.standard_normal(int(dur*9)+2)))
        ph=np.cumsum(p)/S+R.random();w=ph%1;g=np.where(w<.62,.5-.5*np.cos(np.pi*w/.62),np.cos(np.pi*.5*np.clip((w-.62)/.16,0,1)));g=np.diff(g,prepend=g[0]) # pulso de la garganta
        e=np.clip((t-a)/.09,0,1)*np.clip((a+d-t)/(.25+R.random()*.7),0,1);G[i%5]+=g*e*(.5+R.random())
    y=np.zeros(T)
    for x in G:
        k=1+R.normal(0,.06);y+=forma(x+.004*R.standard_normal(T)*np.abs(x).max(),[(a*k,b*1.5,c) for a,b,c in VO[voc]])
    return y/np.abs(y).max()
def ruido(dur,voc,grano=7):
    T=int(S*dur);x=forma(R.standard_normal(T),[(a,b*4,c) for a,b,c in VO[voc]]);m=np.interp(np.arange(T)/S,np.linspace(0,dur,int(dur*grano)+2),.75+.25*R.standard_normal(int(dur*grano)+2));x*=np.clip(m,.3,1.6);return x/np.abs(x).max()
def pone(n,x,vol=.92,k='56k'):
    x=np.tanh(x/np.percentile(np.abs(x),99.6)*1.1);x=x/np.abs(x).max()*vol;subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(S),'-ac','1','-i','-','-codec:a','libmp3lame','-b:a',k,O+n+'.mp3'],input=x.astype(np.float32).tobytes(),check=True)
def curva(dur,P):return np.interp(np.arange(int(S*dur))/S,*zip(*P))
# el gol: estalla, se sostiene y se va
d=5.2;g=voces(d,420,'o',(215,60),.28,1.5,1.18)*.95+voces(d,120,'a',(260,80),.6,2,1.05)*.4+ruido(d,'a',11)*.5*curva(d,[(0,0),(.12,1),(1.6,.8),(d,.12)])
pone('gol',sala(g*curva(d,[(0,.05),(.1,.9),(.35,1),(2.9,.9),(4.3,.4),(d,0)]),1.7,.5))
# el "uuuh" de la que se fue cerca
d=2.3;u=voces(d,260,'u',(205,45),.16,.7,.82)+ruido(d,'u')*.25;pone('uh',sala(u*curva(d,[(0,0),(.12,1),(.8,.8),(d,0)]),1.4,.5),.8)
# el gol en contra: un "oh" grave y corto
d=2.6;u=voces(d,200,'o',(135,25),.2,.9,.8)*.8+ruido(d,'o')*.3;pone('contra',sala(u*curva(d,[(0,0),(.15,.9),(.8,.6),(d,0)]),1.5,.55),.6)
# la tribuna de fondo, sin corte al repetir, con un bombo lejano
d=12.;x=2.;T=int(S*(d+x));f=ruido(d+x,'o',3)*.55+ruido(d+x,'a',5)*.35+voces(d+x,90,'a',(180,60),9,4,1.03)*.3
b=np.zeros(T);tb=np.arange(int(S*.45))/S;bo=np.sin(2*np.pi*(62*tb+9*np.exp(-tb*22)*-1))*np.exp(-tb*10)
for c in range(int((d+x)/3)+1):
    for q in (0,.5,1,1.25,1.5,2,2.5):
        i=int(S*(c*3+q*1.0))
        if i+len(bo)<T:b[i:i+len(bo)]+=bo*(1 if q in(0,1.5) else .7)
f=sala(f+b*.33,1.6,.5);n=int(S*x);w=np.linspace(0,1,n);f[:n]=f[:n]*np.sqrt(w)+f[int(S*d):int(S*d)+n]*np.sqrt(1-w);pone('tribuna',f[:int(S*d)],.75,'48k')
# el pito del juez
def pito(L):
    o=[]
    for dur,pa in L:
        t=np.arange(int(S*dur))/S;tr=np.sin(2*np.pi*31*t+.6*np.sin(2*np.pi*5*t));fr=2950+70*tr;ph=2*np.pi*np.cumsum(fr)/S;y=(np.sin(ph)+.45*np.sin(ph*1.335)+.18*np.sin(2*ph))*(.62+.38*tr)+.16*sosfilt(butter(2,[2300,5200],'band',fs=S,output='sos'),R.standard_normal(len(t)));o+=[y*np.clip(t/.015,0,1)*np.clip((dur-t)/.05,0,1),np.zeros(int(S*pa))]
    return sala(np.concatenate(o+[np.zeros(int(S*.5))]),1.1,.28)
pone('pito',pito([(.62,.05)]),.5);pone('pito2',pito([(.28,.12),(.75,.05)]),.5);pone('pito3',pito([(.25,.12),(.25,.12),(1.15,.05)]),.5)
