import re,json,subprocess,time,os
def baja(u):
    for _ in range(3):
        r=subprocess.run(['curl','-s','--compressed','-L','-m','40',u],capture_output=True)
        m=re.search(r'__NEXT_DATA__"[^>]*>(.*?)</script>',r.stdout.decode('utf8','ignore'),re.S)
        if m: return json.loads(m[1])['props']['pageProps']
        time.sleep(3)
d=baja('https://www.fotmob.com/leagues/161');TP={}
for v in d['appFallback'].values() if 'appFallback' in d else []:
    if isinstance(v,dict): TP.update(v.get('TournamentPrefixes') or {})
ids={int(x) for x in TP}|{int(l.split()[0]) for l in open('lu.txt')};print(len(TP),len(ids))
O={}
for i in sorted(ids):
    f=f'lg/{i}.json'
    if not os.path.exists(f):
        p=baja(f'https://www.fotmob.com/leagues/{i}');time.sleep(.35)
        if not p or not p.get('details'): json.dump(None,open(f,'w'));continue
        T={};
        def w(o):
            if isinstance(o,dict):
                if 'pageUrl' in o and '/teams/' in str(o['pageUrl']) and o.get('id'): T[str(o['id'])]=o.get('name')
                for v in o.values(): w(v)
            elif isinstance(o,list):
                for v in o: w(v)
        w(p.get('table'));q=p.get('overview') or {}
        for m in((p.get('fixtures') or q.get('matches') or {}).get('allMatches') or []):
            for s in('home','away'):
                if m.get(s) and m[s].get('id'): T.setdefault(str(m[s]['id']),m[s].get('name'))
        e=p['details'];json.dump(dict(id=i,n=e.get('name'),p=e.get('country'),g=e.get('gender'),s=e.get('selectedSeason'),t=T),open(f,'w'))
    e=json.load(open(f))
    if e and e['g']!='female': O[i]=e
json.dump(O,open('ligas.json','w'));print(len(O))
