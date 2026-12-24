# FotMob: planteles de hoy con todos los puestos y la fecha de nacimiento
import glob,json,collections
src=open('/home/claude/fd/cruza_tmx.py').read().split("exec(src.split(\"d=duckdb")[0]
raw=open('/home/claude/fd/cruza_ea.py').read()
exec(raw.split("d=duckdb.connect()")[0])
M.update({'LWB':3,'RWB':1,'DM':4,'AM':6,'SS':6,'CF':9,'LM':8,'RM':7})
B={};raros=collections.Counter()
for f in glob.glob('/home/claude/fd/fot/eq/*.json'):
    e=json.load(open(f))
    if not e: continue
    for n,d,p,na,num in e['pl']:
        if not d or not p: continue
        L=[x.strip() for x in p.split(',')]
        for x in L:
            if x not in M: raros[x]+=1
        q=list(dict.fromkeys(M[x] for x in L if x in M))
        if q:
            k=(n,d);b=B.setdefault(k,dict(n={n},y=int(d[:4]),na=na or '',c=set(),p=q,v=26));b['c'].add(e['n'] or '')
print(len(B),raros)
del pos
exec('def cruza'+raw.split('def cruza')[1].split("cruza(B,'ea')")[0]);G={'P':{0},'D':{1,2,3,4},'M':{1,3,4,5,6,7,8},'A':{6,7,8,9}};CM=set('club deportivo atletico sporting athletic united city football futbol real sport sports association'.split())
B={i:b for i,b in enumerate(B.values())}
R_=json.load(open('/home/claude/fd/cruce2.json'))
def tm(k): return SUB.get(((R_.get(k) or {}).get('sub') or '').split(' - ')[-1])
cruza(B,'fot')
if __name__=='__main__':
    o=json.load(open('/home/claude/fd/cruce_fot.json'));m=collections.Counter();ej=collections.defaultdict(list)
    for k,(p,v,b,s) in o.items():
        t=tm(k)
        if t in(None,0) or p[0]==t: continue
        m[(N[t],'/'.join(N[x] for x in p))]+=1;ej[(N[t],N[p[0]])].append(k.split('|')[1])
    print(m.most_common(40));print({k:v[:4] for k,v in list(ej.items())[:14]})
