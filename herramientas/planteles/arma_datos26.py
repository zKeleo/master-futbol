"""Mete en los paquetes los partidos, goles y puestos que faltaban (bases abiertas de Transfermarkt en GitHub: salimt/football-datasets y dcaribou/transfermarkt-datasets,
cruzadas en fd/cruza.py y fd/cruza2.py, más las carreras de Primera de Uruguay en fd/uru_fb.txt). A los que estaban en cero les recalcula el nivel como al resto.
Deja los paquetes en pq26/ y datos26.txt para las partidas empezadas: 6 de nombre y año, 2 de puesto, 2 de partidos, 2 de goles, 1 de nivel y 1 de techo (base 36)."""
import json,collections,random,hashlib,numpy as np,os,sys
A='/home/claude/';R=json.load(open(A+'fd/cruce2.json'));os.makedirs(A+'pq26',exist_ok=True);ANIO=2027
SUB={'Goalkeeper':0,'Right-Back':1,'Centre-Back':2,'Left-Back':3,'Defensive Midfield':4,'Central Midfield':5,'Attacking Midfield':6,'Right Winger':7,'Left Winger':8,'Centre-Forward':9,'Right Midfield':7,'Left Midfield':8,'Second Striker':6}
F=['sudamerica','europa','norteamerica','asia','africa'];P={f:json.load(open(A+f'pq/{f}.json')) for f in F}
FB={};cur=None
for l in open(A+'fd/uru_fb.txt'):
    l=l.strip().split('|')
    if len(l)>1: FB[l[0]]=(int(l[1]),int(l[2]))
def h36(t):
    h=0
    for c in t.encode('utf-16-le').decode('utf-16-le'):
        h=(h*31+ord(c)) & 0xffffffff
        if h>=1<<31:h-=1<<32
    h=abs(h);d='0123456789abcdefghijklmnopqrstuvwxyz';o=''
    while h:h,r=divmod(h,36);o=d[r]+o
    return o.rjust(6,'0')[-7:]
b36=lambda n,k:np.base_repr(min(n,36**k-1),36).lower().rjust(k,'0')
ONCE={'P':1,'D':4,'M':3,'A':3}
def fz(L):
    s=[];
    for p,n in ONCE.items(): s+=sorted((x[5] for x in L if x[2]==p),reverse=True)[:n]
    return sum(s)/max(1,len(s))
def ras(j,pj,g):
    e=ANIO-j[4];gp=g/max(40,pj)
    return [1,min(1,pj/60),min(1,pj/240),min(1,pj/420),min(.5,gp)*(j[2]=='A'),min(.3,gp)*(j[2]=='M'),max(0,e-31),max(0,22-e),min(1,pj/60)*(e<=23),(j[1] or 99)<=11]
# cuánto pesa la carrera adentro de cada club, con los que sí tenían datos
X=[];Y=[]
for f in F:
    for t in P[f]['equipos']:
        L=t.get('pl') or []
        if len(L)<14: continue
        c=fz(L)
        for j in L:
            if j[7]: X.append(ras(j,j[7],j[8]));Y.append(j[5]-c)
X=np.array(X,float);Y=np.array(Y);w=np.linalg.solve(X.T@X+np.eye(X.shape[1])*3,X.T@Y);print('pesos',w.round(2),'error',round(float((X@w-Y).std()),2))
n=collections.Counter();out={};cub=[]
for f in F:
    for t in P[f]['equipos']:
        L=t.get('pl') or []
        if not L: continue
        c0=fz(L);cam=[]
        for j in L:
            r=R.get(f"{t['id']}|{j[0]}|{j[4]}");o=list(j);n['jugadores']+=1
            pj,g=(r['pj'],r['g']) if r else (0,0)
            if t['p']=='URU' and j[0] in FB and FB[j[0]][0]>pj: pj,g=FB[j[0]]
            if r:
                c=SUB.get((r['sub'] or '').split(' - ')[-1]);q=str(j[10])
                if c is not None and int(q[0])!=c and (c==0)==(j[2]=='P'):
                    j[10]=str(c)+(q[0] if int(q[0]) else '');n['puesto']+=1
            if pj>j[7]:
                n['en cero' if not j[7] else 'mas partidos']+=1
                if not j[7]:
                    v=float(np.dot(ras(j,pj,g),w));d=round(c0+v-j[5]);d=max(0,min(8,d))
                    if j[0]=='Luciano Cosentino': d=max(d,6)   # 11 goles en 20 partidos en 2026
                    ed=ANIO-j[4];j[5]+=d
                    rg=random.Random(int(hashlib.md5((t['id']+j[0]).encode()).hexdigest()[:8],16));pr=max(0,min(1,.35+(j[5]-c0)/14))
                    j[6]=max(j[6],min(97,j[5]+(round(max(0,26-ed)*(.35+.85*pr)*rg.uniform(.75,1.15)) if ed<26 else 0)));n[f'sube {min(d,8)}']+=1
                j[7],j[8]=pj,max(g,j[8])
            if o!=j: out[h36(f'{j[0]}|{j[4]}')]=(str(j[10]),j[7]-o[7],j[8]-o[8],j[5]-o[5],j[6]-o[6])
        cub.append(fz(L)-c0)
    s=json.dumps(P[f],ensure_ascii=False,separators=(',',':'));open(A+f'pq26/{f}.json','w').write(s);print(f,len(s.encode()))
print(dict(n));cub=np.array(cub);print('nivel de los clubes: cambia en promedio',cub.mean().round(2),'máximo',cub.max().round(2))
open(A+'master-futbol/datos26.txt','w').write(''.join(k+v[0].ljust(2)+b36(v[1],2)+b36(v[2],2)+b36(v[3],1)+b36(v[4],1) for k,v in out.items()));print(len(out),os.path.getsize(A+'master-futbol/datos26.txt'))
T={t['id']:t for t in P['sudamerica']['equipos']}
for i in('t9','t1','t2'):
    print(T[i]['n'],[(j[0].split()[-1],ANIO-j[4],j[5],j[6],j[7],j[10]) for j in T[i]['pl']])
