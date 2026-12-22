PI=INT.get('participantes',{})
P.PA.update({'BLZ':'Belice','DOM':'República Dominicana','HAI':'Haití','SUR':'Surinam','TRI':'Trinidad y Tobago'})
ot={c['n']:P.alta(c,c['p']) for c in INT.get('otros',[])}
def ini(k,orden=None):
    o=[]
    for n,p in PI[k]:
        c=P.cual(p,n) or (P.cual('USA',n) if p=='CAN' else None) or ot.get(n)
        if not c: P.av.append(f'{k}: no encuentro {n} ({p})');return None
        o.append(c)
    if orden: o=sorted(o,key=lambda c:next((i for i,(p,n) in enumerate(orden) if P.cual(p,n)==c),99))
    return o
car=[c for n,c in ot.items() if n!='Verdes']
u16=dict(campeon='fin')
P.copa('concachampions','Copa de Campeones de la Concacaf','INT',[cc('leaguescup','usa1'),cc('centroamericana','crc1'),cc('caribe','jam1'),f('usa1',1,1),f('mex1',1,1),cc('leaguescup','mex1',2,3),cc('centroamericana','crc1',2,6),cc('caribe','jam1',2,3),f('mex1',2,8),f('usa1',2,4),cc('copa-can','can1'),f('can1',1,2)],
  tit='concachampions',orden='lista',campeon='fin',inicio=ini('concachampions',[('MEX','Toluca'),('CRC','Alajuelense'),('JAM','Mount Pleasant'),('CAN','Vancouver Whitecaps'),('MEX','Cruz Azul')]),
  etapas=[LL('pr','Primera ronda',[x('entrada',6,27)],parejas=True,iv=True,finalIV=True,golVis=True),LL('fin','Octavos a la final',[x('entrada',1,5),x('pr',1,11)],iv=True,golVis=True)])
P.copa('leaguescup','Leagues Cup','INT',[f('mex1',1,18),f('usa1',1,18)],tit='leaguescup',formato='todos',campeon='fin',inicio=ini('leaguescup'),
  etapas=[ET('fl','Fase uno',vueltas=1,zonas=2,extra=3,soloExtra=True,fijos=[['MEX'],['USA','CAN']],nombres=['Liga MX','MLS']),LL('fin','Fase final',[x('fl',1,4)],tercero=True)])
P.copa('centroamericana','Copa Centroamericana','INT',[f('crc1',1,4),f('gua1',1,4),f('slv1',1,3),f('hon1',1,3),f('pan1',1,3),f('nca1',1,2),dict(equipo=ot['Verdes'])],tit='centroamericana',formato='todos',campeon='fin',inicio=ini('centroamericana'),
  etapas=[ET('gr','Fase de grupos',vueltas=1,zonas=4),LL('fin','Fase final',[x('gr',1,2)],iv=True,finalIV=True)])
P.copa('caribe','Copa del Caribe','INT',[f('jam1',1,3),dict(lista=car,cuantos=len(car),sino='jam1')],tit='caribe',formato='todos',campeon='fin',inicio=ini('caribe'),
  etapas=[ET('gr','Fase de grupos',vueltas=1,zonas=2),LL('fin','Fase final',[x('gr',1,2)],tercero=True)])
P.copa('campeonescup','Campeones Cup','INT',[f('usa1',1,1),f('mex1',1,1)],tit='campeonescup',orden='lista',inicio=ini('campeonescup'))
P.copa('copa-usa','US Open Cup','USA',[f('usa1',1,16),f('usa2',1,25)],tit='copa',cruces='sorteo')
mls=[dict(equipo=t['id']) for t in P.T if t['p']=='CAN' and t['id'] in P.div[('USA',1)]]
P.copa('copa-can','Canadian Championship','CAN',mls+[f('can1',1,8)],tit='copa',**semisIV(8+len(mls)))
P.copa('super-mex','Campeón de Campeones','MEX',[f('mex1',1,2)],cuando='despues',orden='lista')
for k in('concachampions','leaguescup','centroamericana','caribe','campeonescup'): P.internacional(k,k,INT['campeones'][k])
