#!/usr/bin/env python3
"""Dibuja las jugadas de guiones.json desde arriba. python3 hoja.py salida.png [columnas] [ids...]"""
import json,sys,numpy as np
sys.path.insert(0,'/home/claude/guion')
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from verifica import revisa,pos
def dib(ax,g):
    V,D=revisa(g);A=g['act'];X,T,bl=D['X'],D['T'],D['bl'];ax.set_facecolor('#1d4d33')
    for (x0,x1,y) in((-16.5,0,20.15),(-5.5,0,9.15)):ax.plot([y,y,-y,-y],[x1,x0,x0,x1],color='w',lw=.6,alpha=.6)
    ax.axhline(0,color='w',lw=.7,alpha=.7);ax.plot([3.66,3.66,-3.66,-3.66],[0,2,2,0],color='w',lw=1.5);ax.axvline(34,color='w',lw=.6);ax.axvline(-34,color='w',lw=.6)
    for i,a in enumerate(A):
        c='#ffe14d' if a.get('yo') else '#7fd6ff' if a['eq']=='n' else '#ff9a8a';ax.plot(X[i][:,1],X[i][:,0],color=c,lw=1.1,alpha=.75)
        for t in range(0,int(g['dura'])+1):
            p=X[i][int(t/.05)];ax.plot(p[1],p[0],'o',ms=2.2 if t else 5,color=c)
        p=X[i][20];ax.text(p[1],p[0],str(i)+('G' if a['arq'] else ''),color='k',fontsize=6.5,ha='center',va='center',bbox=dict(boxstyle='circle,pad=.18',fc=c,ec='k' if not a.get('yo') else 'w',lw=.5))
        p=X[i][-1];ax.plot(p[1],p[0],'s',ms=4,color=c,mec='k',mew=.4)
    for z in g['pel']:
        m=(T>=z['t0']-1e-6)&(T<=z['t1']+1e-6);q=bl[m];ax.plot(q[:,1],q[:,0],'-' if 'lleva' in z else '--',color='#fff' if 'lleva' in z else '#ffb000' if 'pie' in z else '#ff50ff',lw=1.7)
        if len(q):ax.text(q[0][1]+.4,q[0][0]+.3,f"{z['t0']:.1f}",color='w',fontsize=6)
    p=np.concatenate([bl[:,:2],X[:,20]]);x0,x1=min(p[:,0].min()-2,-18),3.5;y0,y1=p[:,1].min()-3,p[:,1].max()+3;ax.set_xlim(y1,y0);ax.set_ylim(x0,x1+1);ax.set_aspect('equal');ax.set_xticks([]);ax.set_yticks([])
    go=g['golero'];ax.set_title(f"{g['id']} {g['tipo']} [{g['fin']}] {g['dura']}s n{len(A)} v{len(V)}"+(f"\ngol: {go['hace']} {go['lado']} t{go['t']}" if go else '\n-'),fontsize=7,loc='left',color='k')
L=json.load(open('/home/claude/guion/guiones.json'));ids=sys.argv[3:];L=[g for g in L if not ids or g['id'] in ids];nc=int(sys.argv[2]) if len(sys.argv)>2 else 6;nf=-(-len(L)//nc)
f,ax=plt.subplots(nf,nc,figsize=(4.6*nc,4.3*nf),squeeze=False)
for a in ax.flat:a.axis('off')
for a,g in zip(ax.flat,L):a.axis('on');dib(a,g)
plt.tight_layout(pad=.4);plt.savefig(sys.argv[1] if len(sys.argv)>1 else '/home/claude/guion/hoja.png',dpi=95)
