# suma la segunda base (28 ligas hasta junio de 2026) al cruce y mide cuánto coincide con lo que ya tenía el juego
import csv,gzip,json,collections,re
exec(open('/home/claude/fd/cruza.py').read().split('PR={}')[0])
r=lambda t:csv.DictReader(gzip.open(f'/home/claude/fd/tm/{t}.csv.gz','rt'))
O=json.load(open('/home/claude/fd/cruce.json'))
P={}
for q in r('players'):
    y=q['date_of_birth'][:4]
    if y.isdigit() and int(y)>=1980:P[q['player_id']]=dict(id=q['player_id'],n=no(q['name']),n2='',y=int(y),f=q['date_of_birth'][:10],pos=q['position'],sub=q['sub_position'],pie=q['foot'],h=q['height_in_cm'],c=q['current_club_name'],u=q['last_season'])
S=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0,0]))
for a in r('appearances'):
    if a['competition_id'] in('FIWC','EURO','COPA','AFCN','AFAC') or a['player_id'] not in P: continue
    d=a['date'];s=S[a['player_id']][d[:4]];s[0]+=1;s[1]+=int(a['goals'] or 0);s[2]+=int(a['minutes_played'] or 0)
N=collections.defaultdict(list)
for q in P.values():
    for w in set(q['n'].split()): N[(w,q['y'])].append(q)
GEN=set('fc cf ca sc ac club de futbol football deportivo atletico cd sporting athletic united city real cs sv vfl as ss us afc fk sk nk ec esporte clube futebol del la el sad sport verein association calcio spa'.split())
tk=lambda s:{w for w in no(s).split() if len(w)>2 and w not in GEN}
n=collections.Counter();res={};pc=collections.defaultdict(lambda:[0,0,0])
for arch in ['sudamerica','europa','norteamerica','asia','africa']:
    for t in json.load(open(f'/home/claude/pq/{arch}.json'))['equipos']:
        for j in t.get('pl',[]):
            K=f"{t['id']}|{j[0]}|{j[4]}";w=no(j[0]).split();pc[t['p']][0]+=1
            if not w: continue
            b=[]
            for q in N.get((w[-1],j[4]),[]):
                s=q['n'].split();p=6 if s==w else 5 if len(w)>1 and set(w)<=set(s) else 4.5 if len(s)>1 and set(s)<=set(w) else 3 if len(w)>1 and s[0][:4]==w[0][:4] else 1 if len(w)==1 else 0
                if not p: continue
                cu=bool(tk(t['n'])&tk(q['c']));p+=4 if cu else 0;g={'Goalkeeper':'P','Defender':'D','Midfield':'M','Attack':'A'}.get(q['pos']);p+=1 if g==j[2] else -.7 if g else 0
                if j[9] and q['h']: p+=.8 if abs(float(q['h'])-j[9])<=2 else -.5
                if int(q['u'] or 0)<2022: p-=2
                b.append((p,cu,q))
            b.sort(key=lambda x:-x[0]);m=None
            if b and (b[0][0]>=6.2 or b[0][1] and b[0][0]>=5) and (len(b)<2 or b[0][0]-b[1][0]>=1.5): m=b[0][2]
            o=O.get(K)
            if m and o and m['id']!=o['id']: n['chocan']+=1;m=m if b[0][1] else None;o=None if m else o
            if not m and o and o['id'] in P: m=P[o['id']]
            if not(m or o): continue
            e=res[K]=dict(id=(m or o)['id'],arch=arch)
            if m: e.update(f=m['f'],sub=m['sub'],pie=m['pie'],h=m['h'])
            else: e.update(f=o['f'],sub=o['pos'],pie=o['pie'],h=o['h'])
            y=S.get(e['id'],{});e['r25']=y.get('2025',[0,0,0]);e['r26']=y.get('2026',[0,0,0]);a=sum(v[0] for v in y.values());g=sum(v[1] for v in y.values())
            if o and o['pj']>a: a,g=o['pj'],o['g']
            e['pj']=a;e['g']=g
            if o:
                for k in('2025','24/25','25/26'):
                    v=o['s'].get(k)
                    if v and v[2]>e['r25'][2]: e['r25']=v
            pc[t['p']][1]+=1;pc[t['p']][2]+=(not j[7] and a>0)
json.dump(res,open('/home/claude/fd/cruce2.json','w'));print(len(res),dict(n))
print({k:tuple(v) for k,v in sorted(pc.items(),key=lambda x:-x[1][1])[:44]});print('nuevos con dato',sum(v[2] for v in pc.values()))
