# cruza los jugadores del juego con EA FC (15 a 27) y con Football Manager (2020 a 2023): todos los puestos de cada uno
import duckdb,json,collections,csv,pickle,sys
exec(open('/home/claude/fd/lugar_pu.py').read().split("if __name__")[0]);exec(open('/home/claude/fd/cruza.py').read().split('PR={}')[0])
M={'GK':0,'RB':1,'RWB':1,'CB':2,'LB':3,'LWB':3,'CDM':4,'CM':5,'CAM':6,'CF':6,'RW':7,'RM':7,'LW':8,'LM':8,'ST':9}
pos=lambda s:list(dict.fromkeys(M[x.strip()] for x in (s or '').split(',') if x.strip() in M))
C3={'china pr':'CHN','korea republic':'KOR','united states':'USA','ivory coast':'CIV','cote d ivoire':'CIV','republic of ireland':'IRL','ireland':'IRL','holland':'NED','netherlands':'NED','england':'ENG','germany':'GER','switzerland':'SUI','croatia':'CRO','greece':'GRE','portugal':'POR','denmark':'DEN','saudi arabia':'KSA','paraguay':'PAR','uruguay':'URU','chile':'CHI','iran':'IRN','ir iran':'IRN','japan':'JPN','spain':'ESP','south africa':'RSA','costa rica':'CRC','el salvador':'SLV','new zealand':'NZL','nigeria':'NGA','niger':'NIG','algeria':'ALG','serbia':'SRB','slovenia':'SVN','slovakia':'SVK','austria':'AUT','australia':'AUS','romania':'ROU','poland':'POL','scotland':'SCO','sweden':'SWE','turkey':'TUR','turkiye':'TUR','ukraine':'UKR','morocco':'MAR','mexico':'MEX','mali':'MLI','montenegro':'MNE','iceland':'ISL','israel':'ISR','iraq':'IRQ','guinea':'GUI','guinea bissau':'GNB','gambia':'GAM','congo dr':'COD','dr congo':'COD','congo':'CGO','cape verde islands':'CPV','cape verde':'CPV','cabo verde':'CPV','zambia':'ZAM','zimbabwe':'ZIM','united arab emirates':'UAE','burkina faso':'BFA','equatorial guinea':'EQG','trinidad and tobago':'TRI','northern ireland':'NIR','czech republic':'CZE','czechia':'CZE','bosnia and herzegovina':'BIH','north macedonia':'MKD','lithuania':'LTU','latvia':'LVA','estonia':'EST','luxembourg':'LUX','kosovo':'KVX','angola':'ANG','togo':'TOG','benin':'BEN','haiti':'HAI','honduras':'HON','suriname':'SUR','curacao':'CUW','philippines':'PHI','bulgaria':'BUL','libya':'LBY','lebanon':'LBN','mauritania':'MTN','indonesia':'IDN','malaysia':'MAS','vietnam':'VIE'}
c3=lambda s:C3.get(no(s)) or no(s)[:3].upper()
d=duckdb.connect();B={}
for i,s,l,p,b,n,c,v in d.execute("select player_id,short_name,long_name,player_positions,year(dob::date),nationality_name,club_name,fifa_version::int from 'so/leg.parquet' order by fifa_version::int,fifa_update::int").fetchall():
    i=int(i);e=B.setdefault(i,dict(n=set(),c=set()));e['n']|={s,l};e['c'].add(c or '');e.update(y=b,na=c3(n or ''),p=pos(p),v=v)
def suma(i,ns,y,na,c,p,v):
    if not p: return
    e=B.get(i)
    if e: e['p']=p;e['v']=v;e['n']|=set(ns);e['c'].add(c or '')
    else: B[i]=dict(n=set(ns),y=y,na=na,c={c or ''},p=p,v=v)
for l,p,a,i in d.execute("""select Player,Position,Age,"Player ID" from read_csv_auto('so/s24.csv',ignore_errors=true)""").fetchall():
    try: suma(int(i),[l],2024-int(float(a)),'','',pos(p),25);B[int(i)].setdefault('ap',0 if len(B[int(i)]['n'])>1 else 1)
    except(ValueError,TypeError,KeyError): pass
R_=lambda f:csv.DictReader(open('/home/claude/fd/kg/'+f,encoding='utf-8-sig'))
for r in R_('fifa-player-data-from-sofifa-2025-06-03/player-data-full-2025-june.csv'): suma(int(r['player_id']),[r['full_name'],r['name'].strip(' -')],int(r['dob'][:4]),c3(r['country_name']) if r['country_name'] else '',r['club_name'],pos(r['positions']),25)
for r in R_('fc-26-fifa-26-player-data/FC26_20250921.csv'): suma(int(r['player_id']),[r['short_name'],r['long_name']],int(r['dob'][:4]),c3(r['nationality_name']),r['club_name'],pos(r['player_positions']),26)
for r in R_('ea-fc-27-player-ratings-and-detailed-in-game-stats/fc27_players_database.csv'):
    if any(x in no(r['league']) for x in('women','frauen','feminin','femminile','liga f','icons','vrouwen','arkema','zen')): continue
    try: i=int(r['eaId']);n0=len(B);suma(i,[r['player_name'],r['full_name']],2026-int(r['age']),c3(r['nation']),r['club'],pos(r['positions']),27)
    except ValueError: continue
    if len(B)>n0: B[i]['ap']=1
FM=pickle.load(open('/home/claude/fd/fm.pkl','rb'))
G={'P':{0},'D':{1,2,3,4},'M':{1,3,4,5,6,7,8},'A':{6,7,8,9}}
CM=set('club deportivo atletico sporting athletic united city football futbol real sport sports association'.split())
def cruza(B,nom):
    W=collections.defaultdict(list)
    for i,q in B.items():
        q['nn']=[no(n).split() for n in q['n'] if n];q['nn']=[n for n in q['nn'] if n];q['cc']={w for c in q['c'] for w in no(c).split() if len(w)>3 and w not in CM}
        for w in {w for n in q['nn'] for w in n if len(w)>2 or len(n)<3}: W[(w,q['y'])].append(i)
    out={};N0=collections.Counter()
    for f in ['sudamerica','europa','norteamerica','asia','africa']:
        for t in json.load(open(f'/home/claude/pq/{f}.json'))['equipos']:
            ct={x for x in no(t['n']).split() if len(x)>3 and x not in CM}
            for j in t.get('pl') or []:
                w=no(j[0]).split()
                if not w: continue
                sw=set(w);c={}
                for y,pen in((j[4],0),(j[4]-1,1),(j[4]+1,1)):
                    for x in(w[-1],w[0]):
                        for i in W.get((x,y),()): c[i]=min(pen,c.get(i,9))
                b=[]
                for i,pen in c.items():
                    q=B[i];s=0
                    for z in q['nn']:
                        if z==w: s=max(s,5 if len(w)>1 else 2.5)
                        elif len(w)>1 and sw<=set(z): s=max(s,4.7)
                        elif len(z)>1 and len(w)>1 and set(z)<=sw and len(z[0])>1: s=max(s,4.2)
                        elif len(w)>1 and len(z)>1 and set(z)==sw: s=max(s,4.5)
                        elif len(w)>1 and len(z)>1 and w[-1] in z[1:]:
                            if z[0]==w[0]: s=max(s,3.8)
                            elif (len(z[0])==1 or len(w[0])==1) and z[0][0]==w[0][0]: s=max(s,2.8)
                    if not s: continue
                    s-=pen*(1.5 if not q.get('ap') else .3)
                    if q['na'] and j[3]: s+=1.2 if q['na']==j[3] else -1.3
                    s+=.8 if set(q['p'])&G[j[2]] else -1.5
                    if (0 in q['p'])!=(j[2]=='P'): s-=3
                    if ct&q['cc']: s+=1.5
                    b.append((s,i))
                b.sort(reverse=True)
                if b and b[0][0]>=(4.7 if not B[b[0][1]].get('ap') else 5.3) and (len(b)<2 or b[0][0]-b[1][0]>=.7 or B[b[0][1]]['p'][0]==B[b[1][1]]['p'][0] and b[0][0]-b[1][0]>=.3):
                    q=B[b[0][1]];out[f"{t['id']}|{j[0]}|{j[4]}"]=[q['p'],q['v'],[x for x in q.get('bp',[]) if x in q['p']],round(b[0][0],1)]
    json.dump(out,open(f'/home/claude/fd/cruce_{nom}.json','w'));print(nom,'base',len(B),'encontrados',len(out))
    n=collections.Counter()
    for k,(p,v,bp,s) in out.items():
        t=tm(k)
        if t in(None,0): continue
        n['tot']+=1;n['igual']+=p[0]==t;n['cerca']+=X[p[0]][t]<=3;n['alguno']+=t in p;n['alguno cerca']+=min(X[a][t] for a in p)<=3
    print({k:(v,round(v/n['tot'],3)) for k,v in n.items()})
cruza(B,'ea');cruza(FM,'fm')
