# El Mundo: no trae clubes, junta los otros paquetes y suma las competiciones mundiales
from paq import *
SUD='/home/claude/master-futbol-paquetes/sudamerica.json'
S=json.load(open(SUD));M=leer(MU+'INT-MU.json');C=M['campeones']
AL={'Inter de Milán':'Inter','Paris Saint-Germain':'PSG'}
def titulos(eqs,k,l):
    idx={(t['p'],nn(t['n'])):t for t in eqs};o=[]
    for t in eqs: t['info'].setdefault('tit',{}).pop(k,None)
    for r in l:
        n=AL.get(r[1],r[1]);t=idx.get((r[2],nn(n)))
        if t: t['info']['tit'][k]=t['info']['tit'].get(k,0)+1
        o.append([r[0],t['id'] if t else n])
    return sorted(o,key=lambda r:r[0])
mc=C['mundial_clubes_viejo']+C['mundial_clubes']
for k,l in(('mundial_clubes',mc),('intercontinental_fifa',C['intercontinental_fifa'])): titulos(S['equipos'],k,l)
S['anio']=2027
json.dump(S,open(OUT+'sudamerica-2.json','w'),ensure_ascii=False,separators=(',',':'))
PS={a:json.load(open(OUT+f'{b}.json')) for a,b in(('sudamerica','sudamerica-2'),('europa','europa'),('norteamerica','norteamerica'),('asia','asia'),('africa','africa'))}
T=[t for p in PS.values() for t in p['equipos']];ids={t['id'] for t in T};assert len(ids)==len(T)
import copy
def camp(k,l): return titulos(copy.deepcopy(T),k,l)
co={a:list(p['paises']) for a,p in PS.items()}
AS=[p for p in co['asia'] if p not in('NZL','FIJ','PNG','SOL','TAH','VAN','NCL','ASA','COK','SAM','TGA')];OC=[p for p in co['asia'] if p not in AS]
cid={(c.get('id')) for p in PS.values() for c in p['competiciones']};cs=[c['id'] for p in PS.values() for c in p['competiciones']];assert len(cs)==len(cid)
u=lambda c:dict(copa=c,ultimas=4)
q=lambda ps,n,t=2:dict(paises=ps,cuantos=n,tope=t)
part={}
G={(t['p'],nn(t['n'])):t['id'] for t in T}
comps=[
 {**C0,'id':'intercontinental-fifa','tit':'intercontinental_fifa','name':'Copa Intercontinental','p':'INT','cuando':'durante','formato':'eliminacion','orden':'lista','campeon':'fin',
  'fuentes':[cc('champions','esp1'),cc('libertadores','bra1'),cc('concachampions','mex1'),cc('afc_elite' if 'afc_elite' in cid else 'copa-ksa','ksa1'),cc('caf_champions','egy1'),cc('ofc_pro','nzl1')],
  'etapas':[LL('r1','Primera ronda',[x('entrada',5,6)]),LL('r2','África, Asia y Pacífico',[x('entrada',4),x('r1')]),LL('der','Derbi de las Américas',[x('entrada',2,3)]),LL('cha','Copa Challenger',[x('der'),x('r2')]),LL('fin','Final',[x('entrada',1),x('cha')])]},
 {**C0,'id':'mundial-clubes','tit':'mundial_clubes','name':'Mundial de Clubes','p':'INT','cuando':'despues','formato':'todos','campeon':'fin','cada':dict(n=4,desde=2029),
  'fuentes':[u('champions'),q(co['europa'],12),u('libertadores'),q(co['sudamerica'],6),u('afc_elite') if 'afc_elite' in cid else None,q(AS,4),u('caf_champions'),q(co['africa'],4),u('concachampions'),q(co['norteamerica'],5),u('ofc_pro') if False else None,q(OC,1)],
  'etapas':[ET('gr','Fase de grupos',vueltas=1,zonas=8),LL('fin','Octavos a la final',[x('gr',1,2)])]}]
comps[1]['fuentes']=[z for z in comps[1]['fuentes'] if z]
P=dict(formato='master-futbol-pack',version=1,nombre='Mundo',autor='Master Fútbol',descripcion='Todos los continentes en la misma partida, con sus copas, la Intercontinental y el Mundial de Clubes.',anio=2027,une=list(PS),
 continentes=[['Sudamérica',co['sudamerica']],['Europa',co['europa']],['Norteamérica',co['norteamerica']],['Asia y Oceanía',co['asia']],['África',co['africa']]],
 paises={},equipos=[],competiciones=comps,clasicos=[],campeones={'mundial-clubes':camp('mundial_clubes',mc),'intercontinental-fifa':camp('intercontinental_fifa',C['intercontinental_fifa'])})
json.dump(P,open(OUT+'mundo.json','w'),ensure_ascii=False,separators=(',',':'))
U={**P,'paises':{},'equipos':[],'competiciones':[],'campeones':{}};U.pop('une')
for p in PS.values(): U['paises'].update(p['paises']);U['equipos']+=p['equipos'];U['competiciones']+=p['competiciones'];U['clasicos']=U['clasicos']+p['clasicos'];U['campeones'].update(p['campeones'])
U['competiciones']+=comps;U['campeones'].update(P['campeones']);json.dump(U,open(OUT+'mundo-junto.json','w'),ensure_ascii=False,separators=(',',':'))
print('mundo',len(T),'clubes',sum(len({t['p'] for t in p['equipos']}) for p in PS.values()),'países',len(U['competiciones']),'comps',{a:p.get('anio') for a,p in PS.items()})
print({k:v[-1] for k,v in S['campeones'].items()})
