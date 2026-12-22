if D('THA'): L('tha1','THA','Liga de Tailandia')
if D('UZB'): L('uzb1','UZB','Superliga de Uzbekistán')
if D('IND'): 
    L('ind1','IND','Superliga India');P.copa('isl-cup','ISL Cup','IND',[f('ind1',1,6)],cuando='despues',orden='lista',campeon='fin',etapas=[LL('el','Eliminatorias',[x('entrada',3,6)],rondas=1),LL('fin','Semifinales y final',[x('entrada',1,2),x('el',1,2)],iv=True)])
