# Piezas comunes para armar los paquetes: ids fijos, clubes, títulos, campeones, clásicos y controles.
import json,re,os,unicodedata,sys
sys.path.insert(0,'/home/claude/scripts')
from formatos import T as ET,LL,x
MU='/home/claude/datos/mundo/';EUD='/home/claude/datos/eu/';OUT='/home/claude/datos/'
IDS=MU+'../ids.json'
def nn(s):
    for a,b in(('ø','o'),('Ø','O'),('ı','i'),('ß','ss'),('æ','ae'),('đ','d'),('Đ','D'),('ł','l'),('Ł','L'),('œ','oe')): s=s.replace(a,b)
    return re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()).strip()
hx=lambda v:v.lower() if isinstance(v,str) and re.fullmatch(r'#[0-9a-fA-F]{6}',v) else None
def leer(p):
    return json.load(open(p)) if os.path.exists(p) else None
EXTRA=leer(OUT+'escudos-extra.json') or {}
def ron(n):
    r=0
    while 1<<r<n:r+=1
    return r
C0=dict(type='copa',grupos=8,pasan=2,gruposIV=False,llavesIV=False,finalUnica=True,cruces='posicion',orden='puesto',efecto=None)
f=lambda l,a,b,**k:dict(liga=l,desde=a,hasta=b,**k)
cc=lambda c,sino,a=1,b=1:dict(copa=c,desde=a,hasta=b,sino=sino)
reg=lambda v=2,**k:ET('reg','Fase regular',vueltas=v,**k)
def parte(gr,noms,v=2,**k): return ET('fin','Fase final',vueltas=v,puestos=gr,nombres=noms,**k)
TC=['Por el título','Por no descender']
def semisIV(n): # sorteo a partido único hasta que quedan cuatro; semifinales a ida y vuelta y final única
    return dict(campeon='fin',etapas=[LL('pre','Primeras rondas',[x('entrada',1,n)],rondas=ron(n)-2,cruces='sorteo'),LL('fin','Semifinales y final',[x('pre',1,4)],iv=True,cruces='sorteo')])
def dos(ap,cl,k,vueltas=1,iv=True,finalIV=True,previa=None,**kw):
    """Apertura y Clausura, cada uno con su liguilla de k clubes. previa=(a,b): del a al b juegan antes una ronda por entrar"""
    E=[]
    for i,n in(('ap',ap),('cl',cl)):
        E.append(ET(i,n,vueltas=vueltas,**kw));ti=f'Torneo {n}'
        if previa:
            a,b,piv=previa;E.append(LL(i+'r',f'Repechaje del {n}',[x(i,a,b)],rondas=1,**({'iv':True,'finalIV':True} if piv else {})))
            E.append(LL(i+'p',f'Liguilla del {n}',[x(i,1,a-1),x(i+'r',1,(b-a+1)//2)],iv=iv,finalIV=finalIV,titulo=ti))
        else: E.append(LL(i+'p',f'Liguilla del {n}',[x(i,1,k)],iv=iv,finalIV=finalIV,titulo=ti))
    return dict(campeon='titulos',etapas=E)
class Paq:
    def __init__(s,nombre,desde,TK,alias={},mano={},corr={}):
        s.nombre=nombre;s.sig=desde;s.TK=TK;s.alias=alias;s.mano=mano;s.corr=corr
        s.T=[];s.G={};s.NOM={};s.links={};s.av=[];s.comps=[];s.camp={};s.clas=[];s.PA={};s.div={};s.A={}
        s.reg=(leer(IDS) or {}).get(nombre,{})
        if s.reg: s.sig=max(int(v[1:]) for v in s.reg.values())+1
    def alta(s,c,p,pais=None):
        ex=EXTRA.get(f'{p}|{c["n"]}')
        if ex: c={**c,**{k:v for k,v in ex.items() if v and not c.get(k)}}
        k=f'{p}|{nn(c["n"])}'
        if (p,nn(c['n'])) in s.NOM: s.av.append(f'{p} repetido {c["n"]}');return s.NOM[(p,nn(c['n']))]
        if k not in s.reg: s.reg[k]=f't{s.sig}';s.sig+=1
        cid=s.reg[k];c1,c2=hx(c.get('c1')),hx(c.get('c2'))
        if (p,c['n']) in s.corr: c1,c2=s.corr[(p,c['n'])]
        if not c1 or not c2:
            m=next((v for(q,n),v in s.mano.items() if q==p and nn(n) in nn(c['n'])),None)
            if m: c1,c2=m
            else: s.av.append(f'{p} sin color {c["n"]}')
        t=dict(id=cid,n=c['n'].strip(),p=pais or p,lv=max(1,min(99,int(c.get('lv') or 55))),c1=c1,c2=c2,info=s.info(c))
        s.T.append(t);s.G[cid]=t;s.NOM[(p,nn(c['n']))]=cid
        if pais and pais!=p: s.NOM.setdefault((pais,nn(c['n'])),cid)
        if c.get('escudo_url'): s.links[cid]=c['escudo_url'].split('?')[0]
        else: s.av.append(f'{p} sin escudo {c["n"]}')
        return cid
    def info(s,c):
        i={}
        for a,b in(('completo','completo'),('apodo','apodo'),('ciudad','ciudad'),('estadio','estadio'),('capacidad','cap'),('fundado','fund')):
            v=c.get(a)
            if v in(None,'',[],0): continue
            if b in('cap','fund'):
                try: v=int(v)
                except Exception: continue
                if b=='fund' and not 1850<=v<=2026: s.av.append(f'fundado raro {c["n"]} {v}');continue
            i[b]=v
        i['tit']={k:int(n) for k,n in(c.get('titulos') or {}).items() if k in s.TK and n};return i
    def cual(s,p,n,exacto=False):
        k=s.NOM.get((p,nn(n))) or s.NOM.get((p,nn(s.alias.get(n,n))))
        if k or exacto: return k
        m={i for(q,a),i in s.NOM.items() if q==p and(a.startswith(nn(n)+' ') or nn(n).startswith(a+' '))}
        return m.pop() if len(m)==1 else None
    def pais(s,p,nombre,d1,d2=None):
        """da de alta los clubes de primera (d1) y segunda (d2: otro archivo, o el mismo con division 2)"""
        s.PA[p]=nombre;s.A[p]=d1
        todos=[(c,int(c.get('division') or 1)) for c in d1['clubes']]+[(c,2) for c in(d2 or {}).get('clubes',[])]
        for c,dv in sorted(todos,key=lambda z:(z[1],-int(z[0].get('lv') or 0))):
            s.div.setdefault((p,dv),[]).append(s.alta(c,p,c.get('pais') if c.get('pais') in('CAN','NZL') else None))
        for c,dv in todos:
            if c.get('filial_de'):
                k,q=s.cual(p,c['n'],True),s.cual(p,c['filial_de'])
                if q: s.G[k]['filial']=q
                else: s.av.append(f'{p} filial de quién: {c["n"]} ({c["filial_de"]})');s.G[k]['filial']='-'
        for a,b,n in d1.get('clasicos',[])+(d2 or {}).get('clasicos',[]):
            i,j=s.cual(p,a),s.cual(p,b)
            if i and j and i!=j:
                if not any({i,j}==set(z[:2]) for z in s.clas): s.clas.append([i,j,n])
            else: s.av.append(f'{p} clásico afuera: {a}-{b}')
    def lista(s,p,xs):
        o=[]
        for r in xs or []:
            q=r[2] if len(r)>2 and r[2] else p
            k=s.cual(q,r[1],True) if q else None
            if not k and not q:
                m=[t['id'] for t in s.T if nn(t['n']) in(nn(r[1]),nn(s.alias.get(r[1],r[1])))];k=m[0] if len(m)==1 else None
            o.append([int(str(r[0])[:4]),k or r[1]])
        return sorted(o,key=lambda r:r[0])
    def liga(s,id,p,name,tier=1,baja=None,**k):
        c=dict(id=id,type='liga',name=name,p=p,tier=tier,formato='iv',baja=baja,teams=s.div[(p,tier)]);c.update(k);s.comps.append(c);return c
    def copa(s,id,name,p,fuentes,**k):
        c={**C0,'id':id,'name':name,'p':p,'cuando':'durante','formato':'eliminacion','fuentes':fuentes,**k};s.comps.append(c);return c
    def promo(s,p,nom,fu,plazas=1,**k):
        l=p.lower();return s.copa('promo-'+l,nom,p,fu,cuando='despues',orden='lista',efecto=dict(arriba=l+'1',abajo=l+'2',plazas=plazas),**k)
    def n(s,p,d=1,filiales=False): return len([k for k in s.div.get((p,d),[]) if filiales or 'filial' not in s.G[k]])
    def campeones(s,p,clave,cid,xs,tit=None):
        if not xs: return
        l=s.lista(p,xs);s.camp[cid]=l
        for t in s.T:
            if p and t['p']!=p and s.NOM.get((p,nn(t['n'])))!=t['id']: continue
            n=sum(1 for y,i in l if i==t['id']);m=t['info']['tit'].get(tit or clave,0)
            if n!=m: s.av.append(f'{t["p"]} {t["n"]} {clave}: ficha {m}, lista {n}')
    def internacional(s,clave,cid,xs):
        """los títulos internacionales de la ficha salen de la lista de campeones"""
        l=s.lista(None,xs)
        if not l: s.av.append(f'INT sin {clave}');return
        if cid: s.camp[cid]=l
        for t in s.T:
            n=sum(1 for y,i in l if i==t['id']);t['info']['tit'].pop(clave,None)
            if n: t['info']['tit'][clave]=n
        z=sorted({r[1] for r in l if r[1] not in s.G})
        if z: s.av.append(f'{clave}: afuera {z}')
    def mundiales(s):
        M=leer(MU+'INT-MU.json')
        if not M: return
        n=len(s.av);C=M['campeones'];AL={'Inter de Milán':'Inter'}
        for k,l in(('mundial_clubes',C['mundial_clubes_viejo']+C['mundial_clubes']),('intercontinental_fifa',C['intercontinental_fifa']),('intercontinental',C['intercontinental'])): s.internacional(k,None,[[r[0],AL.get(r[1],r[1])]+r[2:] for r in l])
        s.av=s.av[:n]
    def guardar(s,archivo,desc,anio):
        r=leer(IDS) or {};r[s.nombre]=s.reg;json.dump(r,open(IDS,'w'),ensure_ascii=False,indent=0)
        e=leer(OUT+f'escudos-{archivo}.json') or {}
        for t in s.T:
            if t['id'] in e: t['escudo']=e[t['id']]
        pk=dict(formato='master-futbol-pack',version=1,nombre=s.nombre,autor='Master Fútbol',descripcion=desc,anio=anio,paises=s.PA,equipos=s.T,competiciones=s.comps,clasicos=s.clas,campeones=s.camp)
        json.dump(pk,open(OUT+archivo+'.json','w'),ensure_ascii=False,separators=(',',':'))
        json.dump([dict(id=t['id'],n=t['n'],p=t['p'],escudo=s.links.get(t['id'])) for t in s.T if t['id'] not in e],open(OUT+archivo+'-links.json','w'),ensure_ascii=False,indent=0)
        print(s.nombre,len(s.T),'clubes',len(s.comps),'comps',len(s.links),'links',sum('escudo' in t for t in s.T),'con escudo');print(*s.av,sep='\n')
