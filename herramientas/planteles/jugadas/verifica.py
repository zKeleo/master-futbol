#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Revisa guiones.json contra las reglas de calidad. Imprime cada violación. Uso: python3 verifica.py [ids...]"""
import json,sys,re,numpy as np
sys.path.insert(0,'/home/claude/guion')
from arma_guiones import pos
hy=np.hypot;DT=.05
def ang(a,b):return abs((np.degrees(np.arctan2(a[1],a[0])-np.arctan2(b[1],b[0]))+180)%360-180)
def revisa(g):
    V=[];di=lambda r,m:V.append((r,m));A=g['act'];n=len(A);D=g['dura'];T=np.arange(0,D+1e-6,DT);S=len(T);gl=g['golero']
    X=np.array([[pos(a['r'],t) for t in T] for a in A]);v=np.gradient(X,DT,axis=1);sp=hy(v[...,0],v[...,1]);h=2;ac=np.zeros((n,S));d_=(v[:,2*h:]-v[:,:-2*h])/(2*h*DT);ac[:,h:-h]=hy(d_[...,0],d_[...,1])
    N=lambda t:int(np.clip(round(t/DT),0,S-1));nm=lambda i:f"{A[i]['eq']}{i}"
    # 1
    if n>12:di(1,f'{n} actores')
    if sum(a['arq'] for a in A)!=1:di(1,'goleros')
    if sum(a.get('yo',0) for a in A)!=1:di(1,'sin yo')
    # 2
    con=[(q['t'],q['i']) for q in g['toques'] if q['que'] in('quite','tapa','cabeza')]
    for i in range(n):
        for j in range(i):
            d=hy(*(X[i]-X[j]).T);lim=np.full(S,1.1)
            for t,k in con:
                if k in(i,j):lim[abs(T-t)<.45]=.8
            m=d<lim-.005
            if m.any():di(2,f'{nm(j)}-{nm(i)} a {d[m].min():.2f} m en t={T[m][d[m].argmin()]:.2f}')
    # 3
    for i in range(n):
        if sp[i].max()>8.5:di(3,f'{nm(i)} velocidad {sp[i].max():.1f} en {T[sp[i].argmax()]:.1f}')
        if ac[i].max()>6.3:di(3,f'{nm(i)} aceleración {ac[i].max():.1f} en {T[ac[i].argmax()]:.1f}')
        w=np.unwrap(np.arctan2(v[i,:,1],v[i,:,0]));gi=np.gradient(gsm(w),DT);m=(sp[i]>2);c=np.sign(np.where(m&(abs(gi)>1.2),gi,0));c=c[c!=0]
        if len(c) and (np.diff(c)!=0).sum()>3:di(3,f'{nm(i)} zigzag ({(np.diff(c)!=0).sum()} cambios)')
        e=hy(*(X[i].max(0)-X[i].min(0)))
        if e<.6 and len(A[i]['r'])>2:di(3,f'{nm(i)} casi quieto pero con recorrido')
    # 4
    P=g['pel'];t=0
    for z in P:
        if abs(z['t0']-t)>.002:di(4,f"hueco en {t}")
        t=z['t1']
        if z['t1']-z['t0']<.1:di(4,f"tramo corto en {z['t0']}")
    if abs(t-D)>.002:di(4,f'la pelota termina en {t} y no en {D}')
    b=None;bl=np.zeros((S,3))
    def lleva(i,t):
        q=pos(A[i]['r'],t);w=pos(A[i]['r'],t+.05)-pos(A[i]['r'],max(0,t-.05));return q+.95*(w/max(1e-6,hy(*w)))
    te=None
    for k,z in enumerate(P):
        m=(T>=z['t0']-1e-6)&(T<=z['t1']+1e-6)
        if 'lleva' in z:
            i=z['lleva']
            if z['t1']-z['t0']<.495:di(4,f"conducción de {z['t1']-z['t0']:.2f} s de {nm(i)}")
            for q in np.where(m)[0]:bl[q,:2]=lleva(i,T[q]);bl[q,2]=0
            b=np.r_[lleva(i,z['t1']),0]
            if k and hy(*(pos(A[i]['r'],z['t0'])-P[k-1]['a'][:2]))>.6:di(5,f"{nm(i)} recibe a {hy(*(pos(A[i]['r'],z['t0'])-P[k-1]['a'][:2])):.2f} m")
            tq=[q['i'] for q in g['toques'] if abs(q['t']-z['t1'])<.3 or abs(q['t']-z['t0'])<.3]
            for r in range(n):
                if A[r]['eq']==A[i]['eq'] or r in tq:continue
                d=hy(*(X[r][m]-bl[m][:,:2]).T).min()
                if d<.55:di(4,f'{nm(r)} pisa la pelota que lleva {nm(i)} ({d:.2f})')
        else:
            a=np.array(z['a']);de=np.array(z['de']) if 'de' in z else b;T_=z['t1']-z['t0']
            if 'pie' in z:
                i=z['pie'];t0=z['t0'];p=pos(A[i]['r'],t0);kd=a[:2]-p;kd/=hy(*kd)
                if hy(*(p-de[:2]))>1.0:di(5,f'{nm(i)} le pega a {hy(*(p-de[:2])):.2f} m de la pelota en {t0}')
                o=p+kd*.5;tiro=z.get('para',-1)<0 and not any(q['que']=='despeje' and abs(q['t']-t0)<.01 for q in g['toques']);D_=hy(*(a[:2]-o));ve=D_/T_
                es_t=tiro and gl and abs(gl['t']-t0)<1.6 or any(q['que']=='tapa' and abs(q['t']-z['t1'])<.02 for q in g['toques'])
                if z.get('cab'):lo,hi=6,18
                elif es_t:lo,hi=17.5,30
                elif z['alto']>.3:lo,hi=12,22
                else:lo,hi=8,20.5
                if not lo-.05<=ve<=hi+.05:di(4,f"{'remate' if es_t else 'pase'} de {nm(i)} a {ve:.1f} m/s en {t0} (alto {z['alto']})")
                w=X[i][N(t0)]-X[i][N(max(0,t0-.6))];l4=sp[i][N(t0-.4):N(t0)+1].min()
                if hy(*w)>.5 and ang(w,kd)>100 and l4>2.6:di(5,f'{nm(i)} le pega a {ang(w,kd):.0f}° de donde venía en {t0} (mín {l4:.1f} m/s)')
                de=np.r_[o,de[2]]
                if z.get('para',-1)>=0:
                    r=z['para'];a_=pos(A[r]['r'],z['t1']);d=hy(*(a_-a[:2]))
                    if d>.62:di(5,f'{nm(r)} recibe a {d:.2f} m en {z["t1"]}')
                    d0=hy(*(pos(A[r]['r'],max(0,z['t1']-.6))-a[:2]))
                    if d0<d-.25:di(5,f'{nm(r)} se aleja de la recepción en {z["t1"]}')
            u=np.clip((T[m]-z['t0'])/T_,0,1);e=1-(1-u)**z['fr'] if z.get('fr') else u*(1+(.08 if z['alto'] else .26)*(1-u))
            for c in(0,1):bl[m,c]=de[c]+(a[c]-de[c])*e
            bl[m,2]=np.maximum(0,de[2]+(a[2]-de[2])*u+z['alto']*4*u*(1-u));b=a
            nx=P[k+1] if k+1<len(P) else{};oj={z.get('pie'),z.get('para'),nx.get('pie'),nx.get('lleva')}|{q['i'] for q in g['toques'] if abs(q['t']-z['t0'])<.3 or abs(q['t']-z['t1'])<.3}
            if gl:oj.add(gl['i'])
            for r in range(n):
                if r in oj:continue
                d=hy(*(X[r][m]-bl[m][:,:2]).T);q=(d<.6)&(bl[m][:,2]<2)
                if q.any() and T_>.05 and hy(*(a[:2]-de[:2]))>.3:di(4,f'la pelota atraviesa a {nm(r)} en {T[m][q][0]:.2f} ({d[q].min():.2f} m)')
                if hy(*(a[:2]-de[:2]))<=.3 and q.any():di(4,f'{nm(r)} pisa la pelota quieta en {T[m][q][0]:.2f}')
    # 6
    f=g['fin'];tt=[z for z in P if 'pie' in z]
    if f=='gol':
        z=tt[-1];a=z['a'];i=z['pie'];o=pos(A[i]['r'],z['t0']);y0=o[1]+(a[1]-o[1])*(-o[0])/(a[0]-o[0])
        if not(abs(a[0]-1.7)<.05 and abs(a[1])<=3.2 and a[2]<=2.1 and abs(y0)<3.4):di(6,f'gol mal: {a} y0={y0:.1f}')
        q=pos(A[gl['i']]['r'],gl['t']);d=hy(*(bl[N(gl['t'])][:2]-q))
        if d<1.2:di(6,f'golero a {d:.2f} de la pelota del gol')
        te=z['t1']
    elif f=='afuera':
        z=tt[-1];a=z['a'];te=z['t1']
        if not((4.1<=abs(a[1])<=6.8 and abs(a[0])<.1) or a[2]>2.7):di(6,f'afuera raro {a}')
        w=P[P.index(z)+1]['a'];y2=a[1]+(w[1]-a[1])*2/max(.1,w[0]-a[0])
        if a[2]<2.7 and(abs(y2)<3.85 or y2*a[1]<0):di(6,f'pega en la red de afuera (y={y2:.1f})')
        if P[P.index(z)+1]['a'][0]<1.8:di(6,'no sigue detrás del arco')
        q=pos(A[gl['i']]['r'],gl['t']);d=hy(*(bl[N(gl['t'])][:2]-q))
        if d<1.0 and bl[N(gl['t'])][2]<2.6:di(6,f'golero a {d:.2f} de la pelota que se va')
    elif f=='atajado':
        te=gl['t'];q=pos(A[gl['i']]['r'],te);d=hy(*(bl[N(te)][:2]-q))
        if d>2.1:di(6,f'golero ataja a {d:.2f} m')
    elif f=='tapado':
        te=max(q['t'] for q in g['toques'] if q['que']=='tapa')
        for q in g['toques']:
            if q['que']=='tapa':
                d=hy(*(pos(A[q['i']]['r'],q['t'])-bl[N(q['t'])][:2]))
                if d>.8:di(6,f"{nm(q['i'])} tapa a {d:.2f} m")
    for q in g['toques']:
        if q['que']=='quite':
            d=hy(*(pos(A[q['i']]['r'],q['t'])-bl[max(0,N(q['t'])-1)][:2]))
            if d>.95:di(6,f"{nm(q['i'])} hace el quite a {d:.2f} m")
    if te is not None and not 1.2-.02<=D-te:di(6,f'solo {D-te:.2f} s después')
    # 7, 8
    if not 4.2<=D<=7.3:di(7,f'dura {D}')
    y=bl[N(1.0)][1]
    if 'izquierda' in g['tipo'] and y<2 or 'derecha' in g['tipo'] and y>-2:di(8,f"{g['tipo']} pero y={y:.1f}")
    if len(g['tipo'])>46 or not g['tipo'][0].isupper():di(8,'nombre '+g['tipo'])
    return V,dict(X=X,T=T,bl=bl,sp=sp,ac=ac)
def gsm(w):
    k=np.exp(-np.arange(-6,7)**2/2/2.5**2);k/=k.sum();return np.convolve(np.pad(w,6,'edge'),k,'valid')
if __name__=='__main__':
    L=json.load(open('/home/claude/guion/guiones.json'));tot=0;ids=sys.argv[1:];c={}
    for g in L:
        if ids and g['id'] not in ids:continue
        V,_=revisa(g);tot+=len(V);c[g['puesto']]=c.get(g['puesto'],0)+1
        for r,m in V:print(g['id'],f'[{r}]',m)
    print(sum(c.values()),'jugadas',c,'->',tot,'violaciones')
