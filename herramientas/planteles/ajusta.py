"""Busca los pesos de niveles.py y de la escala de valores que menos le erran a las cifras de prensa. Escribe pesos.json. El promedio del once de cada club no cambia."""
import json,math,random,unicodedata,hashlib,sys,os
b=lambda s:''.join(c for c in unicodedata.normalize('NFD',(s or '').lower()) if not unicodedata.combining(c)).replace('ø','o').replace('ı','i').replace('ł','l').strip()
P=json.load(open('/home/claude/datos/planteles-junto.json'))['clubes'];U={t['id']:t for t in json.load(open('/home/claude/datos/mundo-junto.json'))['equipos']};O=json.load(open('/home/claude/datos/jugadores.json'))
ANIO=2027;ref=[(b(r.split('|')[0]),float(r.split('|')[1])) for r in open('/home/claude/datos/prensa100.txt') if r.strip()]
ix={}
for k,l in O.items():
    for x in l: ix.setdefault(b(x['n']),[]).append((x['v'],k,x['n']))
R=[]
for n,v in ref:
    if n in ix: _,k,nn=max(ix[n]);R.append((k,nn,v))
TOT={('Peñarol','URU'):38.4,('Nacional','URU'):22.7,('Boca Juniors','ARG'):149,('River Plate','ARG'):127,('Colonia','GER'):165,('Bayern Múnich','GER'):1040}
T={k:v for k in O for (n,p),v in TOT.items() if U[k]['n']==n and U[k]['p']==p}
CL=sorted({k for k,_,_ in R}|set(T))
D={}
for c in CL:
    an={x['n']:ANIO-int(x['f'][:4]) for x in O[c]};D[c]=[(j,an[j['n']],random.Random(j['n']).random()) for j in P[c]['j'] if j['n'] in an]
W0=dict(por=3.2,ten=1.5,car=2.0,sel=4.5,sd=12.,ga=1.0,gm=1.0,jov=3.0,pop=4.0,pmx=6.0,ed=.95,nue=0.0,dd=0.0,mm=0.0,K=1.25,top=8.5,eng=1.0,v84=3.3,v90=7.5,v94=15.5,v97=23.0,a21=1.3,a24=1.2,a27=1.05,a29=.88,a31=.64,a33=.4,tg=.0)
SUD={'URU','ARG','PAR','CHI','COL','ECU','PER','BOL','VEN'};CINCO={'ESP','ITA','GER','FRA'}
def clubes(c,w):
    js=[];L=U[c]['lv']
    for j,ed,r in D[c]:
        k=j.get('k') or [0,0];s=j.get('s') or [0,0];u=j.get('u') or [0,0,''];p=j.get('p') or 'M'
        y=u[3] if len(u)>3 and u[3] else ANIO-3;at=max(.5,min(6,ANIO-1-y+.5));ba=3 if j.get('k') else 0
        ba+=w['por']*min(1,u[0]/at/28)+w['ten']*min(1,u[0]/120)+w['car']*min(1,k[0]/240)
        ba+=min(w['sel'],s[0]/w['sd'])+(1.5 if s[0]>0 else 0)+(min(1.5,(j.get('sj') or 0)/12) if ed<=23 else 0)
        if p=='A': ba+=w['ga']*(min(4.5,12*u[1]/max(45,u[0]))*.6+min(4.5,12*k[1]/max(60,k[0]))*.4)
        if p=='M': ba+=w['gm']*min(2.5,9*k[1]/max(60,k[0]))+w['mm']
        if p=='D': ba+=w['dd']
        if ed<=23: ba+=min(w['jov'],k[0]/35)
        if y>=ANIO-1 and k[0]>=60: ba+=w['nue']
        d=j.get('d') or 99;ba+=1.2 if d<=11 else .4 if d<=23 else -.4
        ba-=max(0,ed-31)*w['ed'];ba-=max(0,20-ed)*.7;ba+=r*.8;js.append([ba,j,ed,p])
    vs=sorted(math.log10(max(30,x[1]['v'])) for x in js if x[1].get('v'));md=vs[len(vs)//2] if vs else 0
    for x in js:
        if x[1].get('v'): x[0]+=max(-1.5,min(w['pmx'],(math.log10(max(30,x[1]['v']))-md)*w['pop']))
    js.sort(key=lambda x:-x[0]);cup={'P':1,'D':4,'M':3,'A':3};once=[]
    for x in js:
        if cup[x[3]]>0: cup[x[3]]-=1;once.append(x)
    for x in js:
        if len(once)>=11: break
        if x not in once: once.append(x)
    me=sum(x[0] for x in once)/len(once);ss=(sum((x[0]-me)**2 for x in once)/len(once))**.5 or 1;K=min(w['K'],3.2/ss)
    def lev(x):
        o=(x-me)*K;o=o if o>-3 else -3+(o+3)*.75;return max(-13,min(w['top'],o))
    aj=sum(lev(x[0]) for x in once)/len(once);o={}
    for ba,j,ed,p in js:
        lv=max(30,min(96,L+lev(ba)-aj));pr=max(0,min(1,.35+(lv-L)/14+(.25 if j.get('sj') or (j.get('s') or [0])[0] else 0)))
        te=min(97,lv+max(0,26-ed)*(.35+.85*pr)*.95) if ed<26 else lv;o[j['n']]=(valor(lv+(te-lv)*.4,ed,merc(U[c],w),w),lv,te)
    return o
def merc(t,w):
    if t['p'] in SUD:return .45
    if t['p']=='BRA':return .7
    if t['p']=='ENG' and t['lv']>=62:return w['eng']
    return 1 if t['p'] in CINCO and t['lv']>=62 else .8
def lin(P,x,lg):
    x=max(P[0][0],min(P[-1][0],x))
    for (a,p),(c,q) in zip(P,P[1:]):
        if x<=c:
            k=(x-a)/(c-a);return p*(q/p)**k if lg else p+(q-p)*k
def valor(l,ed,m,w):
    return lin([(40,4e3),(50,3e4),(61,2.5e5),(68,1e6),(74,3.5e6),(79,1.2e7),(84,w['v84']*1e7),(90,w['v90']*1e7),(94,w['v94']*1e7),(97,w['v97']*1e7)],l,1)*lin([(16,1.25),(21,w['a21']),(24,w['a24']),(27,w['a27']),(29,w['a29']),(31,w['a31']),(33,w['a33']),(36,.11),(42,.03)],ed,0)*m
LIM=dict(por=(1,6),ten=(0,4),car=(0,6),sel=(2,9),sd=(6,20),ga=(.1,1.2),gm=(0,2),jov=(1,6),pop=(0,6),pmx=(1.5,7),ed=(.5,1.3),nue=(0,5),dd=(-1,4),mm=(-1,4),K=(.7,1.4),top=(5,9),eng=(1,1.45),v84=(2.8,4.6),v90=(6.5,10.5),v94=(13,18),v97=(20,26),a21=(1.15,1.6),a24=(1.1,1.4),a27=(.95,1.15),a29=(.7,.95),a31=(.45,.7),a33=(.25,.45),tg=(0,0))
def error(w,det=False):
    V={c:clubes(c,w) for c in CL};e=[];
    for c,n,v in R: e.append((math.log(V[c][n][0]*.9/1e6/v),n,V[c][n]))
    t=[(math.log(sum(x[0] for x in V[c].values())*.9/1e6/v),U[c]['n']) for c,v in T.items()]
    hub=lambda x:min(abs(x),.5*x*x+.2 if abs(x)<.2 else abs(x)) if False else abs(x)
    reg=sum(((w[k]-W0[k])/(LIM[k][1]-LIM[k][0]+1e-9))**2 for k in w)*.012
    f=sum(hub(x[0]) for x in e)/len(e)+.5*sum(abs(x[0]) for x in t)/len(t)+reg
    return (f,e,t) if det else f
def cuenta(w,q):
    f,e,t=error(w,True);a=[abs(x[0]) for x in e];print(q,round(f,3),'error típico x',round(math.exp(sum(a)/len(a)),2),'sesgo',round(sum(x[0] for x in e)/len(e),2),'x1,5:',sum(x<math.log(1.5) for x in a),'de',len(a),'clubes',[(n,round(math.exp(x),2)) for x,n in t]);return e
if __name__=='__main__':
    cuenta(W0,'antes');rg=random.Random(4);best=dict(W0);fb=error(best);ks=[k for k in W0 if k!='tg'];sc=.25
    for i in range(int(sys.argv[1])):
        w=dict(best)
        for k in rg.sample(ks,rg.choice([1,1,2,3])):
            a,c=LIM[k];w[k]=max(a,min(c,w[k]+rg.gauss(0,sc)*(c-a)))
        if not(w['a21']>=w['a24']>=w['a27']>=w['a29']>=w['a31']>=w['a33']): continue
        f=error(w)
        if f<fb: best,fb=w,f
        if i%400==399: sc=max(.05,sc*.85)
    e=cuenta(best,'después');json.dump({k:round(v,3) for k,v in best.items()},open('/home/claude/datos/pesos.json','w'),indent=1);print({k:(W0[k],round(v,2)) for k,v in best.items() if abs(v-W0[k])>.01})
    e.sort();print([(n,round(math.exp(x),2),round(z[1]),round(z[2])) for x,n,z in e[:14]]);print([(n,round(math.exp(x),2),round(z[1]),round(z[2])) for x,n,z in e[-16:]])
