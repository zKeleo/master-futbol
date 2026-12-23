# arma la carpeta de paquetes lista para publicar (en /home/claude/pq, o en el repo si se pasa como argumento)
import json,os,sys,shutil
D=sys.argv[1] if len(sys.argv)>1 else '/home/claude/pq';O='/home/claude/datos/';HOY='2026-12-22'
src={'sudamerica':'sudamerica-2','europa':'europa','norteamerica':'norteamerica','asia':'asia','africa':'africa','mundo':'mundo'}
for a,b in src.items(): shutil.copy(O+b+'.json',f'{D}/{a}.json')
PAT={'Barcelona':'f','Milan':'f','Inter':'f','Juventus':'f','Porto':'f','Sporting':'h','Celtic':'h','Galatasaray':'m','Fenerbahçe':'f','PSV':'f','Olympiacos':'f','Betis':'f','Atlético de Madrid':'f','Guadalajara':'f','Peñarol':'f','Nacional':'l','River Plate':'b','Boca Juniors':'h','Racing':'f','Flamengo':'h','Fluminense':'f','Botafogo':'f','Colo-Colo':'l','Olimpia':'h','Cerro Porteño':'f','Millonarios':'l','Alianza Lima':'f','Universitario':'l','Jeonbuk Hyundai Motors':'l','Espérance de Tunis':'f','Wydad AC':'l','Al-Ittihad':'f','Al-Nassr':'l','Zamalek':'h'}
def entrada(a,**k):
    p=json.load(open(f'{D}/{a}.json'));T=p['equipos'];pl={c['p'] for c in p['competiciones'] if c['type']=='liga'}
    r=dict(nombre=p['nombre'],archivo=a+'.json',bytes=os.path.getsize(f'{D}/{a}.json'),clubes=len(T),paises=len(pl),actualizado=HOY)
    por={};mu=[]
    for t in sorted(T,key=lambda t:-t['lv']):
        if por.get(t['p'],0)<4 and t['c1'] and t['c2'] and t['c1']!=t['c2']: por[t['p']]=por.get(t['p'],0)+1;mu.append([t['c1'],t['c2'],PAT.get(t['n'],'l')])
    if a!='sudamerica': r['muro']=mu[:30]
    return {**r,**k},p
v=[entrada('sudamerica')[0],entrada('europa')[0]];n=[entrada(a)[0] for a in('norteamerica','asia','africa')]
U=json.load(open(O+'mundo-junto.json'));m=dict(nombre='Mundo',archivo='mundo.json',bytes=os.path.getsize(f'{D}/mundo.json'),clubes=len(U['equipos']),paises=len({c['p'] for c in U['competiciones'] if c['type']=='liga'}),actualizado=HOY,une=['sudamerica','europa','norteamerica','asia','africa'])
todo=[x for t in zip(*[(e.get('muro') or [])[:8] for e in(v[1],*n)]) for x in t];sal=[];bl=0
for x in v[1]['muro'][:9]+todo[8:]+sum([(e.get('muro') or []) for e in n],[]):
    b=x[2]=='l' and x[0] in('#ffffff','#fff')
    if (b and bl>=4) or [y[0] for y in sal[-5:]].count(x[0]): continue
    bl+=b;sal.append(x)
m['muro']=sal[:30];print('muro',len(m['muro']))
json.dump(dict(paquetes=v,nuevos=n+[m]),open(f'{D}/paquetes.json','w'),ensure_ascii=False,indent=1)
print([(e['nombre'],e['bytes'],e['clubes'],e['paises']) for e in v+n+[m]])
