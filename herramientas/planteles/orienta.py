import duckdb,json,collections
d=duckdb.connect()
for t in 'fixtures fixture_players fixture_lineups leagues'.split(): d.execute(f"create view {t} as select * from '/home/claude/fd/af/{t}.parquet'")
I=json.load(open('cruce3id.json'));R=json.load(open('cruce2.json'))
S={'Right-Back':1,'Left-Back':3,'Right Winger':7,'Left Winger':8}
K={}
for k,v in I.items():
    c=S.get(((R.get(k) or {}).get('sub') or '').split(' - ')[-1])
    if c: K[v[4]]=c
d.execute("create table k(p bigint,c int)");d.executemany("insert into k values(?,?)",list(K.items()))
q=d.execute("""with f as (select fixture_id,team_id,any_value(formation) fo from fixture_lineups where formation like '4-%' group by 1,2),
 s as (select fp.fixture_id fx,fp.team_id t,fp.player_id p,row_number() over(partition by fp.fixture_id,fp.team_id order by fp.id) k,count(*) over(partition by fp.fixture_id,fp.team_id) n from fixture_players fp where fp.is_starter)
 select l.country,l.name,year(x.date_utc),k.c,s.k,count(*) from s join f on f.fixture_id=s.fx and f.team_id=s.t join fixtures x on x.id=s.fx join leagues l on l.id=x.league_id join k on k.p=s.p where s.n=11 and s.k between 2 and 5 and k.c in(1,3) group by 1,2,3,4,5""").fetchall()
Z=collections.defaultdict(lambda:[0,0,0,0])
for co,l,y,c,k,n in q:
    for key in((co,l),('AÑO',y)):
        z=Z[key]
        if k==2: z[0 if c==1 else 1]+=n
        elif k==5: z[2 if c==3 else 3]+=n
for k,z in sorted(Z.items(),key=lambda x:str(x[0])): 
    if sum(z)>60: print(k,'derecha primero %.2f'%((z[0]+z[2])/sum(z)),sum(z),end=' | ')
