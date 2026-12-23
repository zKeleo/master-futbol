from paq import *
import paq
TK=('liga','segunda','copa','copaliga','champions','europaleague','conference','recopa_europa','supercopa_europa','intercontinental')
ALIAS={'Paris Saint-Germain':'PSG','Atlético Madrid':'Atlético de Madrid','Atletico Madrid':'Atlético de Madrid','Real Betis':'Betis','Union Saint-Gilloise':'Union SG','Red Bull Salzburg':'Red Bull Salzburgo','Sporting CP':'Sporting','Celta Vigo':'Celta de Vigo','Celta':'Celta de Vigo'}
MANO={('ENG','Leeds'):('#ffffff','#1d428a'),('ENG','Bolton'):('#ffffff','#1b2a5c'),('ENG','Queens Park'):('#ffffff','#1d5ba4'),('SCO','St Mirren'):('#ffffff','#111111'),('SVK','Slovan'):('#80bfff','#ffffff'),('AZE','Sabah'):('#000000','#f06aa8'),('BUL','Levski'):('#0000dd','#f5d000'),('NOR','Brann'):('#ff0000','#ffffff'),('GEO','Iberia'):('#ffffff','#ff0000'),('FRA','Clermont'):('#8c1c2e','#1f3f91'),('NED','Fortuna Sittard'):('#f7d117','#0f7a3d')}
CORR={('ENG','Liverpool'):('#c8102e','#ffffff'),('ENG','Everton'):('#003399','#ffffff'),('ENG','Birmingham City'):('#0000a8','#ffffff'),('ENG','Cardiff City'):('#0070b5','#ffffff'),('ENG','Portsmouth'):('#001489','#ffffff'),('SCO','Rangers'):('#1b458f','#ffffff'),('ENG','Norwich City'):('#fff200','#00a650')}
P=Paq('Europa',1001,TK,ALIAS,MANO,CORR)
if not P.reg: # los ids ya publicados no cambian nunca
    for t in json.load(open(OUT+'europa.json'))['equipos']: P.reg[f'{t["p"]}|{nn(t["n"])}']=t['id']
    P.sig=1369
PA={'ENG':'Inglaterra','ESP':'España','ITA':'Italia','GER':'Alemania','FRA':'Francia','POR':'Portugal','NED':'Países Bajos','BEL':'Bélgica','TUR':'Turquía','SCO':'Escocia','GRE':'Grecia','SUI':'Suiza','AUT':'Austria','DEN':'Dinamarca','NOR':'Noruega','SWE':'Suecia','POL':'Polonia','CZE':'Chequia','CRO':'Croacia','SRB':'Serbia','UKR':'Ucrania','ROU':'Rumania'}
VIEJOS={'BEL':['Beerschot','Lierse','Lokeren'],'AUT':['Wacker Innsbruck','FC Wacker Innsbruck']} # clubes desaparecidos: no son los que hoy se llaman igual
FIL={('ESP','Real Sociedad B'):'Real Sociedad',('ESP','Celta Fortuna'):'Celta de Vigo'}
for p,n in PA.items():
    d=leer(EUD+p+'.json') or leer(MU+p+'.json')
    if not d: P.av.append(f'falta {p}');continue
    for c in d['clubes']:
        if (p,c['n']) in FIL: c['filial_de']=FIL[(p,c['n'])]
    for k in d['campeones']:
        for r in d['campeones'][k]:
            if r[1] in VIEJOS.get(p,[]): r[1]+=' (antiguo)'
    P.pais(p,n,d,leer(MU+p+'2.json') if os.path.exists(EUD+p+'.json') else None)
A=P.A;INT=leer(EUD+'INT.json')
L1={'ENG':'Premier League','ESP':'Primera División','ITA':'Serie A','GER':'Bundesliga','FRA':'Ligue 1','POR':'Primeira Liga','NED':'Eredivisie','BEL':'Pro League','TUR':'Superliga de Turquía','SCO':'Premiership de Escocia','GRE':'Superliga de Grecia','SUI':'Superliga de Suiza','AUT':'Bundesliga de Austria','DEN':'Superliga de Dinamarca','NOR':'Eliteserien','SWE':'Allsvenskan','POL':'Ekstraklasa','CZE':'Primera Liga Checa','CRO':'Primera Liga de Croacia','SRB':'Superliga de Serbia','UKR':'Premier League de Ucrania','ROU':'Superliga de Rumania'}
L2={'ENG':'Championship','ESP':'Segunda División','ITA':'Serie B','GER':'2. Bundesliga','FRA':'Ligue 2','POR':'Liga Portugal 2','NED':'Eerste Divisie','BEL':'Challenger Pro League','TUR':'Primera Liga de Turquía','SCO':'Championship de Escocia','GRE':'Superliga 2 de Grecia','SUI':'Challenge League','AUT':'2. Liga de Austria','DEN':'Primera División de Dinamarca'}
SUBE={'ENG':(3,2),'ESP':(3,2),'ITA':(3,2),'GER':(2,2),'FRA':(2,2),'POR':(2,2),'NED':(2,2),'BEL':(2,1),'TUR':(3,2),'SCO':(1,1),'GRE':(2,2),'SUI':(1,1),'AUT':(1,1),'DEN':(2,2)}
SPL=[reg(),parte([[1,6],[7,12]],TC)]
FORM={'aut1':SPL,'den1':SPL,'den2':[reg(),parte([[1,6],[7,12]],['Por el ascenso','Por no descender'])],'sco1':[reg(3),parte([[1,6],[7,12]],['Los seis de arriba','Los seis de abajo'],1)],'sco2':[reg(4)],'sui2':[reg(4)],
 'sui1':[reg(3),parte([[1,6],[7,12]],TC,1)],'gre1':[reg(),parte([[1,4],[5,8],[9,14]],['Por el título','Por Europa','Por no descender'])],
 'cze1':[reg(),parte([[1,6],[7,10],[11,16]],['Por el título','Por Europa','Por no descender'],1)]}
exec(open('/home/claude/scripts/p_eu_form.py').read()) if os.path.exists('/home/claude/scripts/p_eu_form.py') else None
for p in A:
    l=p.lower();b=(p,2) in P.div
    for t in (1,2):
        if (p,t) not in P.div: continue
        k={}
        if f'{l}{t}' in FORM: k=dict(campeon='anual',descenso='anual',etapas=FORM[f'{l}{t}'])
        P.liga(f'{l}{t}',p,(L1 if t==1 else L2)[p],t,dict(a=l+'2',n=SUBE[p][0],up=SUBE[p][1]) if b and t==1 else None,**k)
# ---- copas de Europa ----
otros={}
for c in INT['otros']:
    p=c.get('p') or 'OTR'
    if p in A:
        if not P.cual(p,c['n']): P.av.append(f'{p}: {c["n"]} jugó Europa y no está en primera')
        continue
    P.PA.setdefault(p,c.get('pais') or p);otros[c['n']]=P.alta(c,p)
EU=[('champions','Champions League',8),('europaleague','Europa League',8),('conference','Conference League',6)];usa={}
for i,(cid,nom,pj) in enumerate(EU):
    ini=[];cuenta={};fuera=[]
    for n,p in INT['participantes'][cid]:
        k=P.cual(p,n) or otros.get(n)
        if not k: P.av.append(f'{cid}: no encuentro {n} ({p})');fuera.append(None);continue
        if k in ini: P.av.append(f'{cid}: repetido {n}');continue
        ini.append(k)
        if p in A: cuenta[p]=cuenta.get(p,0)+1
        else: fuera.append(k)
    print(cid,len(ini),cuenta,'otros',len(fuera));fu=[]
    if cid=='champions':
        for h,p in zip(('champions','europaleague'),sorted(cuenta,key=lambda p:-cuenta[p])[:2]): fu.append(cc(h,p.lower()+'1'));cuenta[p]-=1
    if cid=='europaleague': p=max(cuenta,key=lambda p:cuenta[p]);fu.append(cc('conference',p.lower()+'1'));cuenta[p]-=1
    for p in A:
        n=cuenta.get(p,0);l=p.lower()
        if not n: continue
        if cid=='europaleague': fu.append(cc('copa-'+l,l+'1'));n-=1
        if cid=='conference' and p=='ENG': fu.append(cc('copaliga-eng','eng1'));n-=1
        a=usa.get(p,0)
        if n: fu.append(f(l+'1',a+1,a+n));usa[p]=a+n
    pool=[t['id'] for t in P.T if t['p'] not in A]
    if fuera: fu.append(dict(lista=pool,cuantos=len(fuera),sino='sui1'))
    P.copa(cid,nom,'INT',fu,tit=cid,formato='todos',campeon='fin',sin=[e[0] for e in EU[:i]],**({'inicio':ini} if len(ini)==36 else {}),
      etapas=[ET('fl','Fase de liga',vueltas=1,partidos=pj),LL('rep','Repechaje',[x('fl',9,24)],rondas=1,iv=True,finalIV=True),LL('fin','Fase final',[x('fl',1,8),x('rep',1,8)],iv=True)])
P.copa('supercopa-europa','Supercopa de Europa','INT',[dict(copa='champions',desde=1,hasta=1),dict(copa='europaleague',desde=1,hasta=1)],tit='supercopa_europa',cuando='despues',orden='lista')
# ---- copas nacionales ----
CN={'ENG':'FA Cup','ESP':'Copa del Rey','ITA':'Coppa Italia','GER':'DFB-Pokal','FRA':'Copa de Francia','POR':'Taça de Portugal','NED':'KNVB Beker'}
SC={'ENG':'Community Shield','ESP':'Supercopa de España','ITA':'Supercoppa Italiana','GER':'Supercopa de Alemania','FRA':'Trofeo de Campeones','POR':'Supertaça','NED':'Johan Cruijff Schaal','BEL':'Supercopa de Bélgica','TUR':'Supercopa de Turquía','GRE':'Supercopa de Grecia'}
for p in A:
    l=p.lower();n1,n2=P.n(p),P.n(p,2);n=n1+n2;fu=[f(l+'1',1,n1)]+([f(l+'2',1,n2)] if n2 else [])
    k=dict(cruces='sorteo')
    if p in('ESP','ITA','POR','BEL','DEN'): k=semisIV(n)
    if p=='GRE':
        fu=[f('gre1',1,n1)];k=dict(campeon='fin',etapas=[ET('fl','Fase de liga',vueltas=1,partidos=4),LL('po','Playoff',[x('fl',5,12)],rondas=1),LL('cua','Cuartos de final',[x('fl',1,4),x('po',1,4)],rondas=1),LL('fin','Semifinales y final',[x('cua',1,4)],iv=True)])
    P.copa('copa-'+l,CN.get(p,'Copa de '+PA[p]),p,fu,tit='copa',**k)
    if p=='ENG': P.copa('copaliga-eng','Copa de la Liga',p,fu,tit='copaliga',**semisIV(n))
    if p=='SCO': P.copa('copaliga-sco','Copa de la Liga de Escocia',p,fu,tit='copaliga',cruces='sorteo')
    if p=='POR': P.copa('copaliga-por','Taça da Liga',p,[f('por1',1,6),f('por2',1,2)],tit='copaliga')
    if p in SC: P.copa('super-'+l,SC[p],p,[f(l+'1',1,2),cc('copa-'+l,l+'1',1,2)] if p in('ESP','TUR') else [f(l+'1',1,1),cc('copa-'+l,l+'1')],cuando='despues',orden='lista')
# ---- promociones ----
IV=dict(iv=True,finalIV=True);iv=dict(llavesIV=True,finalUnica=False);q=P.promo
q('ENG','Playoffs del Championship',[f('eng2',3,8)],campeon='fin',etapas=[LL('el','Eliminatorias',[x('entrada',3,6)],rondas=1),LL('fin','Semifinales y final',[x('entrada',1,2),x('el',1,2)],iv=True)])
q('ITA','Playoffs de la Serie B',[f('ita2',3,8)],campeon='fin',etapas=[LL('el','Eliminatorias',[x('entrada',3,6)],rondas=1),LL('fin','Semifinales y final',[x('entrada',1,2),x('el',1,2)],**IV)])
q('ESP','Playoffs de la Segunda División',[f('esp2',3,6)],**iv)
q('GER','Promoción de la Bundesliga',[f('ger1',3,3,abajo=True),f('ger2',3,3)],**iv)
q('FRA','Promoción de la Ligue 1',[f('fra1',3,3,abajo=True),f('fra2',3,5)],campeon='fin',etapas=[LL('a','4.º contra 5.º',[x('entrada',3,4)]),LL('b','Contra el 3.º',[x('entrada',2),x('a')]),LL('fin','Promoción',[x('entrada',1),x('b')],**IV)])
D2=lambda p:(p,2) in P.div
if D2('POR'): q('POR','Promoción de la Primeira Liga',[f('por1',3,3,abajo=True),f('por2',3,3)],**iv)
if D2('NED'): q('NED','Playoffs de ascenso a la Eredivisie',[f('ned1',3,3,abajo=True),f('ned2',3,8)],campeon='fin',etapas=[LL('a','Primera ronda',[x('entrada',4,7)],rondas=1,**IV),LL('b','Segunda ronda',[x('entrada',2,3),x('a',1,2)],rondas=1,**IV),LL('c','Semifinal',[x('b',1,2)],**IV),LL('fin','Final',[x('entrada',1),x('c')],**IV)])
if D2('BEL'): q('BEL','Playoffs de la Challenger Pro League',[f('bel2',2,5)],**iv)
if D2('TUR'): q('TUR','Playoffs de la Primera Liga',[f('tur2',3,7)],campeon='fin',etapas=[LL('a','Cuartos de final',[x('entrada',2,5)],rondas=1),LL('b','Semifinal',[x('a',1,2)],**IV),LL('fin','Final',[x('entrada',1),x('b')])])
if D2('SCO'): q('SCO','Playoffs de la Premiership',[f('sco1',2,2,abajo=True),f('sco2',2,4)],campeon='fin',etapas=[LL('a','3.º contra 4.º',[x('entrada',3,4)],**IV),LL('b','Contra el 2.º',[x('entrada',2),x('a')],**IV),LL('fin','Final',[x('entrada',1),x('b')],**IV)])
if D2('SUI'): q('SUI','Promoción de la Superliga',[f('sui1',2,2,abajo=True),f('sui2',2,2)],**iv)
# ---- campeones ----
for p,d in A.items():
    P.campeones(p,'liga',p.lower()+'1',d['campeones'].get('liga'));P.campeones(p,'copa','copa-'+p.lower(),d['campeones'].get('copa'))
    d2=leer(MU+p+'2.json')
    if d2 and d2['campeones'].get('segunda'): P.camp[p.lower()+'2']=P.lista(p,d2['campeones']['segunda'])
for k,cid in(('champions','champions'),('europaleague','europaleague'),('conference','conference'),('supercopa_europa','supercopa-europa'),('recopa_europa',None),('intercontinental',None)):
    P.internacional(k,cid,[r for r in INT['campeones'].get(k,[]) if k!='intercontinental' or r[0]<=2004])
P.mundiales()
if __name__=='__main__': P.guardar('europa','Las ligas de veintidós países de Europa, sus copas y la Champions, la Europa League y la Conference. Temporada 2026-27.',2027)
