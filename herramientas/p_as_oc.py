if D('NZL'):
    P.liga('nzl1','NZL','Liga Nacional de Nueva Zelanda',campeon='fin',etapas=[reg(1),LL('fin','Gran Final',[x('reg',1,2)])])
    s=[P.alta(c,c['p']) for c in OC.get('sin_paquete',[])]
    s.append(P.alta(dict(n='South Melbourne',lv=50,c1='#154aba',c2='#ffffff',completo='South Melbourne Football Club',apodo='Hellas',ciudad='Melbourne',estadio='Lakeside Stadium',fundado=1959,titulos=dict(liga=4,copa=3),escudo_url='https://upload.wikimedia.org/wikipedia/en/a/a6/South_Melbourne_FC_logo.svg'),'AUS'))
    pro=[P.cual('NZL','Auckland FC',True)]+s+[ot[k] for k in ot if k[1] in('Bula FC','PNG Hekari','Solomon Kings','Tahiti United','Vanuatu United')]
    if len(pro)!=8: P.av.append(f'ofc_pro {len(pro)}')
    P.copa('ofc_pro','Liga Profesional de Oceanía','INT',[dict(equipo=i) for i in pro],tit='ofc_pro',formato='todos',campeon='fin',
      etapas=[ET('reg','Fase de liga',vueltas=2),ET('lid','Grupo de líderes',vueltas=1,entran=[x('reg',1,4)]),ET('des','Grupo de desafío',vueltas=1,entran=[x('reg',5,8)]),LL('fin','Semifinales y final',[x('lid',1,3),x('des')])])
    ch=[ot[(p,n)] for n,p in OC['participantes']['ofc_champions'] if p!='NZL']
    P.copa('ofc_champions','Champions de Oceanía','INT',[f('nzl1',1,1)]+[dict(equipo=i) for i in ch],tit='ofc_champions',orden='lista',formato='todos',campeon='fin',
      etapas=[ET('pre','Grupo preliminar',vueltas=1,entran=[x('entrada',8,11)]),ET('gr','Fase de grupos',vueltas=1,zonas=2,entran=[x('entrada',1,7),x('pre')]),LL('fin','Semifinales y final',[x('gr',1,2)])])
    for k in('ofc_pro','ofc_champions'): P.internacional(k,k,OC['campeones'].get(k))
