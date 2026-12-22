"""planteles.json (Wikipedia/Wikidata) + registro.json (Reep, CC0) + nivel de cada club -> jugadores con edad, nivel, techo y valor.
El valor es propio: sale del nivel y la edad. No usa valores de otros sitios."""
import json,sys,math,unicodedata,collections,hashlib,random
SRC=sys.argv[1];D='/home/claude/datos/'
b=lambda s:''.join(c for c in unicodedata.normalize('NFD',(s or '').lower()) if not unicodedata.combining(c)).replace('ø','o').replace('ı','i').replace('ł','l').strip()
P=json.load(open(SRC));R=json.load(open(D+'registro.json'));U={t['id']:t for t in json.load(open(D+'mundo-junto.json'))['equipos']}
ANIO=2027
# pesos.json lo escribe ajusta.py, que los busca comparando con cifras de prensa. retoques.json: a mano, cuánto sube o baja de nivel alguno que la fórmula no ve (una lesión larga, un pase recién hecho)
W=json.load(open(D+'pesos.json'));RET={b(k):v for k,v in json.load(open(D+'retoques.json')).items()}
GR=lambda q:'P' if 'keeper' in q else 'D' if ('back' in q or 'defen' in q and 'mid' not in q) else 'A' if ('forward' in q or 'wing' in q or 'strik' in q) else 'M' if 'mid' in q else None
EN={'URU':'Uruguay','ARG':'Argentina','BRA':'Brazil','PAR':'Paraguay','CHI':'Chile','COL':'Colombia','ECU':'Ecuador','PER':'Peru','BOL':'Bolivia','VEN':'Venezuela','ESP':'Spain','ITA':'Italy','GER':'Germany','FRA':'France','POR':'Portugal','NED':'Netherlands','BEL':'Belgium','TUR':'Turkey','GRE':'Greece','SUI':'Switzerland','AUT':'Austria','DEN':'Denmark','NOR':'Norway','SWE':'Sweden','POL':'Poland','CZE':'Czech','CRO':'Croatia','SRB':'Serbia','UKR':'Ukraine','ROU':'Romania','ROM':'Romania','MEX':'Mexico','USA':'United States','CAN':'Canada','CRC':'Costa Rica','GUA':'Guatemala','HON':'Honduras','PAN':'Panama','JAM':'Jamaica','KSA':'Saudi','JPN':'Japan','KOR':'South Korea','AUS':'Australia','NZL':'New Zealand','CHN':'China','QAT':'Qatar','UAE':'Emirates','IRN':'Iran','UZB':'Uzbekistan','THA':'Thailand','IND':'India','EGY':'Egypt','MAR':'Morocco','ALG':'Algeria','TUN':'Tunisia','RSA':'South Africa','NGA':'Nigeria','GHA':'Ghana','CIV':'Ivory','SEN':'Senegal','COD':'Congo','CMR':'Cameroon'}
def edad_reg(j):
    c=R.get(b(j['n']),[]);
    if ' ' not in j['n'].strip(): return None
    g=[v for v in c if not v[4] or not j.get('p') or GR(v[4]) in(None,j['p'])];n=EN.get(j.get('c') or '')
    if n: h=[v for v in g if n.lower() in v[3].lower() or (n in('England','Scotland','Wales') and 'Kingdom' in v[3])];g=h or [v for v in g if not v[3]]
    u={v[0]:v for v in g};return list(u.values())[0] if len(u)==1 else None
# el mismo nivel cuesta distinto según lo que mueve cada mercado: en Sudamérica menos, en las cinco ligas grandes más
SUD={'URU','ARG','PAR','CHI','COL','ECU','PER','BOL','VEN'};CINCO={'ENG','ESP','ITA','GER','FRA'}
def mercado(t):
    if t['p'] in SUD: return .45
    if t['p']=='BRA': return .7
    if t['p']=='ENG' and t['lv']>=62: return W['eng']
    if t['p'] in CINCO and t['lv']>=62: return 1
    return .8
def valor(lv,ed,m=1):
    pts=[(16,1.25),(21,W['a21']),(24,W['a24']),(27,W['a27']),(29,W['a29']),(31,W['a31']),(33,W['a33']),(36,.11),(42,.03)];e=max(16,min(42,ed));f=1
    for (a,x),(c,y) in zip(pts,pts[1:]):
        if a<=e<=c: f=x+(y-x)*(e-a)/(c-a);break
    # escala propia, ajustada a ojo con pases conocidos de cada nivel
    V=[(40,4e3),(50,3e4),(61,2.5e5),(68,1e6),(74,3.5e6),(79,1.2e7),(84,W['v84']*1e7),(90,W['v90']*1e7),(94,W['v94']*1e7),(97,W['v97']*1e7)];x=max(40,min(97,lv))
    for (a,p),(c,q) in zip(V,V[1:]):
        if a<=x<=c: return p*(q/p)**((x-a)/(c-a))*f*m
st=collections.Counter();out={}
# un jugador en dos planteles (pases a medio cargar, segundos equipos): queda donde dice su ficha y, si no se sabe, en el plantel más nuevo
don=collections.defaultdict(list)
for cid,c in P['clubes'].items():
    for j in c['j']:
        if j.get('f') and cid in U: don[(b(j['n']),j['f'])].append((cid,j))
saca=set()
for k,l in don.items():
    if len({x[0] for x in l})<2: continue
    def pt(x):
        cid,j=x;u=b((j.get('u') or [0,0,''])[2]);n=b(U[cid]['n']);return (bool(u) and (n in u or u.strip('→ ') in n),P['clubes'][cid].get('y') or 0,U[cid]['lv'])
    q=max(l,key=pt)[0];saca|={(cid,k) for cid,_ in l if cid!=q}
print('repetidos que se sacan',len(saca))
for cid,c in P['clubes'].items(): c['j']=[j for j in c['j'] if (cid,(b(j['n']),j.get('f'))) not in saca]
for cid,c in P['clubes'].items():
    if cid not in U or not c['j']: continue
    L=U[cid]['lv'];js=[]
    for j in c['j']:
        rg=random.Random(int(hashlib.md5((cid+j['n']).encode()).hexdigest()[:8],16));f=j.get('f');est=0
        if f and not 1983<=int(f.split('-')[0])<=2012: f=None
        if f: st['wiki']+=1
        else:
            r=edad_reg(j)
            if r and '1984'<=r[2][:4]<='2011': f='-'.join(str(int(x)) for x in r[2].split('-')) if r[2].count('-')==2 else r[2][:4]+'-7-1';st['registro']+=1;j['h']=j.get('h') or (int(float(r[5])) if r[5] else None)
            else:
                # sin dato en ningún lado: casi siempre es un juvenil o alguien poco conocido
                e=rg.choice([18,19,19,20,20,21,21,22,23,24] if (j.get('d') or 99)>25 else [20,21,22,23,24,25,26,27,28,30]);f=f'{ANIO-e}-7-1';est=1;st['estimada']+=1
        ed=ANIO-int(f.split('-')[0]);k=j.get('k') or [0,0];s=j.get('s') or [0,0];u=j.get('u') or [0,0,'']
        # señales, como hace la gente que valora jugadores: cuánto juega hoy, goles, selección, cuánto se lo busca y la edad
        base=3 if j.get('k') else 0
        y=u[3] if len(u)>3 and u[3] else ANIO-3;at=max(.5,min(6,ANIO-1-y+.5))      # años en este club: el que llegó hace medio año se mide en medio año
        base+=W['por']*min(1,u[0]/at/28)+W['ten']*min(1,u[0]/120)+W['car']*min(1,k[0]/240)
        base+=min(W['sel'],s[0]/W['sd'])+(1.5 if s[0]>0 else 0)+(min(1.5,(j.get('sj') or 0)/12) if ed<=23 else 0)
        if j.get('p')=='A': base+=W['ga']*(min(4.5,12*u[1]/max(45,u[0]))*.6+min(4.5,12*k[1]/max(60,k[0]))*.4)
        if (j.get('p') or 'M')=='M': base+=W['gm']*min(2.5,9*k[1]/max(60,k[0]))+W['mm']
        if j.get('p')=='D': base+=W['dd']
        if ed<=23: base+=min(W['jov'],k[0]/35)             # jugar mucho siendo joven es señal de que es bueno
        if y>=ANIO-1 and k[0]>=60: base+=W['nue']
        d=j.get('d') or 99;base+=1.2 if d<=11 else .4 if d<=23 else -.4
        base-=max(0,ed-31)*W['ed'];base-=max(0,20-ed)*.7;base+=rg.random()*.8
        js.append([base,j,ed,f,est,rg])
    # popularidad: contra la mediana del propio club, así pesa igual en Uruguay que en Inglaterra
    vs=sorted(math.log10(max(30,x[1]['v'])) for x in js if x[1].get('v'));md=vs[len(vs)//2] if vs else 0
    for x in js:
        if x[1].get('v'): x[0]+=max(-1.5,min(W['pmx'],(math.log10(max(30,x[1]['v']))-md)*W['pop']))
    js.sort(key=lambda x:-x[0]);n=len(js);fila=[]
    # el mejor once posible (1 arquero, 4, 3 y 3) promedia el nivel del club; cada uno se separa según sus señales
    cup={'P':1,'D':4,'M':3,'A':3};once=[]
    for x in js:
        p=x[1].get('p') or 'M'
        if cup[p]>0: cup[p]-=1;once.append(x)
    for x in js:
        if len(once)>=11: break
        if x not in once: once.append(x)
    me=sum(x[0] for x in once)/len(once);ss=(sum((x[0]-me)**2 for x in once)/len(once))**.5 or 1;K=min(W['K'],3.2/ss)
    def lev(x):
        o=(x[0]-me)*K;o=o if o>-3 else -3+(o+3)*.75;return max(-13,min(W['top'],o))
    aj=sum(lev(x) for x in once)/len(once)
    for ba,j,ed,f,est,rg in js:
        lv=round(max(30,min(96,L+lev((ba,))-aj+(RET.get(b(j['n']),0) if L>=70 else 0))))
        pr=max(0,min(1,.35+(lv-L)/14+(.25 if j.get('sj') or (j.get('s') or [0])[0] else 0)))   # el pibe que ya se destaca tiene más techo
        techo=min(97,lv+round(max(0,26-ed)*(.35+.85*pr)*rg.uniform(.75,1.15))) if ed<26 else lv
        fila.append({'n':j['n'],'d':j.get('d'),'p':j.get('p') or 'M','c':j.get('c'),'f':f,'lv':lv,'t':techo,'v':round(valor(lv+(techo-lv)*.4,ed,mercado(U[cid]))),**({'k':j['k']} if j.get('k') else {}),**({'h':j['h']} if j.get('h') else {}),**({'e':1} if est else {})})
    out[cid]=fila
json.dump(out,open(D+'jugadores.json','w'),ensure_ascii=False,separators=(',',':'))
print('clubes',len(out),'jugadores',sum(map(len,out.values())),dict(st))
def m(cid): 
    print(U[cid]['n'],U[cid]['lv'],'vale US$ %.1f M'%(sum(x['v'] for x in out[cid])/1e6))
    for x in out[cid][:9]: print('  ',x['d'],x['n'],x['p'],ANIO-int(x['f'][:4]),x['lv'],x['t'],'%.2f M'%(x['v']/1e6))
for a in sys.argv[2:]:
    n,p=a.split('/');
    for t in U.values():
        if t['n']==n and t['p']==p and t['id'] in out: m(t['id'])
