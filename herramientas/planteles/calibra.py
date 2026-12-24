import json,pickle,collections
H=pickle.load(open('/home/claude/fd/lugares.pkl','rb'));I=json.load(open('/home/claude/fd/cruce3id.json'));R=json.load(open('/home/claude/fd/cruce2.json'))
SUB={'Goalkeeper':0,'Right-Back':1,'Centre-Back':2,'Left-Back':3,'Defensive Midfield':4,'Central Midfield':5,'Attacking Midfield':6,'Right Winger':7,'Left Winger':8,'Centre-Forward':9,'Right Midfield':7,'Left Midfield':8,'Second Striker':6}
N='ARQ LD DFC LI MCD MC MCO ED EI DC'.split();G=collections.defaultdict(collections.Counter)
for k,v in I.items():
    c=SUB.get(((R.get(k) or {}).get('sub') or '').split(' - ')[-1])
    if c is None: continue
    for (f,i,y),n in H.get(v[4],{}).items(): G[(f,i)][c]+=min(n,8)
F=collections.Counter()
for (f,i),c in G.items():
    if i==2: F[f]+=sum(c.values())
for f,_ in F.most_common(10): print(f,[(N[G[(f,i)].most_common(1)[0][0]],round(G[(f,i)].most_common(1)[0][1]/sum(G[(f,i)].values()),2)) for i in range(1,12)])
