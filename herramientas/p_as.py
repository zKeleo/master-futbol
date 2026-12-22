from paq import *
P=Paq('Asia y Oceanía',3001,('liga','segunda','copa','copaliga'))
N={'KSA':'Arabia Saudita','JPN':'Japón','KOR':'Corea del Sur','AUS':'Australia','CHN':'China','QAT':'Qatar','UAE':'Emiratos Árabes','IRN':'Irán','UZB':'Uzbekistán','THA':'Tailandia','IND':'India','NZL':'Nueva Zelanda'}
for p,n in N.items():
    d=leer(MU+p+'.json')
    if d: P.pais(p,n,d)
    else: P.av.append(f'falta {p}')
L=P.liga;D=lambda p:p in P.A
L('ksa1','KSA','Liga de Arabia Saudita',baja=dict(a='ksa2',n=3,up=2));L('ksa2','KSA','Segunda de Arabia Saudita',2)
P.promo('KSA','Playoffs de la Segunda saudita',[f('ksa2',3,6)])
L('jpn1','JPN','J1 League',baja=dict(a='jpn2',n=3,up=2));L('jpn2','JPN','J2 League',2);P.promo('JPN','Playoffs de la J2',[f('jpn2',3,6)])
L('kor1','KOR','K League 1',baja=dict(a='kor2',n=1,up=1),campeon='anual',descenso='anual',etapas=[reg(3),parte([[1,6],[7,12]],['Final A','Final B'],1)]);L('kor2','KOR','K League 2',2)
P.promo('KOR','Playoffs de la K League',[f('kor1',2,2,abajo=True),f('kor2',2,6)],campeon='fin',etapas=[LL('a','Playoffs',[x('entrada',3,6)]),LL('b','Contra el 2.º',[x('entrada',2),x('a')]),LL('fin','Promoción',[x('entrada',1),x('b')],iv=True,finalIV=True)])
L('aus1','AUS','A-League',campeon='fin',etapas=[reg(2),ET('reg2','Últimas fechas',vueltas=1,partidos=4),LL('eli','Eliminatorias',[x('anual',3,6)],rondas=1),LL('fin','Semifinales y Gran Final',[x('anual',1,2),x('eli',1,2)],iv=True)])
L('chn1','CHN','Superliga China');L('qat1','QAT','Liga de Qatar');L('uae1','UAE','Liga de Emiratos');L('irn1','IRN','Liga de Irán')
exec(open('/home/claude/scripts/p_as_form.py').read()) if os.path.exists('/home/claude/scripts/p_as_form.py') else None
COP={'KSA':'Copa del Rey saudita','JPN':'Copa del Emperador','KOR':'Copa de Corea','AUS':'Copa de Australia','CHN':'Copa de China','QAT':'Copa del Emir','UAE':'Copa Presidente','IRN':'Copa Hazfi','UZB':'Copa de Uzbekistán','THA':'Copa de Tailandia','IND':'Copa de la India','NZL':'Copa Chatham'}
for p in P.A:
    l=p.lower();fu=[f(l+'1',1,P.n(p))]+([f(l+'2',1,P.n(p,2))] if (p,2) in P.div else [])
    P.copa('copa-'+l,COP[p],p,fu,tit='copa',cruces='sorteo')
    if p=='JPN': P.copa('copaliga-jpn','Copa de la J. League',p,fu,tit='copaliga',**semisIV(P.n(p)+P.n(p,2)))
A=leer(MU+'INT-AS.json');OC=leer(MU+'INT-OC.json') or {}
ot={}
for d in(A,OC):
    for c in d.get('otros',[]): P.PA.setdefault(c['p'],c.get('pais') or c['p']);ot[(c['p'],c['n'])]=P.alta(c,c['p'])
de=lambda *ps:[i for(p,n),i in ot.items() if p in ps]
li=lambda n,*ps,**k:dict(lista=de(*ps),cuantos=n,**k)
def ini(d,k,n):
    o=[]
    for r in d.get('participantes',{}).get(k,[]):
        c=P.cual(r[1],r[0]) or ot.get((r[1],r[0]))
        if not c: P.av.append(f'{k}: no encuentro {r}')
        elif c not in o: o.append(c)
    return dict(inicio=o) if len(o)==n else P.av.append(f'{k}: {len(o)} de {n}') or {}
OE=['KSA','UAE','QAT','IRN','UZB','IND','IRQ','JOR','BHR','OMA','KUW','TKM','LBN','TJK','SYR','BAN','BHU'];ES=['JPN','KOR','THA','CHN','AUS','NZL','MAS','VIE','IDN','SGP','HKG','CAM','PHI','MYA','TPE','BRU']
if D('UZB') and D('THA') and D('IND'):
    P.copa('afc_elite','Champions de Asia','INT',[f('ksa1',1,4),cc('afc_elite','ksa1'),f('uae1',1,3),f('qat1',1,3),f('irn1',1,2),f('uzb1',1,2),li(1,'IRQ'),f('jpn1',1,5),f('kor1',1,3),f('tha1',1,3),f('chn1',1,2),f('aus1',1,1),li(1,'MAS'),li(1,'VIE')],tit='afc_elite',formato='todos',campeon='fin',**ini(A,'afc_elite',32),
      etapas=[ET('fl','Fase de liga',vueltas=1,partidos=8,zonas=2,fijos=[OE,ES],nombres=['Región Oeste','Región Este']),LL('oct','Octavos de final',[x('fl',1,8)],rondas=1,iv=True,finalIV=True,cruces='zona'),LL('fin','Fase final',[x('oct',1,8)])])
    P.copa('afc_two','Champions de Asia 2','INT',[cc('copa-ksa','ksa1'),cc('copa-uae','uae1'),f('uae1',4,4),f('qat1',4,4),f('irn1',3,3),f('uzb1',3,3),f('ind1',1,1),li(1,'IRQ'),li(2,'JOR'),li(2,'BHR'),li(2,'OMA'),li(1,'KUW'),li(1,'TKM'),
        cc('copa-kor','kor1'),f('kor1',4,4),cc('copa-aus','aus1'),f('aus1',2,2),f('tha1',4,4),cc('copa-jpn','jpn1'),f('chn1',3,3),li(1,'MAS'),li(1,'VIE'),li(1,'IDN'),li(2,'SGP'),li(2,'HKG'),li(2,'CAM')],tit='afc_two',formato='todos',campeon='fin',sin=['afc_elite'],**ini(A,'afc_two',32),
      etapas=[ET('gr','Fase de grupos',vueltas=2,zonas=8,regiones=[dict(p=OE,z=4),dict(p=ES,z=4)]),LL('fin','Octavos a la final',[x('gr',1,2)],iv=True,cruces='zona')])
    P.copa('afc_challenge','Challenge League de Asia','INT',[f('ind1',2,2),li(11,*OE,sino='uzb1'),li(8,*ES,sino='tha1')],tit='afc_challenge',formato='todos',campeon='fin',sin=['afc_elite','afc_two'],
      etapas=[ET('gr','Fase de grupos',vueltas=1,zonas=5,regiones=[dict(p=OE,z=3),dict(p=ES,z=2)]),LL('fin','Cuartos a la final',[x('gr',1),x('gr',2,mejores=3) if False else dict(e='gr',desde=2,hasta=2,mejores=3)],iv=True)])
    for k in('afc_elite','afc_two','afc_challenge'): P.internacional(k,k,A['campeones'].get(k))
exec(open('/home/claude/scripts/p_as_oc.py').read()) if os.path.exists('/home/claude/scripts/p_as_oc.py') else None
for p in P.A:
    l=p.lower();ca=P.A[p]['campeones'];P.campeones(p,'liga',l+'1',ca.get('liga'));P.campeones(p,'copa','copa-'+l,ca.get('copa'))
P.mundiales()
if __name__=='__main__': P.guardar('asia','Arabia Saudita, Japón, Corea, Australia, China, Qatar, Emiratos, Irán, Uzbekistán, Tailandia, India y Nueva Zelanda, con las copas de Asia y de Oceanía. Temporada 2026-27.',2027)
