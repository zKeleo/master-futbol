import json,pickle,collections
H=pickle.load(open('/home/claude/fd/lugares.pkl','rb'));I=json.load(open('/home/claude/fd/cruce3id.json'));R=json.load(open('/home/claude/fd/cruce2.json'))
SUB={'Goalkeeper':0,'Right-Back':1,'Centre-Back':2,'Left-Back':3,'Defensive Midfield':4,'Central Midfield':5,'Attacking Midfield':6,'Right Winger':7,'Left Winger':8,'Centre-Forward':9,'Right Midfield':7,'Left Midfield':8,'Second Striker':6}
N='ARQ LD DFC LI MCD MC MCO ED EI DC'.split()
X=[[0,34,34,34,34,34,34,34,34,34],[34,0,6,4,8,8,12,5,8,14],[34,6,0,6,5,9,13,14,14,14],[34,4,6,0,8,8,12,8,5,14],[34,8,5,8,0,2,6,10,10,14],[34,8,9,8,2,0,3,6,6,10],[34,12,13,12,6,3,0,3,3,6],[34,5,14,8,10,6,3,0,2,4],[34,8,14,5,10,6,3,2,0,4],[34,14,14,14,14,10,6,4,4,0]]
tm=lambda k:SUB.get(((R.get(k) or {}).get('sub') or '').split(' - ')[-1])
def slots(f):
    # de la formación al puesto de cada casillero: línea por línea, de derecha a izquierda
    a=[int(x) for x in f.split('-')];
    if sum(a)!=10 or len(a) not in(3,4,5): return None
    o=[0];d=a[0];o+=[2]*3 if d==3 else [1,2,2,3] if d==4 else [1,2,2,2,3] if d==5 else [2]*d
    med,at=a[1:-1],a[-1];ala=d==3
    for i,n in enumerate(med):
        pri,ult=i==0,i==len(med)-1;solo=len(med)==1
        if n>=4:
            c=[5]*(n-2) if solo else [5]*(n-2) if pri or ult else [5]*(n-2)
            if not solo and i==1 and med[0]==1: c=[5]*(n-2)      # 4-1-4-1
            o+=[1 if ala and pri else 7]+c+[3 if ala and pri else 8]
        elif n==3: o+=[5,4,5] if solo else [5,4,5] if pri else [7,6,8]
        elif n==2: o+=[5,5] if solo else [4,5] if pri else [6,6]
        elif n==1: o+=[4] if pri else [6]
        else: o+=[5]*n
    o+=[7,9,8] if at==3 else [9]*at
    return o
SL={}
PE={2026:4,2025:4,2024:2.5,2023:1.5}
def calc(p,mi=3):
    c=collections.Counter();n=0
    for (f,i,y),q in H.get(p,{}).items():
        if y<2023: continue
        if f not in SL: SL[f]=slots(f)
        if not SL[f]: continue
        c[SL[f][i-1]]+=q*PE[y];n+=q
    if n<mi or not c: return None
    # lo que pasa menos de 1 de cada 12 veces es ruido del orden
    T=sum(c.values());c={k:v/T for k,v in c.items()};
    P=max(c,key=lambda k:c[k]+.45*sum(v for q,v in c.items() if q!=k and X[k][q]<=2));s=[k for k in c if k!=P and c[k]>=.1]
    s.sort(key=lambda k:-c[k]);return P,(s[0] if s else None),n,c
if __name__=='__main__':
    n=collections.Counter();m=collections.Counter()
    for k,v in I.items():
        t=tm(k);r=calc(v[4])
        if t is None or not r or t==0: continue
        if r[0]==0: continue
        n['tot']+=1;n['igual']+=r[0]==t;n['cerca']+=X[r[0]][t]<=3;n['alguno']+=t in r[:2];
        if X[r[0]][t]>3: m[(N[t],N[r[0]])]+=1
    print({k:(v,round(v/n['tot'],3)) for k,v in n.items()},m.most_common(12))
    exec(open('/home/claude/scripts/arma_datos29.py').read().split("MANO={")[0].split("S=json.load")[0]);
    s=open('/home/claude/scripts/uru_pu29.txt').read();U={s[i:i+6]:s[i+6:i+8].strip() for i in range(0,len(s),8)}
    P=json.load(open('/home/claude/pq29/sudamerica.json'));n=collections.Counter()
    for t in P['equipos']:
        if t['id'] not in {f't{i}' for i in range(1,17)}: continue
        for j in t['pl']:
            q=U.get(h36(f'{j[0]}|{j[4]}'));v=I.get(f"{t['id']}|{j[0]}|{j[4]}");r=v and calc(v[4])
            if not q or not r: continue
            q=[int(c) for c in q];n['tot']+=1;n['igual']+=r[0]==q[0];n['cerca']+=min(X[r[0]][c] for c in q)<=3;
            if min(X[r[0]][c] for c in q)>3: print(j[0],'puse',[N[c] for c in q],'jugó',{N[a]:round(b,2) for a,b in r[3].items()},r[2])
    print('Uruguay',dict(n))
    c=[r for r in (calc(v[4]) for v in I.values()) if r];print('con lugar calculado',len(c),'de',len(I))
