import json,re,statistics as st,math
for p in('sudamerica','europa'):
    t=open(f'/tmp/inv_{p}.txt').read();m=re.search(r'DATO (\[.*\])',t)
    if not m:print(p,'sin dato');continue
    D=json.loads(m[1]);print(p,len(D))
    for lo in range(35,95,5):
        g=[d for d in D if lo<=d[2]<lo+5 and d[3]>0]
        if len(g)<3:continue
        f=lambda i,k:round(st.mean(d[i][k] for d in g),1)
        print(lo,len(g),'inv/real x%.2f'%math.exp(st.mean(math.log(max(d[4],.01)/d[3]) for d in g)),'real',[f(5,k) for k in range(5)],'inv',[f(6,k) for k in range(5)],'fz %.1f'%st.mean(d[7]-d[2] for d in g))
    for d in D:
        if d[0] in('Peñarol','Nacional','Montevideo City Torque','Flamengo','Palmeiras','Boca Juniors','River Plate','Real Madrid','Barcelona'):print(d[:5])
