A=leer(MU+'INT-AF.json');ot={}
MAPA={r[0]:r[1] for v in A['participantes'].values() for r in v}
NP={'ANG':'Angola','MTN':'Mauritania','TAN':'Tanzania','CMR':'Camerún','SDN':'Sudán','GUI':'Guinea','TOG':'Togo','LBY':'Libia','ZAM':'Zambia','MOZ':'Mozambique','MLI':'Malí'}
for c in A['otros']: p=MAPA[c['n']];P.PA[p]=NP[p];ot[c['n']]=P.alta(c,p)
usa={}
for cid,nom in(('caf_champions','Champions de África'),('caf_confed','Copa Confederación de África')):
    ini=[];cu={};fuera=0
    for n,p in A['participantes'][cid]:
        k=P.cual(p,n) or ot.get(n)
        if not k: P.av.append(f'{cid}: no encuentro {n} ({p})');continue
        ini.append(k)
        if p in P.A: cu[p]=cu.get(p,0)+1
        else: fuera+=1
    fu=[]
    if cid=='caf_champions': m=max(cu,key=lambda p:cu[p]);fu.append(cc(cid,m.lower()+'1'));cu[m]-=1
    for p,n in cu.items():
        l=p.lower()
        if cid=='caf_confed' and n: fu.append(cc('copa-'+l,l+'1'));n-=1
        a=usa.get(p,0)
        if n: fu.append(f(l+'1',a+1,a+n));usa[p]=a+n
    fu.append(dict(lista=list(ot.values()),cuantos=fuera,sino='mar1'))
    P.copa(cid,nom,'INT',fu,tit=cid,formato='todos',campeon='fin',sin=['caf_champions'] if cid=='caf_confed' else [],**({'inicio':ini} if len(ini)==16 else {}),
      etapas=[ET('gr','Fase de grupos',vueltas=2,zonas=4),LL('fin','Cuartos a la final',[x('gr',1,2)],iv=True,finalIV=True)])
P.copa('caf_supercopa','Supercopa de África','INT',[dict(copa='caf_champions',desde=1,hasta=1),dict(copa='caf_confed',desde=1,hasta=1)],tit='caf_supercopa',cuando='despues',orden='lista')
for k in('caf_champions','caf_confed','caf_supercopa'): P.internacional(k,k,A['campeones'][k])
