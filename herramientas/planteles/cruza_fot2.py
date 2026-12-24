# segunda pasada: mismo club y mismo nombre, aunque la edad no coincida o el nombre venga abreviado
import json,glob,collections
exec(open('/home/claude/fd/cruza.py').read().split('PR={}')[0])
raw=open('/home/claude/fd/cruza_ea.py').read();exec([l for l in raw.split('\n') if l.startswith('M={')][0]);M.update({'DM':4,'AM':6,'SS':6,'CF':9})
F=json.load(open('cruce_fot.json'));E={}
for f in glob.glob('fot/eq/*.json'):
    e=json.load(open(f))
    if e and e['pl']: E[f]=e
Q=collections.defaultdict(set)
for f,e in E.items():
    for x in e['pl']: Q[(no(x[0]),(x[1] or '')[:4])].add(f)
G={'P':{0},'D':{1,2,3,4,7,8},'M':{1,3,4,5,6,7,8,9},'A':{5,6,7,8,9}};nu=0;ej=[]
for a in ['sudamerica','europa','norteamerica','asia','africa']:
    for t in json.load(open(f'/home/claude/pq/{a}.json'))['equipos']:
        v=collections.Counter(f for j in t.get('pl') or [] for f in Q.get((no(j[0]),str(j[4])),()))
        if not v: continue
        f,n=v.most_common(1)[0]
        if n<4: continue
        L=[(no(x[0]).split(),x) for x in E[f]['pl'] if x[2] and no(x[0])]
        T=[no(j[0]).split() for j in t['pl']]
        for j in t['pl']:
            k=f"{t['id']}|{j[0]}|{j[4]}"
            if k in F or j[2]=='P': continue
            w=no(j[0]).split()
            if not w: continue
            c=[]
            for z,x in L:
                p=list(dict.fromkeys(M[y.strip()] for y in x[2].split(',') if y.strip() in M))
                if not p or 0 in p or not set(p)&G[j[2]]: continue
                dy=abs(int(x[1][:4])-j[4]) if x[1] else 9
                if set(z)==set(w) or (len(w)>1 and len(z)>1 and (set(w)<=set(z) or set(z)<=set(w))): s=3
                elif z[-1]==w[-1] and z[0][0]==w[0][0] and dy<=2: s=2
                elif (len(w)==1 or len(z)==1) and (w[-1] in z or z[-1] in w) and dy<=1: s=2
                elif z[-1]==w[-1] and dy==0 and sum(1 for q in T if q[-1]==w[-1])==1: s=2
                else: continue
                c.append((s,-dy,p))
            c.sort(key=lambda y:(y[0],y[1]),reverse=True)
            if c and (len(c)==1 or c[0][:2]>c[1][:2]): F[k]=[c[0][2],26,[],c[0][0]];nu+=1;ej.append(k)
json.dump(F,open('cruce_fot.json','w'));print('segunda pasada',nu,len(F),ej[::max(1,nu//8)])
