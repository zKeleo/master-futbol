# en qué lugar de la cancha jugó cada uno: la formación del partido y el orden de los once (de derecha a izquierda, línea por línea) en la base de API-Football
import duckdb,json,collections,pickle
d=duckdb.connect()
for t in 'fixtures fixture_players fixture_lineups'.split(): d.execute(f"create view {t} as select * from '/home/claude/fd/af/{t}.parquet'")
Q=d.execute("""with f as (select fixture_id,team_id,any_value(formation) fo from fixture_lineups where formation is not null group by 1,2),
 s as (select fp.fixture_id fx,fp.team_id t,fp.player_id p,fp.position pos,row_number() over(partition by fp.fixture_id,fp.team_id order by fp.id) k,count(*) over(partition by fp.fixture_id,fp.team_id) n from fixture_players fp where fp.is_starter)
 select s.p,f.fo,s.k,year(x.date_utc),s.pos from s join f on f.fixture_id=s.fx and f.team_id=s.t join fixtures x on x.id=s.fx where s.n=11 and s.p is not null""").fetchall()
print(len(Q),'titularidades');H=collections.defaultdict(collections.Counter)
for p,f,k,y,pos in Q: H[p][(f,k,y)]+=1
pickle.dump(dict(H),open('/home/claude/fd/lugares.pkl','wb'));print(len(H),'jugadores')
