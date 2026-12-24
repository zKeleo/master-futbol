"""Tercera entrega, solo Uruguay: planteles reales de 2026 de doce clubes de la B (fd/uru_b26.txt, de BeSoccer y zerozero) y los partidos de 2026 de los que estaban en cero (fd/cruce4.json).
Lee pq27/ y deja pq28/ y datos26c.txt (para las partidas empezadas: solo lo que cambia de los jugadores que ya estaban, los planteles no se cambian)."""
import json,collections,random,hashlib,os,shutil,numpy as np
A='/home/claude/';C4=json.load(open(A+'fd/cruce4.json'))
exec(open(A+'fd/cruza3.py').read().split("def eqclub")[0])          # no(), J (carreras de API-Football), FUL (nombre completo -> jugadores)
sc=open(A+'scripts/arma_datos27.py').read();P={f:json.load(open(A+f'pq27/{f}.json')) for f in ['sudamerica','europa','norteamerica','asia','africa']};F=list(P)
def saca(a,b): i=sc.index(a);return sc[i:sc.index(b,i)]
ANIO=2027;exec(saca("def h36","TA=collections"))            # h36, b36, fz, ras, w (pesos)
for p,q in J.items():
    for n in q['n']:
        if len(n.split())>1 and len(n.split()[0])>1: FUL[n].add(p)
S=P['sudamerica'];T={t['id']:t for t in S['equipos']};viejo={f'{j[0]}|{j[4]}':list(j) for t in S['equipos'] for j in t.get('pl') or []}
U=[t for t in S['equipos'] if t['p']=='URU'];N={};c=None
for l in open(A+'fd/uru_b26.txt'):
    l=l.strip()
    if l[0]=='#': c=l[1:];N[c]=[];continue
    for x in l[2:].split(';'):
        d,n,e,pa,al,pj,g=x.split('|');N[c].append(dict(l=l[0],d=int(d),n=n,y=2026-int(e),p=pa,h=int(al) if al else None,pj=int(pj) if pj else None,g=int(g) if g else 0))
def casa(a,b):
    a,b=no(a).split(),no(b).split()
    if a==b: return 5
    if len(a)<2 or len(b)<2 or a[0][0]!=b[0][0] or len(a[0])>1 and len(b[0])>1 and a[0]!=b[0]: return 0
    x,y=set(a[1:]),set(b[1:]);return 4 if x==y else 3 if x<=y or y<=x else 0
L=collections.Counter();choca=[]
for t in U:                                                  # los que estaban en cero en clubes que no se cambian
    if t['id'] in N: continue
    for j in t.get('pl') or []:
        k=f"{t['id']}|{j[0]}|{j[4]}"
        if k in C4 and C4[k][0]>j[7]: j[7],j[8]=C4[k][0],max(j[8],C4[k][1]);L['partidos de 2026']+=1
OL2={'P':'G','D':'D','M':'M','A':'F'}
for c,X in N.items():
    t=T[c];v0=t.get('pl') or [];base=fz(v0) if v0 else t['lv'];pl=[];V=[]
    for q in X:
        ot=[(u['n'],j) for u in U if u['id'] not in N for j in u.get('pl') or [] if casa(j[0],q['n'])>=4 and abs(j[4]-q['y'])<=1]
        if (c,q['n']) in{('t17','A. García'),('t28','J. Pérez'),('t18','Nicolás González')}: ot=[]          # son otros, con el mismo nombre
        if ot: choca.append((t['n'],q['n'],ot[0][0],q['pj']));continue
        o=[j for u in U if u['id'] in N for j in (u.get('_v') or u.get('pl') or []) if casa(j[0],q['n'])>=(3 if u['id']==c else 4) and abs(j[4]-q['y'])<=1];o=o[0] if o else None
        n=o[0] if o and len(no(o[0]))>len(no(q['n'])) else q['n'];y=o[4] if o else q['y'];pj,g=(o[7],o[8]) if o else (0,0)
        m=[p for p in FUL.get(no(n),()) if J[p]['a'].year-y>=16 and J[p]['z'].year-y<=41 and J[p]['pos'].most_common(1)[0][0]==OL2[q['l']] and J[p]['c'].most_common(1)[0][0]=='Uruguay']
        if len(m)==1 and J[m[0]]['pj']+(q['pj'] or 0)>pj: pj=J[m[0]]['pj']+(q['pj'] or 0);g=max(g,J[m[0]]['g']+q['g']);L['carrera anterior']+=1
        elif q['pj'] and q['pj']>pj: pj,g=q['pj'],max(g,q['g'])
        if o: L['ya estaba en la B']+=1
        j=[n,q['d'],q['l'],q['p'],y,0,0,pj,g,q['h'] or (o[9] if o else None),str(o[10]) if o and o[2]==q['l'] else ''];pl.append(j)
        V.append(float(np.dot(ras(j,pj,g),w))+(3.5*(min(1,q['pj']/26)-.5) if q['pj'] is not None else 0))
    v1=[[0,0,j[2],0,0,v] for j,v in zip(pl,V)];d=base-fz(v1)
    for j,v in zip(pl,V):
        rg=random.Random(int(hashlib.md5((c+j[0]).encode()).hexdigest()[:8],16));e=ANIO-j[4];j[5]=int(round(max(base-9,min(base+7,v+d))));pr=max(0,min(1,.35+(j[5]-base)/14))
        j[6]=min(97,j[5]+(round(max(0,26-e)*(.35+.85*pr)*rg.uniform(.75,1.15)) if e<26 else 0))
    pl.sort(key=lambda j:-j[5]);t['_v']=v0;t['pl']=pl;L['jugadores nuevos']+=len(pl)
    print(t['n'],'nivel',t['lv'],round(fz(pl),1),collections.Counter(j[2] for j in pl),[(j[0],ANIO-j[4],j[5],j[6],j[7],j[8]) for j in pl[:7]])
for t in U: t.pop('_v',None)
print(dict(L));print('ya están en otro club:',choca)
os.makedirs(A+'pq28',exist_ok=True)
for x in os.listdir(A+'pq'): shutil.copy(A+'pq/'+x,A+'pq28/'+x)
open(A+'pq28/sudamerica.json','w').write(json.dumps(S,ensure_ascii=False,separators=(',',':')))
out={}
for t in U:
    for j in t.get('pl') or []:
        o=viejo.get(f'{j[0]}|{j[4]}')
        if o and (j[7]>o[7]): out[h36(f'{j[0]}|{j[4]}')]=(str(o[10]),j[7]-o[7],max(0,j[8]-o[8]),0,0)
open(A+'master-futbol/datos26c.txt','w').write(''.join(k+v[0].ljust(2)+b36(v[1],2)+b36(v[2],2)+'00' for k,v in out.items()));print('para partidas empezadas',len(out))
print('uruguayos en cero ahora',sum(not j[7] for t in U for j in t.get('pl') or []),'de',sum(len(t.get('pl') or []) for t in U))
