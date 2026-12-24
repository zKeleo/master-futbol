import csv,json,re,unicodedata,collections
csv.field_size_limit(10**9)
D='/home/claude/fd/d/'
no=lambda s:re.sub(r'\s+',' ',re.sub(r'[^a-z ]',' ',unicodedata.normalize('NFD',(s or '').lower().replace('ø','o').replace('ł','l').replace('đ','d').replace('ı','i').replace('ß','ss').replace('æ','ae').replace('-',' ')).encode('ascii','ignore').decode())).strip()
PR={};N=collections.defaultdict(list)
for r in csv.DictReader(open(D+'player_profiles.csv')):
    n=re.sub(r' \(\d+\)$','',r['player_name']);y=(r['date_of_birth'] or '')[:4]
    if not y.isdigit() or int(y)<1980: continue
    q=dict(id=r['player_id'],n=no(n),n2=no(r['name_in_home_country']),y=int(y),f=r['date_of_birth'],pos=r['position'],mp=r['main_position'],c=no(r['current_club_name']),cit=r['citizenship'],h=r['height'],pie=r['foot'])
    PR[q['id']]=q
    for t in {q['n'],q['n2']}:
        if t: N[(t.split()[-1],q['y'])].append(q);
        if len(t.split())>1:
            for w in t.split()[:-1]: N[(w,q['y'])].append(q)
SE=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0,0]));CL=collections.defaultdict(set);tot=collections.Counter()
FILT=re.compile(r'\bu-?\s?(1[4-9]|2[0-3])\b|youth|junior|primavera|friendl|juniores|reserve|sub[- ]?\d\d|testspiel|u1[4-9]|u2[0-3]',re.I)
for r in csv.DictReader(open(D+'player_performances.csv')):
    if r['player_id'] not in PR: continue
    CL[r['player_id']].add(no(r['team_name']))
    if FILT.search(r['competition_name']) or FILT.search(r['team_name']): continue
    s=SE[r['player_id']][r['season_name']];f=lambda k:int(float(r[k] or 0))
    s[0]+=f('nb_on_pitch');s[1]+=f('goals');s[2]+=f('minutes_played');tot[r['season_name']]+=1
print(len(PR),sorted(tot.items(),key=lambda x:-x[1])[:14]);print({k:v for k,v in tot.items() if k in('2026','26/27','25/26','2025','24/25')})
GEN=set('fc cf ca sc ac club de futbol football deportivo atletico cd sporting athletic united city real cs sv vfl as ss us afc fk sk nk ec esporte clube futebol del la el sad'.split())
tk=lambda s:{w for w in no(s).split() if len(w)>2 and w not in GEN}
out={};st=collections.defaultdict(lambda:[0,0,0,0])
for arch in ['sudamerica','europa','norteamerica','asia','africa']:
    for t in json.load(open(f'/home/claude/pq/{arch}.json'))['equipos']:
        ct=tk(t['n'])
        for j in t.get('pl',[]):
            a=no(j[0]);w=a.split();c=st[(arch,t['p'])];c[0]+=1;c[1]+=not j[7]
            if not w: continue
            cand={}
            for y in(j[4],) if j[7] else (j[4],j[4]-1,j[4]+1):
                for q in N.get((w[-1],y),[]): cand[q['id']]=q
            b=[]
            for q in cand.values():
                p=0
                for nn in(q['n'],q['n2']):
                    s=nn.split()
                    if not s: continue
                    if nn==a: p=max(p,6)
                    elif set(w)<=set(s) and len(w)>1: p=max(p,5)
                    elif set(s)<=set(w) and len(s)>1: p=max(p,4.5)
                    elif len(w)>1 and w[-1] in s and s[0][:4]==w[0][:4]: p=max(p,3)
                if not p: continue
                p-=abs(q['y']-j[4])*1.5
                cc=set().union(*[tk(x) for x in CL[q['id']]|{q['c']}]) if CL[q['id']] or q['c'] else set()
                cu=bool(ct&tk(q['c']));ha=bool(ct&cc);p+=5 if cu else 3 if ha else 0
                g={'Goalkeeper':'P','Defender':'D','Midfield':'M','Attack':'A'}.get(q['pos'].split(' - ')[0]);p+=1 if g==j[2] else -.5 if g else 0
                if j[9] and q['h'] and float(q['h'])>100: p+=.8 if abs(float(q['h'])-j[9])<=2 else -.5
                b.append((p,cu or ha,q))
            b.sort(key=lambda x:-x[0])
            if b and (b[0][1] and b[0][0]>=6 or b[0][0]>=6.5 and w and len(w)>1 and b[0][2]['y']==j[4]) and (len(b)<2 or b[0][0]-b[1][0]>=1.5):
                q=b[0][2];c[2]+=1;c[3]+=not j[7];S=SE[q['id']]
                out[f"{t['id']}|{j[0]}|{j[4]}"]=dict(id=q['id'],f=q['f'],pos=q['pos'],h=q['h'],pie=q['pie'],pj=sum(s[0] for s in S.values()),g=sum(s[1] for s in S.values()),mi=sum(s[2] for s in S.values()),s={k:v for k,v in S.items() if k in('2026','2025','2024','25/26','24/25','26/27','23/24')},club=b[0][1])
json.dump(out,open('/home/claude/fd/cruce.json','w'))
A=[0,0,0,0]
for k,v in sorted(st.items(),key=lambda x:-x[1][0])[:45]: print(k,'jug',v[0],'sin dato',v[1],'encontrados',v[2],'de los sin dato',v[3])
for v in st.values(): A=[x+y for x,y in zip(A,v)]
print('TOTAL',A)
for k,v in out.items():
    if 'Cosentino' in k or 'Crucci' in k or 'Alberti|' in k: print(k,v)
