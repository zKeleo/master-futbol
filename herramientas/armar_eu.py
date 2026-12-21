import json,re,os,unicodedata,sys
sys.path.insert(0,'/home/claude/scripts')
from formatos import T as ET,LL,x
D='/home/claude/datos/eu/'
PA={'ENG':'Inglaterra','ESP':'España','ITA':'Italia','GER':'Alemania','FRA':'Francia','POR':'Portugal','NED':'Países Bajos','BEL':'Bélgica','TUR':'Turquía','SCO':'Escocia','GRE':'Grecia','SUI':'Suiza','AUT':'Austria','DEN':'Dinamarca'}
nn=lambda s:re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFD',s.replace('ø','o').replace('Ø','O').replace('ı','i').replace('ß','ss').replace('æ','ae')).encode('ascii','ignore').decode().lower()).strip()
A={p:json.load(open(D+p+'.json')) for p in PA if os.path.exists(D+p+'.json')}
INT=json.load(open(D+'INT.json')) if os.path.exists(D+'INT.json') else {}
av=[];TT=[];NOM={};links={}
hx=lambda v:v.lower() if isinstance(v,str) and re.fullmatch(r'#[0-9a-fA-F]{6}',v) else None
TK=('liga','segunda','copa','copaliga','champions','europaleague','conference','recopa_europa','supercopa_europa','intercontinental')
CORR={('ENG','Liverpool'):('#c8102e','#ffffff'),('ENG','Everton'):('#003399','#ffffff'),('ENG','Birmingham City'):('#0000a8','#ffffff'),('ENG','Cardiff City'):('#0070b5','#ffffff'),('ENG','Portsmouth'):('#001489','#ffffff'),('SCO','Rangers'):('#1b458f','#ffffff'),('ENG','Norwich City'):('#fff200','#00a650')}
MANO={('ENG','Leeds'):('#ffffff','#1d428a'),('ENG','Bolton'):('#ffffff','#1b2a5c'),('ENG','Queens Park'):('#ffffff','#1d5ba4'),('SCO','St Mirren'):('#ffffff','#111111'),('SVK','Slovan'):('#80bfff','#ffffff'),('AZE','Sabah'):('#000000','#f06aa8'),('BUL','Levski'):('#0000dd','#f5d000'),('NOR','Brann'):('#ff0000','#ffffff'),('GEO','Iberia'):('#ffffff','#ff0000'),('FRA','Clermont'):('#8c1c2e','#1f3f91'),('NED','Fortuna Sittard'):('#f7d117','#0f7a3d')}
def info(c):
    i={}
    for a,b in [('completo','completo'),('apodo','apodo'),('ciudad','ciudad'),('estadio','estadio'),('capacidad','cap'),('fundado','fund'),('goleador','gol')]:
        v=c.get(a)
        if v in(None,'',[],0): continue
        if b in('cap','fund'):
            v=int(v)
            if b=='fund' and not 1850<=v<=2026: av.append(f'fundado raro {c["n"]} {v}');continue
        if b=='gol': continue   # el dato es de una temporada en curso, no el goleador histórico
        i[b]=v
    i['tit']={k:int(n) for k,n in (c.get('titulos') or {}).items() if k in TK and n}
    return i
sig=1001
def alta(c,p):
    global sig
    cid=f't{sig}';sig+=1
    c1,c2=hx(c.get('c1')),hx(c.get('c2'))
    if (p,c['n']) in CORR: c1,c2=CORR[(p,c['n'])]
    if not c1 or not c2:
        m=next((v for (q,n),v in MANO.items() if q==p and nn(n) in nn(c['n'])),None)
        if m: c1,c2=m
        else: av.append(f'{p} sin color {c["n"]}')
    t=dict(id=cid,n=c['n'].strip(),p=p,lv=max(1,min(99,int(c.get('lv') or 60))),c1=c1,c2=c2,info=info(c));TT.append(t)
    if (p,nn(c['n'])) in NOM: av.append(f'{p} repetido {c["n"]}')
    NOM[(p,nn(c['n']))]=cid
    if c.get('escudo_url'): links[cid]=c['escudo_url'].split('?')[0]
    else: av.append(f'{p} sin escudo {c["n"]}')
    return cid
ALIAS={'Paris Saint-Germain':'PSG','Atlético Madrid':'Atlético de Madrid','Atletico Madrid':'Atlético de Madrid','Real Betis':'Betis','Union Saint-Gilloise':'Union SG','Red Bull Salzburg':'Red Bull Salzburgo','Sporting CP':'Sporting','Celta Vigo':'Celta de Vigo','Celta':'Celta de Vigo'}
def cual(p,s,exacto=False):
    k=NOM.get((p,nn(s))) or NOM.get((p,nn(ALIAS.get(s,s))))
    if k or exacto: return k
    m=[i for (q,n),i in NOM.items() if q==p and (n.startswith(nn(s)+' ') or nn(s).startswith(n+' '))]
    return m[0] if len(m)==1 else None
div={}
for p,d in A.items():
    for c in sorted(d['clubes'],key=lambda c:-int(c.get('lv') or 0)): div.setdefault((p,c['division']),[]).append(alta(c,p))
G={t['id']:t for t in TT}
for a,b in (('Real Sociedad B','Real Sociedad'),('Celta Fortuna','Celta')):
    k,q=cual('ESP',a),NOM.get(('ESP',nn(b))) or cual('ESP',b)
    if k and q and k!=q: G[k]['filial']=q
    else: av.append(f'filial {a} {k} {q}')
L1={'ENG':'Premier League','ESP':'Primera División','ITA':'Serie A','GER':'Bundesliga','FRA':'Ligue 1','POR':'Primeira Liga','NED':'Eredivisie','BEL':'Pro League','TUR':'Superliga de Turquía','SCO':'Premiership de Escocia','GRE':'Superliga de Grecia','SUI':'Superliga de Suiza','AUT':'Bundesliga de Austria','DEN':'Superliga de Dinamarca'}
L2={'ENG':'Championship','ESP':'Segunda División','ITA':'Serie B','GER':'2. Bundesliga','FRA':'Ligue 2'}
SUBE={'ENG':(3,2),'ESP':(3,2),'ITA':(3,2),'GER':(2,2),'FRA':(2,2)}
reg=lambda v=2:ET('reg','Fase regular',vueltas=v)
def parte(gr,noms,v=2): return ET('fin','Fase final',vueltas=v,puestos=gr,nombres=noms)
TC=['Por el título','Por no descender']
FORM={'aut1':[reg(),parte([[1,6],[7,12]],TC)],'den1':[reg(),parte([[1,6],[7,12]],TC)],
 'sco1':[reg(3),parte([[1,6],[7,12]],['Los seis de arriba','Los seis de abajo'],1)],
 'sui1':[reg(3),parte([[1,6],[7,12]],['Por el título','Por no descender'],1)],
 'gre1':[reg(),parte([[1,4],[5,8],[9,14]],['Por el título','Por Europa','Por no descender'])]}
comps=[]
for p in PA:
    if p not in A: continue
    l=p.lower();a,b=div[(p,1)],div.get((p,2),[])
    c=dict(id=l+'1',type='liga',name=L1[p],p=p,tier=1,formato='iv',baja=dict(a=l+'2',n=SUBE[p][0],up=SUBE[p][1]) if b else None,teams=a)
    if l+'1' in FORM: c.update(campeon='anual',descenso='anual',etapas=FORM[l+'1'])
    comps.append(c)
    if b: comps.append(dict(id=l+'2',type='liga',name=L2[p],p=p,tier=2,formato='iv',baja=None,teams=b))
C0=dict(type='copa',grupos=8,pasan=2,gruposIV=False,llavesIV=False,finalUnica=True,cruces='posicion',orden='puesto',efecto=None)
f=lambda l,a,b,**k:dict(liga=l,desde=a,hasta=b,**k)
cc=lambda c,sino,a=1,b=1:dict(copa=c,desde=a,hasta=b,sino=sino)
N=lambda p:(len(div[(p,1)]),len([k for k in div.get((p,2),[]) if 'filial' not in G[k]]))
def ron(n):
    r=0
    while 1<<r<n:r+=1
    return r
def semisIV(n): # sorteo a partido único hasta que quedan cuatro; semifinales a ida y vuelta y final única
    return dict(campeon='fin',etapas=[LL('pre','Primeras rondas',[x('entrada',1,n)],rondas=ron(n)-2,cruces='sorteo'),LL('fin','Semifinales y final',[x('pre',1,4)],iv=True,cruces='sorteo')])
# ---- copas de Europa ----
PIN=INT.get('participantes') or {}
otros={}
for c in INT.get('otros',[]):
    p=c.get('p') or 'OTR'
    if p in A: av.append(f'otro de país con liga: {c["n"]}');continue
    PA.setdefault(p,c.get('pais') or p); otros[c['n']]=alta(c,p)
# los clubes de un país con liga que juegan Europa desde una división que no está en el paquete
SUELTOS=[dict(n='Torreense',p='POR',lv=63,c1='#aa0000',c2='#003b6f',completo='Sport Clube União Torreense',apodo='Azul-grenás',ciudad='Torres Vedras',estadio='Manuel Marques',capacidad=2431,fundado=1917,titulos=dict(copa=1),escudo_url='https://upload.wikimedia.org/wikipedia/en/d/dc/S.C.U._Torreense_logo.svg')]
for c in SUELTOS: alta(c,c['p'])
G={t['id']:t for t in TT}
EU=[('champions','Champions League',8),('europaleague','Europa League',8),('conference','Conference League',6)]
usa={}
for i,(cid,nom,pj) in enumerate(EU):
    ps=PIN.get(cid) or []
    if not ps: av.append(f'falta participantes {cid}');continue
    ini=[];cuenta={};fuera=[]
    for n,p in ps:
        k=cual(p,n) or otros.get(n)
        if not k: av.append(f'{cid}: no encuentro {n} ({p})');continue
        if k in ini: av.append(f'{cid}: repetido {n}');continue
        ini.append(k)
        if p in A: cuenta[p]=cuenta.get(p,0)+1
        else: fuera.append(k)
    print(cid,len(ini),cuenta,'otros',len(fuera))
    fu=[]
    if cid=='champions':
        for h,p in zip(('champions','europaleague'),sorted(cuenta,key=lambda p:-cuenta[p])[:2]): fu.append(cc(h,p.lower()+'1'));cuenta[p]-=1
    if cid=='europaleague': p=max(cuenta,key=lambda p:cuenta[p]);fu.append(cc('conference',p.lower()+'1'));cuenta[p]-=1
    for p in A:
        n=cuenta.get(p,0);l=p.lower()
        if not n: continue
        if cid=='europaleague' and n: fu.append(cc('copa-'+l,l+'1'));n-=1
        if cid=='conference' and p=='ENG' and n: fu.append(cc('copaliga-eng','eng1'));n-=1
        a=usa.get(p,0)
        if n: fu.append(f(l+'1',a+1,a+n));usa[p]=a+n
    pool=[k for t in TT for k in [t['id']] if t['p'] not in A]
    if fuera: fu.append(dict(lista=pool,cuantos=len(fuera),sino='sui1'))
    rep=[x('fl',9,24)]
    comps.append(dict(C0,id=cid,tit=cid,name=nom,p='INT',cuando='durante',formato='todos',campeon='fin',sin=[e[0] for e in EU[:i]],inicio=ini,fuentes=fu,
      etapas=[ET('fl','Fase de liga',vueltas=1,partidos=pj),LL('rep','Repechaje',rep,rondas=1,iv=True,finalIV=True),LL('fin','Fase final',[x('fl',1,8),x('rep',1,8)],iv=True)]))
if PIN: comps.append(dict(C0,id='supercopa-europa',tit='supercopa_europa',name='Supercopa de Europa',p='INT',cuando='despues',formato='eliminacion',orden='lista',fuentes=[dict(copa='champions',desde=1,hasta=1),dict(copa='europaleague',desde=1,hasta=1)]))
# ---- copas nacionales ----
CN={'ENG':'FA Cup','ESP':'Copa del Rey','ITA':'Coppa Italia','GER':'DFB-Pokal','FRA':'Copa de Francia','POR':'Taça de Portugal','NED':'KNVB Beker','BEL':'Copa de Bélgica','TUR':'Copa de Turquía','SCO':'Copa de Escocia','GRE':'Copa de Grecia','SUI':'Copa de Suiza','AUT':'Copa de Austria','DEN':'Copa de Dinamarca'}
SC={'ENG':'Community Shield','ESP':'Supercopa de España','ITA':'Supercoppa Italiana','GER':'Supercopa de Alemania','FRA':'Trofeo de Campeones','POR':'Supertaça','NED':'Johan Cruijff Schaal','BEL':'Supercopa de Bélgica','TUR':'Supercopa de Turquía','GRE':'Supercopa de Grecia'}
IDA={'ESP','ITA','POR','BEL','DEN'}
for p in PA:
    if p not in A: continue
    l=p.lower();n1,n2=N(p);n=n1+n2
    fu=[f(l+'1',1,n1)]+([f(l+'2',1,n2)] if n2 else [])
    c=dict(C0,id='copa-'+l,tit='copa',name=CN[p],p=p,cuando='durante',formato='eliminacion',cruces='sorteo',fuentes=fu)
    if p in IDA: c.update(semisIV(n))
    if p=='GRE': c.update(campeon='fin',etapas=[ET('fl','Fase de liga',vueltas=1,partidos=4),LL('po','Playoff',[x('fl',5,12)],rondas=1),LL('cua','Cuartos de final',[x('fl',1,4),x('po',1,4)],rondas=1),LL('fin','Semifinales y final',[x('cua',1,4)],iv=True)])
    comps.append(c)
    if p=='ENG': comps.append(dict(C0,id='copaliga-eng',tit='copaliga',name='Copa de la Liga',p=p,cuando='durante',formato='eliminacion',fuentes=fu,**semisIV(n)))
    if p=='SCO': comps.append(dict(C0,id='copaliga-sco',tit='copaliga',name='Copa de la Liga de Escocia',p=p,cuando='durante',formato='eliminacion',cruces='sorteo',fuentes=fu) | {})
    if p=='POR': comps.append(dict(C0,id='copaliga-por',tit='copaliga',name='Taça da Liga',p=p,cuando='durante',formato='eliminacion',fuentes=[f('por1',1,8)]))
    if p in SC:
        fs=[f(l+'1',1,2),cc('copa-'+l,l+'1',1,2)] if p in('ESP','TUR') else [f(l+'1',1,1),cc('copa-'+l,l+'1')]
        comps.append(dict(C0,id='super-'+l,name=SC[p],p=p,cuando='despues',formato='eliminacion',orden='lista',fuentes=fs))
P=lambda p,nom,fu,**k:comps.append(dict(C0,**{**dict(id='promo-'+p.lower(),name=nom,p=p,cuando='despues',formato='eliminacion',efecto=dict(arriba=p.lower()+'1',abajo=p.lower()+'2',plazas=1),fuentes=fu),**k}) if False else {**C0,'id':'promo-'+p.lower(),'name':nom,'p':p,'cuando':'despues','formato':'eliminacion','orden':'lista','efecto':dict(arriba=p.lower()+'1',abajo=p.lower()+'2',plazas=1),'fuentes':fu,**k})
if 'ENG' in A: P('ENG','Playoffs del Championship',[f('eng2',3,8)],campeon='fin',etapas=[LL('el','Eliminatorias',[x('entrada',3,6)],rondas=1),LL('fin','Semifinales y final',[x('entrada',1,2),x('el',1,2)],iv=True)])
if 'ITA' in A: P('ITA','Playoffs de la Serie B',[f('ita2',3,8)],campeon='fin',etapas=[LL('el','Eliminatorias',[x('entrada',3,6)],rondas=1),LL('fin','Semifinales y final',[x('entrada',1,2),x('el',1,2)],iv=True,finalIV=True)])
if 'ESP' in A: P('ESP','Playoffs de la Segunda División',[f('esp2',3,6)],llavesIV=True,finalUnica=False)
if 'GER' in A: P('GER','Promoción de la Bundesliga',[f('ger1',3,3,abajo=True),f('ger2',3,3)],llavesIV=True,finalUnica=False)
if 'FRA' in A: P('FRA','Promoción de la Ligue 1',[f('fra1',3,3,abajo=True),f('fra2',3,5)],campeon='fin',etapas=[LL('a','4.º contra 5.º',[x('entrada',3,4)]),LL('b','Contra el 3.º',[x('entrada',2),x('a')]),LL('fin','Promoción',[x('entrada',1),x('b')],iv=True,finalIV=True)])
# ---- campeones y clásicos ----
camp={}
def lista(p,xs):
    o=[]
    for r in xs or []:
        k=cual(r[2] if len(r)>2 and r[2] else p,r[1],True) if (p or len(r)>2) else None
        if not k and not p:
            m=[t['id'] for t in TT if nn(t['n']) in (nn(r[1]),nn(ALIAS.get(r[1],r[1])))];k=m[0] if len(m)==1 else None
        o.append([int(r[0]),k or r[1]])
    return sorted(o,key=lambda r:r[0])
clas=[]
for p,d in A.items():
    for k,cid in (('liga',p.lower()+'1'),('copa','copa-'+p.lower())):
        if d.get('campeones',{}).get(k): camp[cid]=lista(p,d['campeones'][k])
    ul=camp.get(p.lower()+'1',[])
    for t in TT:
        if t['p']==p:
            for k,cid in(('liga',p.lower()+'1'),('copa','copa-'+p.lower())):
                n=sum(1 for y,i in camp.get(cid,[]) if i==t['id']);m=t['info']['tit'].get(k,0)
                if n!=m: av.append(f'{p} {t["n"]} {k}: ficha {m}, lista {n}')
    for a,b,n in d.get('clasicos',[]):
        i,j=cual(p,a),cual(p,b)
        if i and j and i!=j: clas.append([i,j,n])
        else: av.append(f'{p} clásico afuera: {a}-{b}')
for k,cid in(('champions','champions'),('europaleague','europaleague'),('conference','conference'),('supercopa_europa','supercopa-europa'),('recopa_europa',None),('intercontinental',None)):
    l=lista(None,[r for r in (INT.get('campeones') or {}).get(k,[]) if k!='intercontinental' or r[0]<=2004])
    if not l: av.append(f'INT sin {k}');continue
    if cid: camp[cid]=l
    for t in TT:
        n=sum(1 for y,i in l if i==t['id']);m=t['info']['tit'].get(k,0)
        if n!=m: av.append(f'{t["n"]} {k}: ficha {m}, lista {n}');t['info']['tit'].pop(k,None);t['info']['tit'].update({k:n} if n else {})
    s=[r for r in l if r[1] not in G]
    if s: av.append(f'{k}: afuera {s}')
esc=D+'escudos.json'
if os.path.exists(esc):
    e=json.load(open(esc))
    for t in TT:
        if t['id'] in e: t['escudo']=e[t['id']]
pk=dict(formato='master-futbol-pack',version=1,nombre='Europa',autor='Master Fútbol',descripcion='Las ligas de catorce países de Europa, sus copas y la Champions, la Europa League y la Conference. Temporada 2026-27.',anio=2027,paises=PA,equipos=TT,competiciones=comps,clasicos=clas,campeones=camp)
json.dump(pk,open('/home/claude/datos/europa.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({'paquete':'Europa','equipos':[dict(id=t['id'],n=t['n'],p=t['p'],escudo=links.get(t['id'])) for t in TT]},open('/home/claude/datos/europa-links.json','w'),ensure_ascii=False,indent=0)
print(len(TT),'clubes',len(comps),'comps',len(links),'links','sin paises',[p for p in L1 if p not in A]);print(*av,sep='\n')
