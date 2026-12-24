# De los paquetes completos saca SOLO los formatos: cuántos clubes hay en cada liga y de qué nivel, ascensos, copas y clasificaciones.
# Ningún nombre de club, jugador, torneo ni colores. Los clubes quedan como e1, e2..., mezclados para que el número no diga cuál era. Sale formatos.json
import json,random
P='/home/claude/master-futbol-paquetes/';F=[json.load(open(P+f+'.json')) for f in('sudamerica','europa','norteamerica','asia','africa','mundo')]
random.seed(2027);E=[t for d in F for t in d['equipos']];PA={k:v for d in F for k,v in d['paises'].items()};PA['TAH']='Tahití'
ord_=list(range(1,len(E)+1));random.shuffle(ord_);ID={t['id']:f'e{n}' for t,n in zip(E,ord_)}
DE={'ARG':'Argentina','ENG':'Inglaterra'}
de=lambda p:('l ' if p in('SLV',) else ' ')+PA[p] # "de El Salvador"
def pais(p):n=PA[p];return {'NED':'de los Países Bajos','UAE':'de los Emiratos','USA':'de Estados Unidos','COD':'del Congo','IND':'de la India','SLV':'de El Salvador'}.get(p,'de '+n)
INT={'libertadores':'Copa de Clubes de Sudamérica','sudamericana':'Copa de Plata de Sudamérica','recopa':'Supercopa de Sudamérica','champions':'Copa de Clubes de Europa','europaleague':'Copa de Plata de Europa','conference':'Copa de Bronce de Europa','supercopa-europa':'Supercopa de Europa',
'concachampions':'Copa de Clubes de Norteamérica','leaguescup':'Copa del Norte','centroamericana':'Copa de Centroamérica','caribe':'Copa del Caribe','campeonescup':'Duelo de Campeones del Norte','afc_elite':'Copa de Clubes de Asia','afc_two':'Copa de Plata de Asia','afc_challenge':'Copa de Bronce de Asia',
'ofc_pro':'Liga de Clubes de Oceanía','ofc_champions':'Copa de Clubes de Oceanía','caf_champions':'Copa de Clubes de África','caf_confed':'Copa de Plata de África','caf_supercopa':'Supercopa de África','intercontinental-fifa':'Copa de los Continentes','mundial-clubes':'Copa Mundial de Clubes'}
IDN={'libertadores':'sud-1','sudamericana':'sud-2','recopa':'sud-s','champions':'eur-1','europaleague':'eur-2','conference':'eur-3','supercopa-europa':'eur-s','concachampions':'nor-1','leaguescup':'nor-2','centroamericana':'cen-1','caribe':'car-1','campeonescup':'nor-s','afc_elite':'asi-1','afc_two':'asi-2','afc_challenge':'asi-3','ofc_pro':'oce-l','ofc_champions':'oce-1','caf_champions':'afr-1','caf_confed':'afr-2','caf_supercopa':'afr-s','intercontinental-fifa':'mun-c','mundial-clubes':'mun-1','isl-cup':'copaliga-ind','mtn8':'super-rsa'}
def nombre(c):
    i,p=c['id'],c['p']
    if i in INT:return INT[i]
    d=pais(p)
    if c['type']=='liga':return ('Primera ' if c['tier']==1 else 'Segunda ')+d
    if i.startswith(('promo','reducido')):return 'Playoffs por el ascenso '+d
    if i.startswith('copaliga') or i=='isl-cup':return 'Copa de la Liga '+d
    if i.startswith('super') or i=='mtn8':return 'Supercopa '+d
    assert i.startswith('copa-'),i
    return 'Copa '+d
MAPA=lambda v:[MAPA(x) for x in v] if isinstance(v,list) else {k:MAPA(x) for k,x in v.items()} if isinstance(v,dict) else ID.get(v,IDN.get(v,v)) if isinstance(v,str) else v
C=[]
for d in F:
    for c in d['competiciones']:
        n=nombre(c);c=MAPA(c);c['name']=n;c.pop('tit',None);C.append(c)
N={}
for t in E:
    q=[t['p'],round(t['lv'])]
    if t.get('filial'):q.append(ID[t['filial']])
    N[ID[t['id']]]=q
CO=F[-1]['continentes']
o=dict(anio=2027,paises=PA,continentes=CO,clubes=dict(sorted(N.items(),key=lambda x:int(x[0][1:]))),competiciones=C)
for c in C:
    for s in c.get('etapas',[]):s['n']=s['n'].replace(' y MLS Cup',' y final').replace('Copa Challenger','Copa de consuelo')
t=json.dumps(o,ensure_ascii=False,separators=(',',':'));open('formatos.json','w').write(t)
# control: que no quede ningún nombre de club ni de torneo registrado
import re
R=[e['n'] for e in E]+['Champions','Libertadores','Sudamericana','Premier','Bundesliga','Serie A','Ligue','Eredivisie','MLS','FIFA','Concacaf','Conmebol','Brasileir','Carling','MTN','Nedbank','Emperador','Hazfi','Chatham']
print(len(t)//1024,'KB',len(N),'clubes',len(C),'torneos; nombres reales que quedaron:',sorted({r for r in R if re.search(r'(?<![\w])'+re.escape(r)+r'(?![\w])',re.sub(r'"paises":\{.*?\}','',t),re.I)}))
from collections import Counter
print([k for k,v in Counter((c['name'],c['type']) for c in C).items() if v>1]);print([k for k,v in Counter(c['id'] for c in C).items() if v>1])
print(sorted({s['n'] for c in C for s in c.get('etapas',[])}))
