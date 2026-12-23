#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Arma guiones.json: el guion fijo de cada jugada real. Uso: python3 arma_guiones.py [ids...]
Lee reales.json (dato medido) y tabla.py (quién hace qué y cuándo, a mano), elige la gente en escena y acomoda los recorridos
con una optimización: cerca del dato, suaves, sin pisarse, sin que un pase atraviese a nadie, y cada uno en su lugar cuando le toca la pelota."""
import json,sys,numpy as np
from scipy.optimize import minimize
sys.path.insert(0,'/home/claude/guion')
from tabla import T as TABLA
AQ='/home/claude/guion/'
hy=np.hypot;H=.4;DT=.05
u_=lambda v:np.asarray(v,float)/max(1e-9,hy(*np.asarray(v,float)[:2]))
def gau(x,s):
    if s<=0:return x
    k=np.arange(-int(4*s)-1,int(4*s)+2);w=np.exp(-k**2/2/s**2);w/=w.sum();h=len(k)//2
    y=np.pad(x,((h,h),(0,0)),'reflect',reflect_type='odd')   # borde: se prolonga con la misma velocidad
    return np.stack([np.convolve(y[:,c],w,'valid') for c in range(x.shape[1])],1)
def pos(r,t):
    """la misma curva que usa el motor (mj_mueve.js)"""
    if t<=r[0][0]:return np.array(r[0][1:3],float)
    for i in range(len(r)-1):
        if t<=r[i+1][0]:
            a,b,c,d=r[max(0,i-1)],r[i],r[i+1],r[min(len(r)-1,i+2)];h=c[0]-b[0];u=(t-b[0])/h;u2=u*u;u3=u2*u;o=[]
            for k in(1,2):
                va=(c[k]-b[k])/h if i==0 else(c[k]-a[k])/(c[0]-a[0]);vb=0 if i+2>=len(r) else(d[k]-b[k])/(d[0]-b[0])
                o.append((2*u3-3*u2+1)*b[k]+(u3-2*u2+u)*h*va+(-2*u3+3*u2)*c[k]+(u3-u2)*h*vb)
            return np.array(o)
    return np.array(r[-1][1:3],float)

def vuelo(act,pel,T,kd,E):
    """dónde está la pelota en cada momento, con los recorridos ya hechos"""
    o=np.zeros((len(T),3));b=np.zeros(3)
    def llev(i,t):r=act[i]['r'];p=pos(r,t);return p+.95*u_(pos(r,t+.05)-pos(r,max(0,t-.05)))
    for z in pel:
        m=np.where((T>=z['t0']-1e-6)&(T<=z['t1']+1e-6))[0]
        if 'lleva' in z:
            for n in m:o[n]=(*llev(z['lleva'],T[n]),0)
            b=np.r_[llev(z['lleva'],z['t1']),0]
        else:
            de=np.array(z['de']) if 'de' in z else b
            if 'pie' in z:d,cab=kd[(E[z['pie']],z['t0'])];de=np.r_[pos(act[z['pie']]['r'],z['t0'])+d*(.3 if cab else .5),de[2]]
            u=np.clip((T[m]-z['t0'])/(z['t1']-z['t0']),0,1);e=1-(1-u)**z['fr'] if z.get('fr') else u*(1+(.08 if z['alto'] else .26)*(1-u));a=np.array(z['a'])
            o[m,:2]=de[:2]+(a[:2]-de[:2])*e[:,None];o[m,2]=de[2]+(a[2]-de[2])*u+z['alto']*4*u*(1-u);b=a
    return o
def arma(j,q,VER=False):
    N=len(j['pel']);w=q.get('w',[(0,0),(1,1)])
    wx=[a for a,_ in w]+[w[-1][0]+20];wy=[b for _,b in w]+[w[-1][1]+20]
    R=lambda t:np.interp(t,wx,wy)              # tiempo de la jugada -> tiempo del dato
    TT=np.arange(-20,281)*DT                    # reloj fino, de -1 a 14 s
    tr=np.arange(N)/10;B=np.array(j['pel'],float)
    def lee(x,s):                               # serie del dato en el reloj de la jugada, prolongada con su velocidad que se apaga
        r=R(TT);o=np.stack([np.interp(r,tr,x[:,c]) for c in range(2)],1);v=(x[-1,:2]-x[-5,:2])/.4;e=np.maximum(0,r-tr[-1])[:,None]
        o=o+v*.7*(1-np.exp(-e/.7));v0=(x[4,:2]-x[0,:2])/.4;o=o+v0*np.minimum(0,r)[:,None];return gau(o,s/DT)
    bola=lee(B,.12);IX=lambda t:int(round((t+1)/DT))
    XY=[lee(np.array(g['xy'],float),.15) for g in j['jug']]
    at='r' if j['puesto'] in('defensa','golero') else 'n';df='n' if at=='r' else 'r'
    gk=next(i for i,g in enumerate(j['jug']) if g['arq'])
    # ---------- 1. los hechos: tramos de pelota y puntos por los que tiene que pasar cada uno
    s=q['s'];t=0.;b=None;pel=[];WP={};LL=[];toq=[];kd=[];fijo={};gol=None;te=None;go=None;fin=q.get('fin');tapan={};ENT=[]
    def quien(k):                               # el que toca la pelota después del paso k
        if k+1<len(s) and s[k+1][0] in'LPT':return s[k+1][1]
        return -1
    wp=lambda i,t,p,pr=1:WP.setdefault(i,[]).append((t,float(p[0]),float(p[1]),pr))
    def patea(i,t,b,a,cab):
        d=u_(np.subtract(a[:2],b[:2]));wp(i,t,np.asarray(b[:2])-d*(.3 if cab else .5),1 if cab else 2);kd.append((i,t,d,cab))
    ult=None                                    # el último tramo L, para saber por dónde venía la pelota
    for k,e in enumerate(s):
        c=e[0]
        if c=='I':
            de=e[4] if len(e)>4 else (*bola[IX(0)],round(float(B[0,2]) if B[0,2]>.35 else 0,2));z=e[2] if len(e)>2 else 0;b=(*bola[IX(e[1])],z)
            pel.append(dict(t0=0,t1=e[1],de=list(de),a=list(b),alto=e[3] if len(e)>3 else 0,ini=1));t=e[1]
        elif c=='L':
            i,t1=e[1],e[2];o=e[3] if len(e)>3 else{}
            n0,n1=IX(t),IX(t1);tt=TT[n0:n1+1]
            if 'path' in o:
                pa=np.array(o['path'],float);x=np.stack([np.interp(TT,pa[:,0],pa[:,h]) for h in(1,2)],1);x=gau(x,3)[n0:n1+1]
            else:x=bola[n0:n1+1].copy()
            if b is not None:x+=(np.array(b[:2])-x[0])*np.maximum(0,1-(tt-t)/max(.6,(t1-t)*.8))[:,None]
            v=np.gradient(gau(x,3),DT,axis=0);sp=hy(*v.T);d=np.array([u_(a) for a in v]);r=XY[i][n0:n1+1];al=np.array([u_(a) for a in(x-r)]);m=np.clip((sp-.6)/1.4,0,1)[:,None];d=gau(d*m+al*(1-m),4);d=np.array([u_(a) for a in d])
            LL.append((i,t,t1,x,d));pel.append(dict(t0=t,t1=t1,lleva=i))
            if pel[:-1] and k and s[k-1][0] in'IPS':toq.append(dict(t=t,i=i,que='control'))
            b=(*x[-1],0);t=t1;ult=e
        elif c=='P':
            i,t1,o=e[1:];a=o.get('a',tuple(bola[IX(t1)]));nx=s[k+1] if k+1<len(s) else None
            a=(*a[:2],o.get('z',0));T_=t1-t;D=hy(a[0]-b[0],a[1]-b[1]);al=o.get('alto')
            rz=max([p for p in B[max(0,int(R(t)*10)):int(R(t1)*10)+1,2]]+[0])
            if al is None:al=1.23*T_**2 if(rz>1.9 or a[2]>1) else 0
            if o.get('cab') and al==0:al=.5
            patea(i,t,b,a,o.get('cab'));z=dict(t0=t,t1=t1,pie=i,a=list(a),alto=al,para=quien(k))
            if o.get('cab'):z['cab']=1;toq.append(dict(t=t,i=i,que='cabeza'))
            if o.get('que'):toq.append(dict(t=t,i=i,que=o['que']))
            pel.append(z);b=a;t=t1
        elif c=='S':
            pel.append(dict(t0=t,t1=e[1],a=list(e[2]),alto=e[3].get('alto',0),fr=e[3].get('fr',1.3)));b=e[2];t=e[1]
        elif c=='Q':
            toq.append(dict(t=t,i=e[1],que='quite'));d=LL[-1][4][-1];p=np.array(b[:2]);r=XY[e[1]][IX(t)]-p;sd=np.array([-d[1],d[0]]);sd=sd if r@sd>0 else -sd
            wp(e[1],t,p+d*.35+sd*.45);tapan[e[1]]=t;ENT.append((e[1],LL[-1][0],t,d*1.25+sd*.45))
        elif c=='T':
            i,co,o=e[1:];cab=o.get('cab');v=o.get('v',16 if cab else 23);y=o.get('y',0);p=np.array(b[:2]);z0=b[2];m0=np.array([0.,y]);tg=t
            G=lambda tt:XY[gk][IX(tt)].copy()
            linea=lambda x,m:p[1]+(m[1]-p[1])*(x-p[0])/(m[0]-p[0])
            if co=='tapa':
                i2=o['d'];d=u_(m0-p);bp=p+d*o.get('db',3.0);t1=t+max(.14,o.get('db',3.0)/v);z=.4
                pel.append(dict(t0=t,t1=t1,pie=i,a=[*bp,z],alto=0,para=-1));patea(i,t,b,bp,cab);wp(i2,t1,bp+d*.35);tapan[i2]=t1;toq.append(dict(t=t1,i=i2,que='tapa'))
                fin=fin or'tapado';t=t1;b=(*bp,z)
                pel.append(dict(t0=t,t1=t+o['tr'],a=[*o['reb'],0],alto=o.get('alto',.25),fr=1.15 if o.get('alto') else 1.5));t+=o['tr'];b=(*o['reb'],0);te=t1
            else:
                m=np.array([1.7,y]) if co=='gol' else m0
                T0=hy(*(m-p))/v;ga=np.array(o['gk'],float) if 'gk' in o else G(t+T0*.85)
                if 'gk' not in o:ga[0]=np.clip(ga[0],-4.5,-.8)
                yl=linea(ga[0],m);dy=ga[1]-yl;sg=1 if dy>=0 else -1;hace='nada'
                cl=lambda x,a,b:max(a,min(b,x))
                if co=='gol':dy=sg*cl(abs(dy),1.75,2.6);hace='vuela'
                elif co=='lado':dy=sg*max(abs(dy),1.4);hace='vuela' if abs(dy)<4.2 else'nada'
                elif co=='ataja':
                    if abs(dy)<1.6:dy=.0;hace='ataja parado'
                    else:dy=sg*1.45;hace='vuela'
                elif co=='rechaza':
                    if 'gk' in o:dy=sg*min(abs(dy),.35)
                    else:dy=sg*1.45
                    hace=o.get('hace','vuela')
                ga[1]=yl+dy;fijo['gk']=(t,ga)
                if co in('gol','lado','arriba'):
                    a=[*m,o.get('z',{'gol':.5,'lado':.3,'arriba':3.15}[co])];T_=T0;t1=t+T_;al=1.23*T_**2*(.8 if co=='arriba' else 1) if a[2]>=.9 else 0
                    if cab:al=.15
                else:
                    a=[ga[0]-.45,linea(ga[0]-.45,m),o.get('z',.5)];t1=t+hy(a[0]-p[0],a[1]-p[1])/v;al=0
                f=(ga[0]-p[0])/(a[0]-p[0]);tk=t+(t1-t)*min(1,f) if co in('gol','lado','arriba') else t1
                zg=z0+(a[2]-z0)*min(1,f)+al*4*min(1,f)*(1-min(1,f))
                y1=linea(ga[0],m)-ga[1]
                go=dict(i=gk,t=tk,lado='centro' if abs(y1)<.5 else('izq' if y1<0 else'der'),alto=float(np.clip(zg/2.1,0,1)),hace=hace,saca=co in('ataja','rechaza'))
                kz=dict(t0=t,t1=t1,pie=i,a=a,alto=al,para=-1)
                if cab:kz['cab']=1;toq.append(dict(t=t,i=i,que='cabeza'))
                pel.append(kz);patea(i,t,b,a,cab);t=t1;te=t1;d=u_(m-p);b=a
                if co=='gol':
                    gol=(t1,i);fin='gol';pel.append(dict(t0=t,t1=t+.28,a=[1.45,y*.95,0],alto=0,fr=1));t+=.28;b=(1.45,y*.95,0)
                elif co=='lado':
                    fin='afuera';D=v*.74*.7/1.7;pel.append(dict(t0=t,t1=t+.7,a=[a[0]+d[0]*D,a[1]+d[1]*D,0],alto=0 if a[2]<.6 else .35,fr=1.7));t+=.7;b=pel[-1]['a']
                elif co=='arriba':
                    fin='afuera';D=v*.74*.8/1.25;pel.append(dict(t0=t,t1=t+.8,a=[a[0]+d[0]*D,a[1]+d[1]*D,0],alto=.75,fr=1.25));t+=.8;b=pel[-1]['a'];pel.append(dict(t0=t,t1=t+.5,a=[b[0]+d[0]*3,b[1]+d[1]*3,0],alto=.4,fr=1.4));t+=.5;b=pel[-1]['a']
                elif co=='ataja':
                    fin='atajado';b=[a[0]+.15,a[1],.45];pel.append(dict(t0=t,t1=t+.25,a=b,alto=0,fr=1));t+=.25
                else:
                    fin=fin or'atajado';pel.append(dict(t0=t,t1=t+o['tr'],a=[*o['reb'],0],alto=o.get('alto',.3),fr=1.5));t+=o['tr'];b=(*o['reb'],0)
                    toq.append(dict(t=t1,i=gk,que='tapa'))
    fin=fin or j['final'];fin={'despeje':'despeje'}.get(fin,fin)
    dura=max(t,(te or 0)+(1.4 if te>5.4 else 1.6)+(.3 if gol and te<5 else .1 if gol else 0) if s[-1][0]=='T' else t)
    if dura<4.5 and s[-1][0]=='T':dura=min(4.5,te+2.6)
    dura=round(dura+.0499,1)
    if s[-1][0]=='L':                           # termina con uno llevándola: se estira hasta el final
        pel[-1]['t1']=dura
    elif t<dura:pel.append(dict(t0=t,t1=dura,a=[b[0]+(.05 if fin!='gol' else -.1),b[1],b[2] if fin=='atajado' and b[2]>.3 else 0],alto=0,fr=1))
    te=te if s[-1][0]=='T' or (s[-1][0]=='S' and fin!='sigue') else None
    if gol is None and te is None:te=dura
    # ---------- 2. la pelota aproximada en todo momento (para no atravesar a nadie y para elegir quiénes quedan)
    n0,n1=IX(0),IX(dura);Tm=TT[n0:n1+1];S=len(Tm);bl=np.zeros((S,3));toca=[set() for _ in Tm];suelta=np.zeros(S,bool)
    ini=None
    for z in pel:
        m=(Tm>=z['t0']-1e-6)&(Tm<=z['t1']+1e-6)
        if 'lleva' in z:
            x=next(l for l in LL if l[0]==z['lleva'] and abs(l[1]-z['t0'])<1e-6);xt=l_t=np.linspace(x[1],x[2],len(x[3]))
            for c in(0,1):bl[m,c]=np.interp(Tm[m],xt,x[3][:,c])
            ini=(*x[3][-1],0)
            for n in np.where(m)[0]:toca[n].add(z['lleva'])
        else:
            de=z.get('de') or ini;u=np.clip((Tm[m]-z['t0'])/(z['t1']-z['t0']),0,1);e_=1-(1-u)**z['fr'] if z.get('fr') else u*(1+(.08 if z.get('alto') else .26)*(1-u))
            for c in(0,1):bl[m,c]=de[c]+(z['a'][c]-de[c])*e_
            bl[m,2]=de[2]+(z['a'][2]-de[2])*u+z.get('alto',0)*4*u*(1-u);ini=z['a'];suelta|=m
            for n in np.where(m)[0]:
                if 'pie' in z and Tm[n]<z['t0']+.4:toca[n].add(z['pie'])
    for tq in toq:
        for n in np.where(abs(Tm-tq['t'])<.45)[0]:toca[n].add(tq['i'])
    for i,L in WP.items():
        for(tt,*_)in L:
            for n in np.where((Tm>tt-.45)&(Tm<tt+.4))[0]:toca[n].add(i)
    # ---------- 3. quiénes quedan en escena
    prot=set(WP)|{l[0] for l in LL}|{gk,j['yo']};J_=j['jug'];nt=IX(1.0)
    Q=np.stack([XY[i][n0:n1+1] for i in range(len(J_))])
    lim=q.get('gente',11);cand=[]
    b0=bl[20,:2];dfs=[i for i,g in enumerate(J_) if g['eq']==df and not g['arq']];ats=[i for i,g in enumerate(J_) if g['eq']==at and not g['arq']]
    for i in ats:
        if i in prot:continue
        p=Q[i][20];d=hy(*(p-b0));mk=min(hy(*(p-Q[k][20])) for k in dfs)
        ade=p[0]-b0[0];sc=abs(d-13)*.09+max(0,5-d)*.6-min(mk,5)*.16-np.clip(ade,-12,14)*.05+(1-J_[i]['det'])*1.5+hy(*(Q[i]-bl[:,:2]).T).min()*.05
        cand.append((sc,i))
    cand.sort();op=[i for i in q.get('mas',[]) if i in ats]
    ya=len([i for i in prot if i in ats])-1
    nop=max(1,3-max(0,ya)) if ya<3 else 0
    if at=='r':nop=max(1 if ya<2 else 0,min(nop,2))
    for sc,i in cand:
        if len(op)<nop and i not in q.get('no',[]) and i not in op:op.append(i)
    esc=set(prot)|set(op)|set(q.get('mas',[]));foco=[i for i in esc if i in ats]
    cd=[]
    for i in dfs:
        if i in esc or i in q.get('no',[]):continue
        db_=np.sort(hy(*(Q[i]-bl[:,:2]).T))[:S//3].mean();mt=min(hy(*(Q[i]-Q[k]).T).mean() for k in foco)
        cd.append((db_*.6+mt*.5+(1-J_[i]['det'])*3+(2 if Q[i][20][0]<b0[0]-2 else 0),i))
    cd.sort();nd=len([i for i in esc if i in dfs])
    for sc,i in cd:
        if len(esc)<lim and nd<q.get('def',5):esc.add(i);nd+=1
    E=sorted(esc);A=len(E);ie={i:k for k,i in enumerate(E)}
    # ---------- 4. a dónde quiere ir cada uno
    X0=np.zeros((A,S,2));W=np.ones((A,S))*.5;PT=[]
    for i in E:
        k=ie[i];x=Q[i].copy();P=[]
        for l in LL:
            if l[0]!=i:continue
            y,d=l[3],l[4]
            for n in range(0,len(y),2):
                if l[2]-l[1]-n*DT<.55 and any(a==i and abs(t_-l[2])<.01 and not c_ for a,t_,_,c_ in kd) and n:continue
                P.append((l[1]+n*DT,*(y[n]-.95*d[n]),0))
        L=sorted(P+WP.get(i,[])+[(a,b_,c_,1) for a,b_,c_ in q.get('wp',{}).get(i,[])])
        if i==gk and 'gk' in fijo:tg,ga=fijo['gk'];L=[(tg+.15,*ga,1),(dura,*ga,1)]
        if L:
            tt=np.array([a[0] for a in L]);de=np.array([[a[1],a[2]]-np.array([np.interp(a[0],Tm,x[:,c]) for c in(0,1)]) for a in L])
            tt=np.r_[tt[0]-2.6,tt];de=np.r_[[[0,0]],de];x+=np.stack([np.interp(Tm,tt,de[:,c]) for c in(0,1)],1)
            for a in L:
                n=int(np.clip(round(a[0]/DT),0,S-1))
                if a[3]:PT.append((k,n,a[1],a[2],1. if a[3]==1 else .08))
                else:W[k,max(0,n-1):n+2]=6
        X0[k]=x
    if te is not None:                          # después del desenlace
        ne=min(S-1,int(round(te/DT)));tau=.75
        for i in E:
            k=ie[i]
            if i==gk and 'gk' in fijo:continue
            m0=max([int(round(a[0]/DT)) for a in WP.get(i,[])]+[ne]) if any(a[0]>te-.05 for a in WP.get(i,[])) else ne
            if any(l[0]==i and l[2]>te for l in LL) or m0>=S-2:continue
            v=(X0[k,m0]-X0[k,max(0,m0-6)])/(min(6,max(1,m0))*DT);sp=hy(*v);v=v*min(1,6/max(sp,.1));tt=(Tm[m0:]-Tm[m0])[:,None];X0[k,m0:]=X0[k,m0]+v*tau*(1-np.exp(-tt/tau))
        if gol:
            i=gol[1];k=ie[i];p=X0[k,ne].copy();sd=np.sign(p[1]) or 1
            if abs(p[1])<4:sd=np.sign(j['pel'][10][1]) or 1
            des=u_(np.array([-1.0 if p[0]>-9 else 1.5,sd*6.5]));f=lambda tt:5.2*np.where(tt<.7,tt**2/1.4,tt-.35)
            g=gol[0]+.15;tt=np.maximum(0,Tm-g);X0[k]+=0;b_=X0[k,min(S-1,int(round(g/DT)))].copy();m=Tm>=g;X0[k,m]=b_+np.outer(f(tt[m]),des)
            am=sorted([a for a in E if J_[a]['eq']==at and a!=i],key=lambda a:hy(*(X0[ie[a],ne]-p)))[:3];an=[(-1.7,-.9),(-.9,1.9),(-2.9,.7)]
            for a,(f1,l1) in zip(am,an):
                ka=ie[a];e0=X0[k]+des*f1*1.0+np.array([-des[1],des[0]])*l1*1.0;p0=X0[ka,ne].copy();tt=np.maximum(0,Tm-gol[0]-.25);D=e0-p0;dd=np.maximum(hy(*D.T),1e-6);an_=np.minimum(dd,5.8*np.where(tt<.7,tt**2/1.4,tt-.35));m=Tm>=gol[0]+.25;X0[ka,m]=p0+(D/dd[:,None]*an_[:,None])[m]
    # quietos: el que en el dato casi no se mueve
    for k in range(A):
        if hy(*(X0[k].max(0)-X0[k].min(0)))<.9 and not any(a[0]==k for a in PT):X0[k]=X0[k].mean(0)
    # ---------- 5. acomodar
    K=int(np.ceil((dura+.35)/H))+1;KT=np.arange(K)*H;M=np.zeros((S,K))
    for c in range(K):
        r=[(KT[i],1. if i==c else 0.,0.) for i in range(K)];M[:,c]=[pos(r,x)[0] for x in Tm]
    MV=np.gradient(M,DT,axis=0);MA=np.zeros_like(M);h=2;MA[h:-h]=(MV[2*h:]-MV[:-2*h])/(2*h*DT);MA[:h]=MA[h];MA[-h:]=MA[-h-1]
    ii,jj=np.triu_indices(A,1);noc=np.ones((A,S),bool)
    for n in range(S):
        for i in toca[n]:
            if i in ie:noc[ie[i],n]=False
    zb=bl[:,2]<1.95;lane=noc&zb[None,:]
    if 'gk' in fijo:lane[ie[gk],:]&=Tm<fijo['gk'][0]
    for i in E:                                  # si la conduce otro, el rival no puede estar encima de la pelota
        pass
    # la patada grabada trae su propia carrera: 1,75 m hacia donde le pega en el medio segundo de antes, y 0,6 m después. El recorrido la acompaña
    REL=[]
    for i,t_,d,cab in kd:
        n=int(round(t_/DT))
        if cab:continue
        a=max(0,n-10);REL.append((ie[i],a,n,*(d*1.75*(n-a)/10),9.));m_=min(S-1,n+12);REL.append((ie[i],n,m_,*(d*.6*(m_-n)/12),25.))
    ks=[(ie[i],int(round(t_/DT)),d) for i,t_,d,_ in kd]
    ks+=[(ie[c],int(round(t_/DT)),LL_d) for c,t_,LL_d in [(l[0],l[2],l[4][-1]) for l in LL if any(abs(l[2]-x_[2])<.01 and x_[1]==l[0] for x_ in ENT)]]
    en_=[(ie[a],ie[c],int(round(t_/DT)),*v_) for a,c,t_,v_ in ENT]
    ra_=np.array(REL) if REL else np.zeros((0,6));rk,r0,r1=(ra_[:,c].astype(int) for c in range(3))
    SEP=np.full((len(ii),S),1.32);CO=np.zeros((A,S,2))
    for i,t_,_,cab in kd:
        for q_ in np.where((ii==ie[i])|(jj==ie[i]))[0]:SEP[q_,(Tm>t_-.1)&(Tm<t_+1.0)]=1.7
    for a in toq:
        if a['que'] in('quite','tapa'):
            for q_ in np.where((ii==ie[a['i']])|(jj==ie[a['i']]))[0]:SEP[q_,abs(Tm-a['t'])<.35]=1.15
    if go and go['hace']=='vuela':CO[ie[gk],:,1]=(-1 if go['lado']=='izq' else 1)*2.4*np.clip((Tm-go['t']+.35)/.6,0,1)
    CP=CO[ii]-CO[jj];g_=[q_ for q_ in range(len(ii)) if ie[gk] in(ii[q_],jj[q_])]      # contra el golero cuentan los dos lugares: donde está y donde cae
    ii=np.r_[ii,ii[g_]];jj=np.r_[jj,jj[g_]];SEP=np.concatenate([SEP,SEP[g_]]);CP=np.concatenate([CP,np.zeros((len(g_),S,2))])
    fx=dict(sep=1.32,lan=.95,p=60.,l=60.,a=.08,v=2.,w=60.,r=1.)
    PTa=[np.array([p[c] for p in PT]) for c in range(5)] if PT else None
    def f(xx,fx=fx):
        P=xx.reshape(A,K,2);X=np.einsum('sk,akc->asc',M,P);V=np.einsum('sk,akc->asc',MV,P);C=np.einsum('sk,akc->asc',MA,P);gX=np.zeros_like(X);gV=np.zeros_like(X);gC=np.zeros_like(X);L=0
        d=X-X0;L+=(W[...,None]*d*d).sum()*DT;gX+=2*W[...,None]*d*DT
        if PT:
            k,n=PTa[0].astype(int),PTa[1].astype(int);e=X[k,n]-np.stack(PTa[2:4],1);w_=(fx['w']*PTa[4])[:,None];L+=(w_*e*e).sum();np.add.at(gX,(k,n),2*w_*e)
        e=X[rk,r1]-X[rk,r0]-ra_[:,3:5];we=ra_[:,5:6]*fx['r'];L+=(we*e*e).sum();np.add.at(gX,(rk,r1),2*we*e);np.add.at(gX,(rk,r0),-2*we*e)
        for a_,c_,n_,ex,ey in en_:
            e=X[a_,n_]-X[c_,n_]-(ex,ey);L+=20*fx['w']/60*(e@e);gX[a_,n_]+=40*fx['w']/60*e;gX[c_,n_]-=40*fx['w']/60*e
        a=np.sqrt((C*C).sum(-1)+1e-9);h_=np.maximum(0,a-4.6);L+=(fx['a']*h_*h_*20+.004*a*a).sum()*DT;gC+=((fx['a']*40*h_/a+.008)*DT)[...,None]*C
        v=np.sqrt((V*V).sum(-1)+1e-9);h_=np.maximum(0,v-7.8);L+=fx['v']*(h_*h_).sum()*DT*10;gV+=(fx['v']*20*DT*h_/v)[...,None]*V
        D=X[ii]-X[jj]+CP;r=np.sqrt((D*D).sum(-1)+1e-9);h_=np.maximum(0,SEP-r);L+=fx['p']*(h_*h_).sum()*DT;g=(-2*fx['p']*DT*h_/r)[...,None]*D;np.add.at(gX,ii,g);np.add.at(gX,jj,-g)
        D=X-bl[None,:,:2];r=np.sqrt((D*D).sum(-1)+1e-9);h_=np.maximum(0,fx['lan']-r)*lane;L+=fx['l']*(h_*h_).sum()*DT;gX+=(-2*fx['l']*DT*h_/r)[...,None]*D
        for k,n,dd in ks:
            for m_,qv in((n,1.6),(max(0,n-4),1.0)):
                h1=qv-V[k,m_]@dd
                if h1>0:L+=2.5*h1*h1;gV[k,m_]-=5*h1*dd
        G=np.einsum('sk,asc->akc',M,gX)+np.einsum('sk,asc->akc',MV,gV)+np.einsum('sk,asc->akc',MA,gC);return L,G.ravel()
    P0=np.stack([np.linalg.lstsq(M,X0[k],rcond=1e-3)[0] for k in range(A)]).ravel();P0+=np.random.default_rng(3).normal(0,.02,P0.shape)
    for et in range(4):
        o=minimize(f,P0,args=(fx,),jac=True,method='L-BFGS-B',options=dict(maxiter=500,maxcor=20));P0=o.x;fx=dict(fx,p=fx['p']*4,l=fx['l']*4,w=fx['w']*3,r=fx['r']*1.6,a=fx['a']*2.5,v=fx['v']*2)
    def escribe():
        P=P0.reshape(A,K,2)
        # ---------- 6. escribir
        act=[]
        for i in E:
            k=ie[i];r=[[round(float(KT[c]),2),round(float(P[k,c,0]),2),round(float(P[k,c,1]),2)] for c in range(K)];x=M@P[k];ext=hy(*(x.max(0)-x.min(0)))
            if ext<.6:m=np.median(x,0);r=[[0,round(m[0],2),round(m[1],2)],[round(dura,2),round(m[0],2),round(m[1],2)]]
            g=J_[i];a=dict(eq=g['eq'],arq=1 if g['arq'] else 0,rol=g['rol'])
            if i==j['yo']:a['yo']=1
            a['r']=r;act.append(a)
        # los puntos de la pelota salen de dónde quedó de verdad cada uno
        ir=lambda i,t_:pos(act[ie[i]]['r'],t_)
        pie={(i,round(t_,3)):d for i,t_,d,_ in kd};out=[];ra=lambda v:[round(float(c),2) for c in v]
        for n,z in enumerate(pel):
            y=dict(t0=round(z['t0'],3),t1=round(z['t1'],3))
            if 'lleva' in z:y['lleva']=ie[z['lleva']]
            else:
                if 'pie' in z:y['pie']=ie[z['pie']]
                if 'de' in z:y['de']=ra(z['de'])
                a=list(z['a']);sg_=pel[n+1] if n+1<len(pel) else None
                if sg_ and 'lleva' in sg_:
                    i=sg_['lleva'];p=ir(i,z['t1']);v=ir(i,z['t1']+.1)-ir(i,max(0,z['t1']-.05));v=u_(v) if hy(*v)>.05 else u_(np.array(a[:2])-p);a[:2]=p+v*.55
                elif sg_ and 'pie' in sg_:
                    i=sg_['pie'];k_=pie[(i,round(z['t1'],3))];a[:2]=ir(i,z['t1'])+(k_*.3 if sg_.get('cab') else k_*.3+np.array([k_[1],-k_[0]])*.5)
                if n and 'lleva' in pel[n-1] and 'pie' not in z:   # se la sacaron: sale de donde la llevaba
                    i=pel[n-1]['lleva'];p=ir(i,z['t0']);v=p-ir(i,z['t0']-.1);y['de']=ra([*(p+.95*u_(v)),0])
                y['a']=ra(a);y['alto']=round(float(z.get('alto',0)),2)
                if 'pie' in z:y['para']=ie.get(z['para'],-1) if z['para']>=0 else -1
                if z.get('cab'):y['cab']=1
                if 'fr' in z:y['fr']=z['fr']
            out.append(y)
        b=None
        for n,y in enumerate(out):                   # velocidad media de cada golpe
            if 'pie' in y:
                i=E[y['pie']];o_=ir(i,y['t0'])+pie[(i,y['t0'])]*(.3 if y.get('cab') else .5);y['vel']=round(float(hy(y['a'][0]-o_[0],y['a'][1]-o_[1])/(y['t1']-y['t0'])),1)
        return act,out
    act,out=escribe()
    for vez in range(2):                         # la pelota sale de donde quedó cada uno: se vuelve a acomodar con ella
        bl[:]=vuelo(act,out,Tm,{(i,round(t_,3)):(d,cab) for i,t_,d,cab in kd},E);lane[:]=noc&(bl[:,2]<1.95)[None,:]
        if 'gk' in fijo:lane[ie[gk],:]&=Tm<fijo['gk'][0]
        for q_,(a,c,n_,ex,ey) in enumerate(en_):
            r_=act[c]['r'];d=u_(pos(r_,n_*DT)-pos(r_,n_*DT-.1));sd=np.array([-d[1],d[0]]);sd=sd if sd@(ex,ey)>0 else -sd;en_[q_]=(a,c,n_,*(d*1.2+sd*.4))
        P0=minimize(f,P0,args=(fx,),jac=True,method='L-BFGS-B',options=dict(maxiter=300,maxcor=20)).x;act,out=escribe()
    if go:go=dict(go,i=ie[gk],t=round(go['t'],2),alto=round(go['alto'],2));
    tq=[dict(t=round(a['t'],2),i=ie[a['i']],que=a['que']) for a in sorted(toq,key=lambda a:a['t'])]
    return dict(id=j['id'],puesto=j['puesto'],tipo=q['tipo'],nota=q.get('nota',j['nota']),dura=dura,t0=1.0,fin=fin,act=act,pel=out,golero=go,toques=tq)

if __name__=='__main__':
    import os
    reales=json.load(open('/home/claude/mocap/jugadas/reales.json'));ids=sys.argv[1:]
    S={g['id']:g for g in json.load(open(AQ+'guiones.json'))} if ids and os.path.exists(AQ+'guiones.json') else{}
    for j in reales:
        if j['id'] in TABLA and(not ids or j['id'] in ids):S[j['id']]=arma(j,TABLA[j['id']])
    L=[S[j['id']] for j in reales if j['id'] in S and j['id'] in TABLA]
    open(AQ+'guiones.json','w').write('[\n'+',\n'.join(json.dumps(g,ensure_ascii=False,separators=(',',':')) for g in L)+'\n]\n');print(len(L),'guiones')
