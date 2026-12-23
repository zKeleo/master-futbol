from paq import *
P=Paq('Norteamérica',2001,('liga','segunda','copa','copaliga'))
N={'MEX':'México','USA':'Estados Unidos','CAN':'Canadá','CRC':'Costa Rica','GUA':'Guatemala','HON':'Honduras','SLV':'El Salvador','PAN':'Panamá','NCA':'Nicaragua','JAM':'Jamaica'}
for p,n in N.items():
    d=leer(MU+p+'.json')
    if d: P.pais(p,n,d)
INT=leer(MU+'INT-NA.json') or {}
def zonas(p,dv,orden):
    g={}
    for c in P.A[p]['clubes']:
        if (c.get('division') or 1)==dv: g.setdefault(c.get('grupo'),[]).append(P.cual(p,c['n'],True))
    ks=[k for o in orden for k in g if k and nn(k).startswith(nn(o))];assert len(ks)==len(orden),(p,dv,g.keys());return [g[k] for k in ks]
L=P.liga
L('mex1','MEX','Liga MX',**dos('Apertura','Clausura',8));L('mex2','MEX','Liga de Expansión',2,**dos('Apertura','Clausura',8))
CO=['Conferencia Este','Conferencia Oeste']
L('usa1','USA','MLS',campeon='fin',etapas=[ET('reg','Temporada regular',vueltas=2,zonas=2,extra=6,fijos=zonas('USA',1,['Este','Oeste']),nombres=CO),LL('wc','Octavo contra noveno',[x('reg',8,9)],rondas=1,cruces='zona'),
  LL('r1','Primera ronda',[x('reg',1,7),x('wc',1,2)],rondas=1,mejor=3,mejorF=3,cruces='zona'),LL('fin','Semifinales de conferencia y MLS Cup',[x('r1',1,8)],cruces='zona')])
L('usa2','USA','USL Championship',2,campeon='fin',etapas=[ET('reg','Temporada regular',vueltas=2,zonas=2,extra=5,fijos=zonas('USA',2,['Este','Oeste']),nombres=CO),LL('fin','Playoffs',[x('reg',1,8)],cruces='zona')])
L('can1','CAN','Canadian Premier League',campeon='fin',etapas=[reg(4),LL('fin','Playoffs',[x('reg',1,4)],iv=True)])
L('crc1','CRC','Primera División de Costa Rica',**dos('Apertura','Clausura',4,2))
L('gua1','GUA','Liga Nacional de Guatemala',**dos('Apertura','Clausura',6,2,previa=(3,6,True)))
hz=dict(zonas=2,extra=6)
try: hz.update(fijos=zonas('HON',1,['Norte','Centro']),nombres=['Zona Norte','Zona Centro-Oriente'])
except AssertionError as e: P.av.append(f'HON zonas {e}')
L('hon1','HON','Liga Nacional de Honduras',**dos('Apertura','Clausura',6,2,previa=(3,6,True),**hz))
L('slv1','SLV','Primera División de El Salvador',**dos('Apertura','Clausura',6,2,finalIV=False,previa=(3,6,True)))
L('nca1','NCA','Liga Primera de Nicaragua',**dos('Apertura','Clausura',6,2,previa=(3,6,False)))
L('pan1','PAN','Liga Panameña',**dos('Apertura','Clausura',4,2))
L('jam1','JAM','Premier League de Jamaica',campeon='fin',etapas=[reg(3),LL('cua','Cuartos de final',[x('reg',3,6)],rondas=1,iv=True,finalIV=True),LL('fin','Semifinales y final',[x('reg',1,2),x('cua',1,2)],iv=True,tercero=True)])
for p,n in(('CRC','Torneo de Copa de Costa Rica'),('GUA','Copa de Guatemala'),('SLV','Copa El Salvador'),('NCA','Copa de Nicaragua'),('JAM','Copa de Jamaica')): P.copa('copa-'+p.lower(),n,p,[f(p.lower()+'1',1,P.n(p))],tit='copa',cruces='sorteo')
exec(open('/home/claude/scripts/p_na_copas.py').read()) if os.path.exists('/home/claude/scripts/p_na_copas.py') else None
for p in P.A:
    l=p.lower();P.campeones(p,'liga',l+'1',P.A[p]['campeones'].get('liga'))
    if P.A[p]['campeones'].get('copa'): P.campeones(p,'copa','copa-'+l,P.A[p]['campeones']['copa'])
P.mundiales()
P.guardar('norteamerica','Las ligas de México, Estados Unidos, Canadá, Centroamérica y Jamaica, con sus liguillas y playoffs, y las copas de la Concacaf. Temporada 2026-27.',2027)
