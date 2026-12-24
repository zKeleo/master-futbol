import glob
exec(open('/home/claude/fd/fot/pl.py').read())
P={}
for f in ['sudamerica','europa','norteamerica','asia','africa']:
    for t in json.load(open(f'/home/claude/pq/{f}.json'))['equipos']: P.setdefault(t['p'],[]).append(t['n'])
SI='112 8965 9213 268 8814 8971 273 9126 9091 274 9125 246 10046 199 10230 131 144 9334 339 516 118 113 8938 38 119 262 10443 40 264 267 270 9986 120 9137 121 252 136 122 253 46 85 239 519 48 47 108 87 140 8968 51 251 53 110 8970 439 54 146 208 522 135 8815 336 337 212 8983 9478 8982 523 9372 524 127 128 55 86 147 223 8974 9136 225 9080 9116 536 10721 529 228 226 530 8985 230 8976 57 111 533 59 203 8870 39 9039 197 196 185 61 9112 535 11030 189 9113 537 64 123 124 182 69 163 176 173 67 168 9066 8984 9498 544 165 71 538 11027 441 540 8972 130 9296 10282 9088 260 161 9122'.split()
ids={}
for i in SI:
    e=json.load(open(f'lg/{i}.json')) if os.path.exists(f'lg/{i}.json') else None
    if not e: print('falta',i);continue
    for k,n in e['t'].items(): ids[k]=n
# los clubes chicos que no salen en ninguna liga, por el nombre
import unicodedata
no=lambda s:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()).strip('-')
Q={}
for p in('ECU','PER','PAR','VEN','BOL','CIV','SEN','COD','NCA','JAM','PAN','JOR','ZAM','ANG','LBN','BHR','OMA','SGP','HKG','CMR','SUR','TRI','LBY','SYR','MLI','GUI','MTN','CAM','PHI','MYA','IND','NZL'):
    for n in P.get(p,[]): Q[no(n)]=n
for l in open('tu.txt'):
    i,s=l.split()
    if s in Q or re.sub(r'^(cd|cs|fc|club|deportivo|sc|ac)-|-(fc|sc|cf)$','',s) in {re.sub(r'^(cd|cs|fc|club|deportivo|sc|ac)-|-(fc|sc|cf)$','',q) for q in Q}: ids.setdefault(i,s)
print(len(ids),flush=True);v=0
for n,i in enumerate(ids):
    f=f'eq/{i}.json'
    if os.path.exists(f): continue
    r=plantel(i);json.dump(r,open(f,'w'),ensure_ascii=False);v+=not(r and r['pl']);time.sleep(.4)
    if n%100==0: print(n,'vacíos',v,flush=True)
print('listo',v)
