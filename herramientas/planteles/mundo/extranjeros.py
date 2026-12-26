import json,re,unicodedata
from collections import Counter,defaultdict
s=open('/home/claude/mundo-inventado/base_index_0226.html').read()
N=dict(x.split(' ',1) for x in re.search(r"const NACION=Object.fromEntries\('(.*?)'\.split",s).group(1).split(','))
lim=lambda x:unicodedata.normalize('NFD',x.lower()).encode('ascii','ignore').decode()
R={lim(v):k for k,v in N.items()}
AL=dict(zip('NGR AR PRY CHL SYR PLE SER INA CHE DNK NLD DZA GIN GMB GBS TTO TGO CUR SAF MRT MTQ PSE RDC DRC COG HND NIC ESA ROM SPA SLO JAP SUD SWI LAT LIT IND'.split(),'NGA ARG PAR CHI SYR PLE SRB IDN SUI DEN NED ALG GUI GAM GNB TRI TOG CUW RSA MTN FRA PLE COD COD CGO HON NCA SLV ROU ESP SVN JPN SDN SUI LVA LTU IND'.split()))
EN=dict(brazil='BRA',alemania='GER',spain='ESP',england='ENG',morocco='MAR',egypt='EGY',japan='JPN',italy='ITA',greece='GRE',croatia='CRO',romania='ROU',scotland='SCO',belgium='BEL',algeria='ALG',cameroon='CMR',netherlands='NED',peru='PER',panama='PAN',chequia='CZE',catar='QAT',mali='MLI',bosnia='BIH',macedonia='MKD',philippines='PHI',malaysia='MAS',thailand='THA',syria='SYR',palestine='PLE',slovenia='SVN',mexico='MEX',**{"cote d'ivoire":'CIV','new zealand':'NZL','south korea':'KOR','cape verde':'CPV','rd del congo':'COD','republica del congo':'CGO','china taipei':'TPE','guinea-bissau':'GNB','espana':'ESP','rusia':'RUS','rwanda':'RWA'})
def cod(x):
    if not x:return None
    if x in N and x!='SYR':return x
    if x in AL:return AL[x]
    return R.get(lim(x)) or EN.get(lim(x)) or (x if x=='SYR' else None)
P='/home/claude/pq/';F=[json.load(open(P+f+'.json')) for f in('sudamerica','europa','norteamerica','asia','africa')]
bad=Counter();out={}
for d in F:
    T={t['id']:t for t in d['equipos']};en=set()
    G=[(c['id'],c['p'],c['teams']) for c in d['competiciones'] if c['type']=='liga']
    for g in G:en|=set(g[2])
    rest=defaultdict(list)
    for t in d['equipos']:
        if t['id'] not in en:rest[t['p']].append(t['id'])
    G+=[(p.lower()+'0',p,l) for p,l in rest.items()]
    for i,p,l in G:
        C=Counter();n=0
        for t in l:
            for j in T.get(t,{}).get('pl',[]):
                k=cod(j[3])
                if not k:bad[j[3]]+=1;continue
                C[k]+=1;n+=1
        if n<20:out[i]=(None,{});continue
        ex=n-C[p];del C[p];out[i]=(round(100*ex/n),dict(C.most_common(9)))




# ---- a texto: cuántos extranjeros (algo menos que en la realidad y nunca más de 45 de cada cien) y los países de donde más vienen
ESC,TOPE=.7,45
have={p for l in open('/home/claude/mundo-inventado/jugadores.txt').read().strip().split('\n') for p in l.split('>')[0].split('=')[0].split(',')}|set('BRA ESP ENG GER FRA ITA NED TUR GRE DEN NOR SWE POL CZE SRB CRO ROU UKR JPN UZB GHA'.split())
FIJO=dict(l.split(':') for l in """GIB:40 ESP12 ENG8 ARG4 POR3
BLZ:14 HON5 GUA4 MEX2 JAM2 COL1
HAI:3 DOM3 JAM1
SUR:5 CUW2 HAI2 BRA1
TRI:5 JAM4 COL1
BHR:18 BRA5 NGA4 TUN3 SYR3 JOR2
TKM:2 UZB1 GEO1
SYR:4 LBN2 IRQ1 NGA1
BHU:9 IND3 BRA2 GHA1 JPN1
MYA:10 BRA3 NGA3 CIV2 JPN1
BRU:15 MAS5 BRA3 NGA2 JPN1
FIJ:7 SOL3 VAN2 NZL2
PNG:7 SOL5 FIJ2 VAN1
SOL:5 VAN3 FIJ2
VAN:7 SOL4 FIJ2 NCL1
TAH:8 FRA5 NCL2 VAN1
NCL:8 VAN4 FRA3 TAH1
ASA:9 SAM6 NZL1 TGA1
SAM:9 ASA3 NZL4 FIJ2
TGA:9 NZL4 SAM2 FIJ2
COK:12 NZL8 TAH2
MTN:14 SEN6 MLI5 CIV2
CMR:3 GAB2 CHA1 NGA1
MLI:4 CIV2 BFA2 GUI1
MEX2:10 COL10 ARG5 URU3 BRA3 ECU3""".split('\n'))
L={}
for i,(a,b) in out.items():
    p,q=i[:3].upper(),i[3:]
    if p in FIJO or a is None:continue
    b={k:v for k,v in b.items() if k in have}
    L.setdefault(p,{})[q]=f"{max(3,min(TOPE,round(a*ESC)))}"+''.join(f'{k}{v}' for k,v in list(b.items())[:8])
for p,x in FIJO.items():
    if len(p)==3:n,r=x.split(' ',1);n and L.setdefault(p,{}).update({'0':n+''.join(k for k in r.split() if k[:3] in have)})
t='\n'.join(p+'>'+'>'.join(x.get(q) for q in(('1','2') if '1' in x else ('0',)) if x.get(q)) for p,x in L.items())
open('/home/claude/mundo-inventado/extranjeros.txt','w').write(t+'\n');print(len(t),len(L));print(t[:900])
