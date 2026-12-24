import csv,re,json,pickle,collections
csv.field_size_limit(10**8);D='/home/claude/fd/kg/'
def pos(s):
    o=[]
    for g in s.split(','):
        g=g.strip()
        if not g: continue
        if g.startswith('GK'): o.append(0);continue
        m=re.match(r'([A-Z/]+)\s*(?:\(([RLC]+)\))?',g)
        if not m: continue
        for a in m[1].split('/'):
            for l in (m[2] or 'C'):
                p={'D':{'C':2,'R':1,'L':3},'WB':{'R':1,'L':3,'C':2},'DM':{'C':4,'R':4,'L':4},'M':{'C':5,'R':7,'L':8},'AM':{'C':6,'R':7,'L':8},'ST':{'C':9,'R':9,'L':9},'S':{'C':9,'R':9,'L':9}}.get(a,{}).get(l)
                if p is not None and p not in o: o.append(p)
    return o
B={}
for f,v in [('football-manager-22-complete-player-dataset/fm20data.csv',20),('football-manager-22-complete-player-dataset/fm21data.csv',21),('football-manager-22-complete-player-dataset/fm22data.csv',22),('football-manager-22-complete-player-dataset/fm2023.csv',23),('football-manager-2023-dataset/merged_players (1).csv',23)]:
    n=b=0
    with open(D+f,encoding='utf-8-sig',errors='replace') as h:
        r=csv.reader(h);H=[x.strip() for x in next(r)];ix={k:i for i,k in reversed(list(enumerate(H)))}
        for z in r:
            if len(z)<len(H)-3: b+=1;continue
            g=lambda k:z[ix[k]].strip() if k in ix else ''
            y=re.search(r'\b(19|20)\d\d\b',g('DoB') or g('DOB'));p=pos(g('Position'))
            if not y or not p: b+=1;continue
            bp=pos(g('Best Pos')) if 'Best Pos' in ix else []
            u=g('UID').strip('r-');e=B.get(u)or dict(n=set(),y=int(y[0]),na=g('Nat'),c=set(),bp=[])
            e['n'].add(g('Name'));e['c'].add(g('Club'));e['p']=p;e['v']=v
            if bp: e['bp']=bp
            B[u]=e;n+=1
    print(f[-24:],n,'mal',b,len(B))
pickle.dump(B,open('/home/claude/fd/fm.pkl','wb'));import random
for u in random.sample(list(B),6): print(B[u])
print([e for e in B.values() if any('Cosentino' in n for n in e['n'])][:3])
