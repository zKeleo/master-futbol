# tercera base (API-Football, CC-BY 4.0, eatpizzanot/soccer-dataset en Hugging Face): 271 ligas hasta febrero de 2026. No trae nacimiento: se empareja por club y nombre, o por nombre completo único
import duckdb,json,collections,re
exec(open('/home/claude/fd/cruza.py').read().split('PR={}')[0])
d=duckdb.connect()
for t in 'players teams leagues fixtures fixture_players fixture_players_stats_flat'.split(): d.execute(f"create view {t} as select * from '/home/claude/fd/af/{t}.parquet'")
d.execute("""create table a as select fp.player_id p,fp.team_id t,fp.fixture_id f,any_value(fp.player_name) n,any_value(fx.date_utc) dt,any_value(l.country) c,any_value(l.name) ln,
 max(coalesce(fp.minutes,0)) mi,bool_or(fp.is_starter) st,mode(fp.position) pos,max(coalesce(s.goals_total,0)) g,bool_or(s.fixture_player_id is not null) cu
 from fixture_players fp join fixtures fx on fx.id=fp.fixture_id join leagues l on l.id=fx.league_id left join fixture_players_stats_flat s on s.fixture_player_id=fp.id where fp.player_id is not null group by 1,2,3""")
d.execute("delete from a where not(mi>0 or st) or (c='World' and ln not in('Copa Libertadores','Copa Sudamericana','UEFA Champions League','UEFA Europa League','UEFA Conference League','FIFA Club World Cup'))")
C={'URU':'Uruguay','CHI':'Chile','PER':'Peru','ECU':'Ecuador','VEN':'Venezuela','BOL':'Bolivia','COL':'Colombia','PAR':'Paraguay','ARG':'Argentina','BRA':'Brazil','ALG':'Algeria','EGY':'Egypt','TUN':'Tunisia','MAR':'Morocco','RSA':'South Africa','IRN':'Iran','HON':'Honduras','CRC':'Costa Rica','IND':'India','UAE':'UAE','KSA':'Saudi Arabia','QAT':'Qatar','JPN':'Japan','KOR':'South Korea','CHN':'China','AUS':'Australia','MEX':'Mexico','USA':'USA','CAN':'Canada','ENG':'England','ESP':'Spain','ITA':'Italy','GER':'Germany','FRA':'France','POR':'Portugal','NED':'Netherlands','BEL':'Belgium','TUR':'Turkey','SCO':'Scotland','GRE':'Greece','SUI':'Switzerland','AUT':'Austria','DEN':'Denmark','NOR':'Norway','SWE':'Sweden','POL':'Poland','CZE':'Czech Republic','CRO':'Croatia','SRB':'Serbia','UKR':'Ukraine','ROU':'Romania'}
TN=dict(d.execute("select id,name from teams").fetchall());PN={i:n for i,n in d.execute("select id,name from players").fetchall()}
TC=collections.defaultdict(collections.Counter)
for t,c,n in d.execute("select t,c,count(*) from a where c<>'World' group by 1,2").fetchall(): TC[t][c]+=n
TP=collections.defaultdict(list)
for t,c in TC.items(): TP[c.most_common(1)[0][0]].append(t)
J=collections.defaultdict(lambda:dict(pj=0,g=0,cu=0,t={},n=set(),pos=collections.Counter(),a=None,z=None,c=collections.Counter()))
for p,t,n,c,pj,g,a,z,pos,cu in d.execute("select p,t,any_value(n),mode(c),count(*),sum(g),min(dt),max(dt),mode(pos),sum(cu::int) from a group by 1,2").fetchall():
    q=J[p];q['pj']+=pj;q['g']+=int(g or 0);q['cu']+=int(cu or 0);q['t'][t]=(pj,z);q['n']|={no(n),no(PN.get(p))};q['pos'][pos]+=pj;q['a']=min(q['a'] or a,a);q['z']=max(q['z'] or z,z);q['c'][c]+=pj
for q in J.values(): q['n'].discard('')
print('jugadores con partidos',len(J))
GEN=set('fc cf ca sc ac club de futbol football deportivo atletico cd sporting athletic united city real cs sv as ss us afc fk sk nk ec esporte clube futebol del la el los sport calcio sd ad cda cp'.split())
tk=lambda s:[w for w in no(s).split() if len(w)>1 and w not in GEN] or no(s).split()
APL=collections.defaultdict(list);FUL=collections.defaultdict(set)
for p,q in J.items():
    for n in q['n']:
        if len(n.split())>1 and len(n.split()[0])>1:FUL[n].add(p)
def eqclub(t):
    r=[]
    a=tk(t['n']);an=no(t['n'])
    for x in TP.get(C.get(t['p']),[]):
        b=tk(TN[x]);bn=no(TN[x])
        s=3 if an==bn else 2 if set(a)==set(b) else 1.5 if set(a)<=set(b) or set(b)<=set(a) else 0
        if s: r.append((s,sum(TC[x].values()),x))
    r.sort(reverse=True);return {r[0][2]} if r else set()
def casa(w,n):  # w: nombre del juego, n: nombre de la base (puede venir como inicial y apellido)
    s=n.split()
    if len(s)<2 or len(w)<2: return 3 if w==s else 0
    if w==s: return 5
    ini=s[0][0]==w[0][0] and (len(s[0])==1 or len(w[0])==1 or s[0]==w[0])
    if not ini: return 0
    ap=set(s[1:]);W=set(w[1:]);
    if ap==W: return 4
    if ap<=W or W<=ap: return 3
    return 0
L2={'G':'P','D':'D','M':'M','F':'A'};st=collections.defaultdict(lambda:[0,0,0,0]);out={};sinclub=collections.Counter()
BT=collections.defaultdict(set)
for p,q in J.items():
    for t,(pj,z) in q['t'].items(): BT[t].add(p)
for f in ['sudamerica','europa','norteamerica','asia','africa']:
    for t in json.load(open(f'/home/claude/pq26/{f}.json'))['equipos']:
        ids=eqclub(t);s=st[t['p']]
        if t.get('pl') and not ids and t['p'] in C: sinclub[t['p']]+=1
        for j in t.get('pl') or []:
            s[0]+=1;s[1]+=not j[7];w=no(j[0]).split();b=[]
            if not w: continue
            for x in ids:
                for p in BT[x]:
                    q=J[p];v=max((casa(w,n) for n in q['n']),default=0)
                    if v and q['t'][x][1].year>=2024 and q['a'].year-j[4]>=15: b.append((v+(1 if L2.get(q['pos'].most_common(1)[0][0])==j[2] else -.6),p))
            m=None;b.sort(reverse=True)
            if b and (len(b)<2 or b[0][0]-b[1][0]>=1): m=b[0][1];s[3]+=1
            elif not b:
                c=[p for p in FUL.get(' '.join(w),()) if J[p]['a'].year-j[4]>=16 and j[4]>=J[p]['z'].year-41 and L2.get(J[p]['pos'].most_common(1)[0][0])==j[2] and (J[p]['c'].get(C.get(t['p']))or J[p]['c'].get(C.get(j[3])) )]
                if len(w)>1 and len(c)==1 and J[c[0]]['z'].year>=2023: m=c[0]
            if not m: continue
            q=J[m]
            if q['pj']>45*max(1,2026-j[4]-15): continue
            out[f"{t['id']}|{j[0]}|{j[4]}"]=[q['pj'],q['g'],q['z'].year,round(q['cu']/q['pj'],2)];s[2]+=not j[7]
json.dump(out,open('/home/claude/fd/cruce3.json','w'))
print('clubes sin pareja',dict(sinclub))
for k,v in sorted(st.items(),key=lambda x:-x[1][2])[:40]: print(k,'en cero',v[1],'recupera',v[2],end=' | ')
print('\nTOTAL recupera',sum(v[2] for v in st.values()),'de',sum(v[1] for v in st.values()))
for k in out:
    if k.startswith('t9|') or k.startswith('t8|'): print(k,out[k],end='; ')
