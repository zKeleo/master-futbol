from paq import *
P=Paq('África',4001,('liga','segunda','copa','copaliga'))
N={'EGY':'Egipto','MAR':'Marruecos','ALG':'Argelia','TUN':'Túnez','RSA':'Sudáfrica','NGA':'Nigeria','GHA':'Ghana','CIV':'Costa de Marfil','SEN':'Senegal','COD':'RD del Congo'}
for p,n in N.items():
    d=leer(MU+p+'.json')
    if d: P.pais(p,n,d)
    else: P.av.append(f'falta {p}')
L=P.liga
L('egy1','EGY','Premier League de Egipto',campeon='anual',descenso='anual',etapas=[reg(1),parte([[1,6],[7,20]],TC,1)])
L('mar1','MAR','Botola Pro');L('alg1','ALG','Ligue 1 de Argelia');L('tun1','TUN','Ligue 1 de Túnez');L('rsa1','RSA','Premiership de Sudáfrica');L('nga1','NGA','NPFL de Nigeria');L('gha1','GHA','Premier League de Ghana');L('civ1','CIV','Ligue 1 de Costa de Marfil');L('sen1','SEN','Ligue 1 de Senegal')
g={}
for c in P.A['COD']['clubes']: g.setdefault(c['grupo'],[]).append(P.cual('COD',c['n'],True))
L('cod1','COD','Linafoot',campeon='fin',etapas=[ET('reg','Fase de grupos',vueltas=2,zonas=2,fijos=[g[k] for k in sorted(g)],nombres=sorted(g)),ET('fin','Fase final',vueltas=2,entran=[x('reg',1,4)],suma=False)])
COP={'EGY':'Copa de Egipto','MAR':'Copa del Trono','ALG':'Copa de Argelia','TUN':'Copa de Túnez','RSA':'Nedbank Cup','NGA':'Copa Federación de Nigeria','GHA':'Copa FA de Ghana','CIV':'Copa de Costa de Marfil','SEN':'Copa de Senegal','COD':'Copa del Congo'}
for p in P.A:
    l=p.lower();P.copa('copa-'+l,COP[p],p,[f(l+'1',1,P.n(p))],tit='copa',cruces='sorteo')
    if p in('EGY','RSA'): P.copa('copaliga-'+l,{'EGY':'Copa de la Liga de Egipto','RSA':'Carling Knockout'}[p],p,[f(l+'1',1,P.n(p))],tit='copaliga',cruces='sorteo')
    if p=='RSA': P.copa('mtn8','MTN 8',p,[f('rsa1',1,8)])
    if p in('EGY','ALG','TUN'): P.copa('super-'+l,'Supercopa de '+N[p],p,[f(l+'1',1,2),cc('copa-'+l,l+'1',1,2)] if p=='EGY' else [f(l+'1',1,1),cc('copa-'+l,l+'1')],cuando='despues',orden='lista')
exec(open('/home/claude/scripts/p_af_copas.py').read()) if os.path.exists(MU+'INT-AF.json') and os.path.exists('/home/claude/scripts/p_af_copas.py') else P.av.append('faltan copas CAF')
for p in P.A:
    l=p.lower();ca=P.A[p]['campeones'];P.campeones(p,'liga',l+'1',ca.get('liga'));P.campeones(p,'copa','copa-'+l,ca.get('copa'))
P.mundiales()
if __name__=='__main__': P.guardar('africa','Las ligas de Egipto, Marruecos, Argelia, Túnez, Sudáfrica, Nigeria, Ghana, Costa de Marfil, Senegal y RD del Congo, con la Champions y la Confederación de África. Temporada 2026-27.',2027)
