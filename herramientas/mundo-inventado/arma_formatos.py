# De los paquetes completos saca SOLO los formatos: cuántos clubes hay en cada liga y de qué nivel, ascensos, copas y clasificaciones.
# Ningún nombre de club, jugador, torneo ni colores. Los clubes quedan como e1, e2..., mezclados para que el número no diga cuál era. Sale formatos.json
import json,random
P='/home/claude/master-futbol-paquetes/';F=[json.load(open(P+f+'.json')) for f in('sudamerica','europa','norteamerica','asia','africa','mundo')]
random.seed(2027);E=[t for d in F for t in d['equipos']];PA={k:v for d in F for k,v in d['paises'].items()};PA['TAH']='Tahití'
ord_=list(range(1,len(E)+1));random.shuffle(ord_);ID={t['id']:f'e{n}' for t,n in zip(E,ord_)}
DE={'ARG':'Argentina','ENG':'Inglaterra'}
de=lambda p:('l ' if p in('SLV',) else ' ')+PA[p] # "de El Salvador"
def pais(p):n=PA[p];return {'NED':'de los Países Bajos','UAE':'de los Emiratos','USA':'de Estados Unidos','COD':'del Congo','IND':'de la India','SLV':'de El Salvador'}.get(p,'de '+n)
INT={'libertadores':'Copa de Clubes de Sudamérica','sudamericana':'Copa de Plata de Sudamérica','recopa':'Duelo de Campeones de Sudamérica','champions':'Copa de Clubes de Europa','europaleague':'Copa de Plata de Europa','conference':'Copa de Bronce de Europa','supercopa-europa':'Duelo de Campeones de Europa',
'concachampions':'Copa de Clubes de Norteamérica','leaguescup':'Copa del Norte','centroamericana':'Copa de Clubes de Centroamérica','caribe':'Copa de Clubes del Caribe','campeonescup':'Duelo de Campeones del Norte','afc_elite':'Copa de Clubes de Asia','afc_two':'Copa de Plata de Asia','afc_challenge':'Copa de Bronce de Asia',
'ofc_pro':'Liga de Clubes de Oceanía','ofc_champions':'Copa de Clubes de Oceanía','caf_champions':'Copa de Clubes de África','caf_confed':'Copa de Plata de África','caf_supercopa':'Duelo de Campeones de África','intercontinental-fifa':'Duelo de los Continentes','mundial-clubes':'Copa del Planeta'}
IDN={'libertadores':'sud-1','sudamericana':'sud-2','recopa':'sud-s','champions':'eur-1','europaleague':'eur-2','conference':'eur-3','supercopa-europa':'eur-s','concachampions':'nor-1','leaguescup':'nor-2','centroamericana':'cen-1','caribe':'car-1','campeonescup':'nor-s','afc_elite':'asi-1','afc_two':'asi-2','afc_challenge':'asi-3','ofc_pro':'oce-l','ofc_champions':'oce-1','caf_champions':'afr-1','caf_confed':'afr-2','caf_supercopa':'afr-s','intercontinental-fifa':'mun-c','mundial-clubes':'mun-1','isl-cup':'copaliga-ind','mtn8':'super-rsa'}
def nombre(c):
    i,p=c['id'],c['p']
    if i in INT:return INT[i]
    d=pais(p)
    if c['type']=='liga':return ('Primera ' if c['tier']==1 else 'Segunda ')+d
    if i.startswith(('promo','reducido')):return 'Playoffs por el ascenso '+d
    if i.startswith('copaliga') or i=='isl-cup':return 'Copa de Plata '+d
    if i.startswith('super') or i=='mtn8':return 'Duelo de Campeones '+d
    assert i.startswith('copa-'),i
    return 'Gran Copa '+d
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
# etapas y grupos con nombre de torneo real, y los filiales no dicen de quién son
ET={'Derbi de las Américas':'Cruce de las Américas','África, Asia y Pacífico':'Segunda ronda','Copa Challenger':'Semifinal'}
for c in C:
    for s in c.get('etapas',[]):
        s['n']=ET.get(s['n'],s['n']).replace(' y MLS Cup',' y final')
        if 'nombres' in s:s['nombres']=[{'Liga MX':'Zona México','MLS':'Zona Norte'}.get(x,x) for x in s['nombres']]
t=json.dumps(o,ensure_ascii=False,separators=(',',':'));open('/home/claude/mundo-inventado/formatos.json','w').write(t)
# control: en los textos que se leen (nombres de torneo, etapa, grupo y título) no puede quedar ningún club ni torneo real
import re,unicodedata
sm=lambda s:' '.join(w for w in re.sub(r'[^a-z0-9 ]',' ',unicodedata.normalize('NFD',s.lower())).split() if w not in('de','del','la','el','los','las'))
T=sorted({x for c in C for x in [c['name']]+[y for e in c.get('etapas',[]) for y in [e['n'],e.get('titulo','')]+e.get('nombres',[])] if x})
REAL={sm(c['name']) for d in F for c in d['competiciones']}-{'segunda arabia saudita'} # así la describía el paquete: no es su nombre oficial
CLU={sm(e['n']) for e in E}
MAR='champions,libertadores,sudamericana,premier,bundesliga,serie a,serie b,ligue,eredivisie,mls,liga mx,fifa,uefa,concacaf,conmebol,caf,afc,brasileirao,carling,mtn,nedbank,emperador,hazfi,chatham,recopa,challenger,challenge,conference,europa league,community shield,supercopa,intercontinental,mundial clubes,leagues cup,campeones cup,allsvenskan,ekstraklasa,superliga,superliga,super league,j league,k league,a league,copa rey,copa emperador,copa trono,copa emir,copa mundial,copa liga'.split(',')
# palabras sueltas de uso común que coinciden con un nombre corto de otro país: no son marca en este contexto
mal=[(x,'torneo') for x in T if sm(x) in REAL]+[(x,'club') for x in T if any(re.search(r'(?<!\w)'+re.escape(q)+r'(?!\w)',sm(x)) for q in CLU if len(q)>2)]+[(x,'marca') for x in T if any(re.search(r'(?<!\w)'+re.escape(q)+r'(?!\w)',sm(x)) for q in MAR)]
print(len(t)//1024,'KB',len(N),'clubes',len(C),'torneos,',len(T),'textos distintos; reales que quedaron:',mal)
assert len({c['id'] for c in C})==len(C) and len({c['name'] for c in C})==len(C)
