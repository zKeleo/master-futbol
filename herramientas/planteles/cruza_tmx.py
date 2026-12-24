# Transfermarkt por los pases 2020-2026 (Chile, Uruguay, Paraguay, Perú y las grandes): puesto principal
import csv,json,glob,re
src=open('/home/claude/fd/cruza_ea.py').read()
exec(src.split("d=duckdb.connect()")[0]);
B={}
def add(i,n,y,ap,na,cl,p):
    p=SUB.get(p)
    if p is None or not y: return
    e=B.get(i)
    if not e: e=B[i]=dict(n=set(),y=y,na=na,c=set(),p=[p],v=0)
    if ap: e.setdefault('ap',1)
    else: e['y']=y;e['ap']=0
    e['p']=[p];e['n'].add(n);e['c']|=set(cl)
R=lambda f:csv.DictReader(open(f,encoding='utf-8'))
for f in glob.glob('/home/claude/fd/eo/*/20*.csv'):
    for r in R(f):
        try: a=int(float(r['age']));s=int(r['season'])
        except ValueError: continue
        if s>=2019: add(r['player_id'],r['player_name'],s-a,1,c3(r['nationality']),[r['club'],r['dealing_club']],r['position'])
b='/home/claude/fd/gh/sat/data/processed/'
for u in['','uruguay/','paraguay/','peru/']:
    try:
        for r in json.load(open(b+u+'transfers_raw.json')):
            try: add(r['player_id'],r['player_name'],int(r['season'])-int(r['age_at_transfer']),1,c3(r['nationality']),[r['club_name'],r['counterpart_club_name']or''],r['position'])
            except(ValueError,TypeError): pass
    except FileNotFoundError: print('no',u)
    for r in R(b+u+'transfers_flat.csv'):
        if r['date_of_birth'][:4].isdigit(): add(r['player_id'],r['player_name'],int(r['date_of_birth'][:4]),0,c3(r['nationality']),[r['club_origen'],r['club_destino']],r['position'])
exec(src.split("exec(open('/home/claude/fd/cruza.py')")[0].split('import duckdb')[0]);
G={'P':{0},'D':{1,2,3,4},'M':{1,3,4,5,6,7,8},'A':{6,7,8,9}}
CM=set('club deportivo atletico sporting athletic united city football futbol real sport sports association'.split())
exec('def cruza'+src.split('def cruza')[1].split("cruza(B,'ea')")[0]);cruza(B,'tmx')
