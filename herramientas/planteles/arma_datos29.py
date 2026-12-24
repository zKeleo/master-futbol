"""Puestos de Primera de Uruguay, buscados uno por uno: el principal de Promiedos/365Scores (fd/uru_pu.txt) y todos los que puede jugar, de SoccerWiki (fd/uru_sw.txt).
Lee pq28/, deja pq29/ y uru_pu29.txt (6 letras de nombre y año y 2 de puesto), que va adentro del juego para corregir también las partidas empezadas."""
import json,re,collections,os,shutil
A='/home/claude/';exec(open(A+'fd/cruza.py').read().split('PR={}')[0]);sc=open(A+'scripts/arma_datos27.py').read();i=sc.index("def h36");exec(sc[i:sc.index("b36=",i)])
S=json.load(open(A+'pq28/sudamerica.json'));T={t['id']:t for t in S['equipos']};N='ARQ LD DFC LI MCD MC MCO ED EI DC'.split()
X=[[0,34,34,34,34,34,34,34,34,34],[34,0,6,4,8,8,12,5,8,14],[34,6,0,6,5,9,13,14,14,14],[34,4,6,0,8,8,12,8,5,14],[34,8,5,8,0,2,6,10,10,14],[34,8,9,8,2,0,3,6,6,10],[34,12,13,12,6,3,0,3,3,6],[34,5,14,8,10,6,3,0,2,4],[34,8,14,5,10,6,3,2,0,4],[34,14,14,14,14,10,6,4,4,0]]
def sw(c):
    o=[];
    for g,l in re.findall(r'([A-Z,]+)\(([DIC]+)\)',c):
        for r in g.strip(',').split(','):
            for s in l: o.append({'D':{'C':2,'D':1,'I':3},'MD':{'C':4,'D':1,'I':3},'M':{'C':5,'D':7,'I':8},'MO':{'C':6,'D':7,'I':8},'A':{'C':9,'D':7,'I':8}}[r][s])
    return list(dict.fromkeys(o))
def lee(f):
    r={};c=None
    for l in open(A+'fd/'+f):
        l=l.strip()
        if l[0]=='#': c=l[1:];continue
        for x in l.split(';'): n,q=x.rsplit(' ',1);r.setdefault(c,[]).append((n,q))
    return r
def busca(c,n):
    w=no(n).split();h=[j for j in T[c]['pl'] if set(w)<=set(no(j[0]).split())];return h[0] if len(h)==1 else None
PU,SW=lee('uru_pu.txt'),lee('uru_sw.txt');E={};fa=[]
for D,k in((PU,'p'),(SW,'s')):
    for c,l in D.items():
        for n,q in l:
            j=busca(c,n)
            if not j: fa.append((T[c]['n'],n));continue
            E.setdefault((c,j[0],j[4]),{})[k]=N.index(q) if k=='p' else sw(q)
PR={1:[2,3,7,4],2:[1,3,4],3:[2,1,8,4],4:[5,2,1,3,6],5:[6,4,7,8],6:[7,8,9,5],7:[6,9,8,1,5],8:[6,9,7,3,5],9:[6,7,8]}      # cuál conviene de alternativo
MANO={('t9','Luciano Cosentino',2001):'86',('t9','José Alberti',1997):'17'}       # lo dijo el usuario
out={};n=collections.Counter()
for t in S['equipos']:
    for j in t.get('pl') or []:
        k=(t['id'],j[0],j[4]);e=E.get(k)
        if j[2]=='P' or not(e or k in MANO): continue
        v=str(j[10]);s=(e or {}).get('s',[])
        p=int(MANO[k][0]) if k in MANO else e.get('p',s[0] if s else None);C=[c for c in s if c!=p] or [int(c) for c in v if c!='0' and int(c)!=p and X[p][int(c)]<=5]
        q=MANO.get(k) or str(p)+(str(min(C,key=lambda c:PR[p].index(c) if c in PR[p] else 9)) if C else '')
        n['revisados']+=1;n['cambia el principal']+=not v or v[0]!=q[0];n['estaba lejos']+=bool(v) and X[int(v[0])][int(q[0])]>3
        if q[0]!=v[0:1]: n[f'{N[int(v[0])] if v else "-"}->{N[int(q[0])]}']+=1
        j[10]=q;out[h36(f'{j[0]}|{j[4]}')]=q
        if k in MANO and MANO[k]=='17': j[2]='D'
print(n.most_common(16));print('sin encontrar',fa)
os.makedirs(A+'pq29',exist_ok=True)
for x in os.listdir(A+'pq28'): shutil.copy(A+'pq28/'+x,A+'pq29/'+x)
open(A+'pq29/sudamerica.json','w').write(json.dumps(S,ensure_ascii=False,separators=(',',':')));open(A+'scripts/uru_pu29.txt','w').write(''.join(k+v.ljust(2) for k,v in out.items()))
for c in('t9','t1','t2'): print(T[c]['n'],[j[0].split()[-1]+' '+'/'.join(N[int(x)] for x in j[10]) for j in T[c]['pl']])
