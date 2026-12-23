def T(id,n,**k): return dict(id=id,n=n,tipo='todos',**k)
def LL(id,n,entran,**k): return dict(id=id,n=n,tipo='llave',entran=entran,**k)
def x(e,a=1,b=None): return dict(e=e,desde=a,hasta=b or a)
FORM={
'uru1':dict(campeon='final',descenso='promedio',promTemp=2,etapas=[T('ap','Apertura',vueltas=1),
  T('int','Intermedio',vueltas=1,zonas=2,reparto='orden',entran=[x('ap',1,16)]),LL('intf','Final del Intermedio',[x('int')]),
  T('cl','Clausura',vueltas=1),LL('semi','Semifinal',[x('ap'),x('cl')]),LL('final','Final',[x('semi'),x('anual')],finalIV=True,directo=['ap','cl'])]),
'uru2':dict(campeon='anual',descenso='anual',etapas=[T('comp','Torneo Competencia',vueltas=1,zonas=2),LL('compf','Final del Competencia',[x('comp')]),T('reg','Fase regular',vueltas=2)]),
'arg1':dict(campeon='anual',descenso='mixto',promTemp=3,etapas=[T('ap','Apertura',vueltas=1,zonas=2,cruza=True,extra=1),LL('app','Playoffs del Apertura',[x('ap',1,8)],titulo='Torneo Apertura'),
  T('cl','Clausura',vueltas=1,zonas=2,cruza=True,extra=1),LL('clp','Playoffs del Clausura',[x('cl',1,8)],titulo='Torneo Clausura')]),
'arg2':dict(campeon='final',descenso='anual',etapas=[T('reg','Fase de zonas',vueltas=2,zonas=2,extra=2),LL('final','Final por el ascenso',[x('reg')])]),
'par1':dict(campeon='titulos',descenso='promedio',promTemp=3,etapas=[T('ap','Apertura',vueltas=2,titulo='Torneo Apertura'),T('cl','Clausura',vueltas=2,titulo='Torneo Clausura')]),
'col1':dict(campeon='titulos',descenso='promedio',promTemp=3,etapas=[T('ap','Apertura',vueltas=1),LL('app','Playoffs del Apertura',[x('ap',1,8)],iv=True,finalIV=True,titulo='Torneo Apertura'),
  T('fi','Finalización',vueltas=1),T('fic','Cuadrangulares',vueltas=2,zonas=2,reparto='orden',entran=[x('fi',1,8)],suma=False),LL('fif','Final del Finalización',[x('fic')],finalIV=True,titulo='Torneo Finalización')]),
'col2':dict(campeon='titulos',descenso='anual',etapas=[T('ap','Apertura',vueltas=1),T('apc','Cuadrangulares del Apertura',vueltas=2,zonas=2,reparto='orden',entran=[x('ap',1,8)],suma=False),LL('apf','Final del Apertura',[x('apc')],finalIV=True,titulo='Torneo Apertura'),
  T('fi','Finalización',vueltas=1),T('fic','Cuadrangulares del Finalización',vueltas=2,zonas=2,reparto='orden',entran=[x('fi',1,8)],suma=False),LL('fif','Final del Finalización',[x('fic')],finalIV=True,titulo='Torneo Finalización')]),
'ecu1':dict(campeon='anual',descenso='anual',etapas=[T('reg','Fase inicial',vueltas=2),T('fin','Fase final',vueltas=2,puestos=[[1,6],[7,10],[11,16]],nombres=['Por el título','Por la copa','Por no descender'])]),
'ecu2':dict(campeon='anual',descenso='anual',etapas=[T('reg','Fase regular',vueltas=2),T('fin','Fase final',vueltas=2,puestos=[[1,6],[7,12]],nombres=['Por el ascenso','Por no descender'])]),
'per1':dict(campeon='po',descenso='anual',etapas=[T('ap','Apertura',vueltas=1),T('cl','Clausura',vueltas=1),LL('po','Playoffs',[x('ap'),x('cl')],total=4,iv=True,finalIV=True,directo=['ap','cl'])]),
'per2':dict(campeon='po',descenso='anual',etapas=[T('reg','Fase regional',vueltas=2,zonas=2),T('fin','Fase final',vueltas=1,zonas=3,reparto='orden',entran=[x('reg',1,6)],suma=False),LL('po','Playoffs',[x('fin')],total=4,iv=True)]),
'ven1':dict(campeon='abs',descenso='anual',etapas=[T('ap','Apertura',vueltas=1),T('apc','Cuadrangulares del Apertura',vueltas=2,zonas=2,reparto='orden',entran=[x('ap',1,8)],suma=False),LL('apf','Final del Apertura',[x('apc')]),
  T('cl','Clausura',vueltas=1),T('clc','Cuadrangulares del Clausura',vueltas=2,zonas=2,reparto='orden',entran=[x('cl',1,8)],suma=False),LL('clf','Final del Clausura',[x('clc')]),LL('abs','Final Absoluta',[x('apf'),x('clf')],finalIV=True,directo=['apf','clf'])]),
'ven2':dict(campeon='po',descenso='anual',etapas=[T('reg','Fase de grupos',vueltas=2,zonas=2),LL('po','Playoffs',[x('reg',1,4)],iv=True,finalIV=True)]),
'bol2':dict(campeon='po',descenso='anual',etapas=[T('reg','Fase de grupos',vueltas=2,zonas=3),LL('po','Playoffs',[x('reg',1,2)],total=8,iv=True,finalIV=True)]),
}
