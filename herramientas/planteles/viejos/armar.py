import json,re,os,unicodedata,sys
D='/home/claude/datos/'
base=json.load(open(D+'con-escudos.json')); T={t['id']:t for t in base['equipos']}
PS=['URU','ARG','BRA','PAR','CHI','COL','ECU','PER','BOL','VEN']
A={p:json.load(open(D+p+'.json')) for p in PS if os.path.exists(D+p+'.json')}
INT=json.load(open(D+'INT.json'))
nn=lambda s:re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()).strip()
avisos=[]
# ---- clubes nuevos ----
sig=233; nuevos=0
VAC=dict(liga=0,segunda=0,copa=0,libertadores=0,sudamericana=0,recopa=0,intercontinental=0)
def info(c):
    i={}
    for a,b in [('completo','completo'),('apodo','apodo'),('ciudad','ciudad'),('estadio','estadio'),('capacidad','cap'),('fundado','fund'),('goleador','gol')]:
        v=c.get(a)
        if v in (None,'',[]): continue
        if b in('cap','fund'):
            m=re.search(r'\d+',str(v).replace('.','')); v=int(m.group()) if m else None
            if v is None or (b=='fund' and not 1850<=v<=2026): avisos.append(f'dato raro {c.get("completo")} {a}={c.get(a)}');continue
        if b=='gol' and not(isinstance(v,list) and v and v[0]): continue
        i[b]=v
    i['tit']={k:int(n) for k,n in (c.get('titulos') or {}).items() if k in VAC and n}
    return i
NOM={}  # (pais, nombre) -> id
for t in T.values(): NOM[(t['p'],nn(t['n']))]=t['id']
links={}
for p,d in A.items():
    for cid,c in d['clubes'].items():
        if cid not in T: avisos.append(f'{p}: id desconocido {cid}');continue
        T[cid]['info']=info(c)
    for c in d.get('clubes_nuevos',[]):
        if (p,nn(c['n'])) in NOM: avisos.append(f'{p}: nuevo repetido {c["n"]}');continue
        cid=f't{sig}'; sig+=1; hx=lambda x:x if isinstance(x,str) and re.fullmatch(r'#[0-9a-fA-F]{6}',x) else None
        T[cid]=dict(id=cid,n=c['n'],p=p,lv=max(1,min(99,int(c.get('lv') or 45))),c1=hx(c.get('c1')),c2=hx(c.get('c2')),info=info(c)); NOM[(p,nn(c['n']))]=cid
        if c.get('escudo_url'): links[cid]=c['escudo_url'].split('?')[0]
        else: avisos.append(f'{p}: sin escudo {c["n"]}')
        T[cid]['_div']=c.get('division')
def cual(p,x):
    if x in T: return x
    k=NOM.get((p,nn(x)))
    if not k:
        c=[i for (q,n),i in NOM.items() if q==p and (n.startswith(nn(x)) or nn(x).startswith(n))]
        k=c[0] if len(c)==1 else None
    return k
# ---- ligas ----
L1={'URU':'Primera División','ARG':'Liga Profesional','BRA':'Brasileirão Série A','PAR':'Primera División','CHI':'Liga de Primera','COL':'Primera A','ECU':'Serie A','PER':'Liga 1','BOL':'División Profesional','VEN':'Liga FUTVE'}
L2={'URU':'Segunda División','ARG':'Primera Nacional','BRA':'Brasileirão Série B','PAR':'División Intermedia','CHI':'Liga de Ascenso','COL':'Primera B','ECU':'Serie B','PER':'Liga 2','BOL':'Copa Simón Bolívar','VEN':'Segunda División'}
# bajan, suben directo, plazas por reducido, puestos que juegan el reducido
SUBE={'URU':(3,2,1,(3,6)),'ARG':(2,1,1,(2,9)),'BRA':(4,2,2,(3,6)),'PAR':(2,2,0,None),'CHI':(2,1,1,(2,8)),'COL':(2,1,1,(2,3)),'ECU':(2,2,0,None),'PER':(2,2,0,None),'BOL':(1,1,0,None),'VEN':(1,1,0,None)}
RED={'URU':'Playoffs por el ascenso','ARG':'Reducido de la Primera Nacional','BRA':'Playoffs de la Série B','CHI':'Liguilla de ascenso','COL':'Repechaje de la Primera B'}
CN={'URU':'Copa AUF Uruguay','ARG':'Copa Argentina','BRA':'Copa do Brasil','PAR':'Copa Paraguay','CHI':'Copa Chile','COL':'Copa Colombia','ECU':'Copa Ecuador','PER':'Copa de la Liga','BOL':'Copa Bolivia','VEN':'Copa Venezuela'}
SC={'URU':'Supercopa Uruguaya','ARG':'Supercopa Argentina','BRA':'Supercopa do Brasil','PAR':'Supercopa Paraguay','CHI':'Supercopa de Chile','COL':'Superliga de Colombia','ECU':'Supercopa de Ecuador','PER':'Recopa de la Liga','BOL':'Supercopa de Bolivia','VEN':'Supercopa de Venezuela'}
comps=[];por={}
viejo={c['id']:c for c in base['competiciones']}
for p in PS:
    a1=p.lower()+'1';a2=p.lower()+'2'
    if p not in A:
        c=dict(viejo[a1]);comps.append(c);por[p]=(len(c['teams']),0);continue
    M=A[p].get('miembros_2026') or {}; m={}
    for d in('1','2'):
        ids=[]
        for x in M.get(d,[]):
            k=cual(p,x)
            if not k: avisos.append(f'{p}{d}: no encuentro "{x}"')
            elif k not in ids: ids.append(k)
        m[d]=ids
    m['2']=[k for k in m['2'] if k not in m['1']]
    if p=='BOL': m['2']+=[k for k,t in T.items() if t['p']=='BOL' and t['n']=='Wilstermann' and k not in m['1']+m['2']]
    for k,t in T.items():   # los que quedaron fuera de las dos
        if t['p']==p and k not in m['1'] and k not in m['2']: avisos.append(f'{p}: {t["n"]} no jugó ninguna de las dos en 2026')
    # niveles: ningún club de segunda por encima de los mejores de primera, sin tocar los que ya estaban
    orden=lambda ids:sorted(ids,key=lambda k:-T[k]['lv'])
    b,s,pl,_=SUBE[p]
    comps.append(dict(id=a1,type='liga',name=L1[p],p=p,tier=1,formato='i' if p=='ARG' else 'iv',baja=dict(a=a2,n=b,up=s) if len(m['2'])>=4 else None,teams=orden(m['1'])))
    if len(m['2'])>=4: comps.append(dict(id=a2,type='liga',name=L2[p],p=p,tier=2,formato='i' if len(m['2'])>22 else 'iv',baja=None,teams=orden(m['2'])))
    por[p]=(len(m['1']),len(m['2']))
from formatos import FORM
for c in comps:
    if c['id'] in FORM: c.update(json.loads(json.dumps(FORM[c['id']])))
# ---- copas ----
C0=dict(type='copa',grupos=8,pasan=2,gruposIV=False,llavesIV=False,finalUnica=True,cruces='posicion',orden='puesto',efecto=None)
def f(l,a,b): return dict(liga=l,desde=a,hasta=b)
CUP={'BRA':6,'ARG':6,'URU':3,'COL':3,'CHI':3,'PAR':3,'ECU':2,'PER':2,'BOL':2,'VEN':2}
assert sum(CUP.values())==32
comps.append(dict(C0,id='libertadores',tit='libertadores',name='Copa Libertadores',p='INT',cuando='durante',formato='grupos',gruposIV=True,llavesIV=True,fuentes=[f(p.lower()+'1',1,n) for p,n in CUP.items()]))
comps.append(dict(C0,id='sudamericana',tit='sudamericana',name='Copa Sudamericana',p='INT',cuando='durante',formato='grupos',gruposIV=True,llavesIV=True,fuentes=[f(p.lower()+'1',n+1,2*n) for p,n in CUP.items()]))
comps.append(dict(C0,id='recopa',tit='recopa',name='Recopa Sudamericana',p='INT',cuando='despues',formato='eliminacion',llavesIV=True,finalUnica=False,orden='lista',fuentes=[dict(copa='libertadores',desde=1,hasta=1),dict(copa='sudamericana',desde=1,hasta=1)]))
for p in PS:
    l=p.lower();n1,n2=por[p]
    tope=32 if n1+n2>=32 else 16
    fu=[f(l+'1',1,min(n1,tope))]
    if n2 and tope>n1: fu.append(f(l+'2',1,min(n2,tope-n1)))
    if p=='CHI': cn=dict(formato='grupos',grupos=8,pasan=2,llavesIV=True)
    else: cn=dict(formato='eliminacion',cruces='sorteo')
    comps.append(dict(C0,**{**cn,'id':'copa-'+l,'tit':'copa','name':CN[p],'p':p,'cuando':'durante','fuentes':fu}) if False else {**C0,**cn,'id':'copa-'+l,'tit':'copa','name':CN[p],'p':p,'cuando':'durante','fuentes':fu})
    if p!='BOL': comps.append({**C0,'id':'super-'+l,'name':SC[p],'p':p,'cuando':'despues','formato':'eliminacion','orden':'lista','fuentes':[f(l+'1',1,1),dict(copa='copa-'+l,desde=1,hasta=1)]})
    b,s,pl,q=SUBE[p]
    if pl and n2: comps.append({**C0,'id':'reducido' if p=='URU' else 'reducido-'+l,'name':RED[p],'p':p,'cuando':'despues','formato':'eliminacion','orden':'lista','llavesIV':p!='CHI' or True,'finalUnica':False,'efecto':dict(arriba=l+'1',abajo=l+'2',plazas=pl),'fuentes':[f(l+'2',*q)]})
if por['BOL'][1]: comps.append({**C0,'id':'promocion-bol','name':'Promoción por la permanencia','p':'BOL','cuando':'despues','formato':'eliminacion','orden':'lista','llavesIV':True,'finalUnica':False,'efecto':dict(arriba='bol1',abajo='bol2',plazas=1),'fuentes':[dict(liga='bol1',desde=2,hasta=2,abajo=True),f('bol2',2,2)]})
# ---- campeones ----
camp={}
def lista(p,xs,donde):
    o=[]
    for x in xs or []:
        pp=x[2] if len(x)>2 else p; k=cual(pp,x[1]) if pp in PS else None
        # homónimos ya desaparecidos: River Plate FC (Montevideo) y Belgrano Athletic (Buenos Aires)
        if (pp=='URU' and nn(x[1]).startswith('river plate')) or (pp=='ARG' and nn(x[1]).startswith('belgrano') and int(x[0])<1950): k=None; x=[x[0],'River Plate FC (antiguo)' if pp=='URU' else 'Belgrano Athletic']
        o.append([int(x[0]),k or x[1]])
    return sorted(o,key=lambda r:r[0])
for p,d in A.items():
    c=d.get('campeones',{})
    if c.get('liga'): camp[p.lower()+'1']=lista(p,c['liga'],p)
    if c.get('copa'): camp['copa-'+p.lower()]=lista(p,c['copa'],p)
IC=INT.get('campeones',{})
completo=len(IC.get('libertadores',[]))>50
if completo:
    for k in('libertadores','sudamericana','recopa','intercontinental'):
        l=lista(None,IC.get(k),k); camp[k]=l
        for t in T.values():
            if 'info' in t:
                n=sum(1 for y,i in l if i==t['id']); t['info']['tit'].pop(k,None)
                if n: t['info']['tit'][k]=n
        s=[x for x in l if x[1] not in T]
        if s: avisos.append(f'{k}: campeones fuera del juego {s}')
else: avisos.append('INT incompleto: no se cargan títulos internacionales desde la lista')
# cuentas
for p in A:
    l=camp.get(p.lower()+'1',[])
    for t in T.values():
        if t['p']==p and 'info' in t:
            n=sum(1 for y,i in l if i==t['id']); m=t['info']['tit'].get('liga',0)
            if n!=m: avisos.append(f'{p}: {t["n"]} liga {m} vs lista {n}')
# ---- clásicos ----
clas=[k for k in base['clasicos'] if k[0] in T and k[1] in T]
# escudos conseguidos aparte: los del archivo que baja el usuario y los de FotMob
for a in ('bajados.json','extra-escudos.json'):
    if os.path.exists(D+a):
        x=json.load(open(D+a)); x={t['id']:t['escudo'] for t in x['equipos'] if (t.get('escudo')or'').startswith('data:')} if 'equipos' in x else x
        for k,v in x.items():
            if k in T and not (T[k].get('escudo') or '').startswith('data:'): T[k]['escudo']=v
from blanco import limpiar
limpios=[]
for t in T.values():
    if int(t['id'][1:])>232 and (t.get('escudo') or '').startswith('data:'):
        q=limpiar(t['escudo'])
        if q: t['escudo']=q;limpios.append(t['n'])
print('sin fondo blanco:',limpios)
z=NOM.get(('VEN',nn('Zamora')));zb=NOM.get(('VEN',nn('Zamora B')))
if z and zb and not T[zb].get('escudo'): T[zb]['escudo']=T[z]['escudo']
eq=[]
for t in sorted(T.values(),key=lambda t:int(t['id'][1:])):
    t.pop('_div',None); eq.append(t)
pk=dict(formato='master-futbol-pack',version=1,nombre='Sudamérica',autor='Master Fútbol',descripcion='Las ligas y copas de los diez países de Conmebol, con escudos, estadios e historia de cada club. Temporada 2026.',anio=2026,paises=base['paises'],equipos=eq,competiciones=comps,clasicos=clas,campeones=camp)
S=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
open(D+'sudamerica.json','w').write(S(pk))
pl=json.loads(S(pk))
for t in pl['equipos']:
    if not t.get('escudo') and t['id'] in links: t['escudo']=links[t['id']]
open(D+'con-links.json','w').write(S(pl))
print(len(eq),'clubes',len(comps),'competiciones; sin escudo',sum(1 for t in eq if not t.get('escudo')),'con link',len(links),'| sin info',sum(1 for t in eq if not t.get('info')));print(por)
print(*avisos,sep='\n')
