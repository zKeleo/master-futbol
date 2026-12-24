"""La base de origen inventaba el año de nacimiento cuando no lo tenía (Roque Santa Cruz 2002, Fábio 2006). Se corrige con FotMob (mismo club y mismo nombre) y,
donde no hay, con Transfermarkt. Al que cambia mucho de edad se le rehace el techo. Lee pq29/ y pq27/, deja pqc/ y anios.json (clave nueva -> año viejo)."""
import json,glob,collections,os,re,csv,random,hashlib
A='/home/claude/'
src=open(A+'fd/cruza.py').read();exec(src.split("SE=coll")[0])       # no(), PR (Transfermarkt)
E={}
for f in glob.glob(A+'fd/fot/eq/*.json'):
    e=json.load(open(f))
    if e and e['pl']: E[f]=e
Q=collections.defaultdict(set)
for f,e in E.items():
    for x in e['pl']: Q[(no(x[0]),(x[1] or '')[:4])].add(f)
GEN=set('fc cf ca sc ac club de futbol football deportivo atletico cd sporting athletic united city real cs sv vfl as ss us afc fk sk nk ec esporte clube futebol del la el sad'.split());tk=lambda s:{w for w in no(s).split() if len(w)>2 and w not in GEN}
TM=collections.defaultdict(list)
for q in PR.values(): TM[q['n']].append(q)
MANO={('t27','Esteban de Lima'):2005,('t27','Lucão'):2001,('t27','Enzo Acosta'):2005,('t30','Nicolás Morales'):1998,('t16','Mariano Aguilera'):2003,('t16','César Nunes'):1999}
for f in('uru_b_pu.txt','sud_pu.txt'):
    if os.path.exists(A+'fd/'+f):
        for l in open(A+'fd/'+f):
            c=l.strip().split('|');m=re.search(r'dice (\d{4})',l)
            if m: MANO[(c[0],c[1])]=int(m[1])
F=['sudamerica','europa','norteamerica','asia','africa'];P={f:json.load(open(A+('pq29/' if f=='sudamerica' else 'pq27/')+f+'.json')) for f in F}
# cuánto margen de crecimiento tiene uno de cada edad, con los que no cambian
MA=collections.defaultdict(list);V={};n=collections.Counter()
for f in F:
    for t in P[f]['equipos']:
        pl=t.get('pl') or [];v=collections.Counter(x for j in pl for x in Q.get((no(j[0]),str(j[4])),()));L=collections.defaultdict(list)
        if v and v.most_common(1)[0][1]>=4:
            for x in E[v.most_common(1)[0][0]]['pl']:
                if x[1]: L[no(x[0])].append(int(x[1][:4]))
        for j in pl:
            w=no(j[0]);h=L.get(w,[]);y=None
            if (t['id'],j[0]) in MANO: y=MANO[(t['id'],j[0])];n['a mano']+=1
            elif len(h)==1: y=h[0]
            elif not h and len(w.split())>1:
                q=[p for p in TM.get(w,[]) if tk(p['c'])&tk(t['n'])]
                if len(q)==1 and q[0]['y']!=j[4]: y=q[0]['y'];n['por Transfermarkt']+=1
            if y and y!=j[4] and 1975<=y<=2011 and sum(1 for z in pl if z[0]==j[0])==1: V[(t['id'],j[0],j[4])]=y
            else: MA[2026-j[4]].append(j[6]-j[5])
ME={e:sorted(x)[len(x)//2] for e,x in MA.items() if len(x)>20};print('margen por edad',sorted(ME.items())[:22]);S={}
for f in F:
    for t in P[f]['equipos']:
        for j in t.get('pl') or []:
            y=V.get((t['id'],j[0],j[4]))
            if not y: continue
            a,b=2026-j[4],2026-y;S[f"{t['id']}|{j[0]}|{y}"]=j[4];n['corregidos']+=1;n['por 3 o más']+=abs(a-b)>=3
            m0,m1=ME.get(a,0),ME.get(b,0 if b>25 else ME[17]);
            if abs(a-b)>=2 or b>=28:
                r=int(hashlib.md5(j[0].encode()).hexdigest()[:4],16)/65535;g=j[6]-j[5]
                j[6]=min(97,j[5]+max(0,round(m1*(g/m0 if m0>1 and 0<g else .7+.6*r)) if m1 else 0))
            j[4]=y
            if (j[7]or 0)>max(6,(b-15.5)*48): j[7]=j[8]=0;n['partidos de otro']+=1
os.makedirs(A+'pqc',exist_ok=True)
for f in F: open(A+f'pqc/{f}.json','w').write(json.dumps(P[f],ensure_ascii=False,separators=(',',':')))
json.dump(S,open(A+'fd/anios.json','w'),ensure_ascii=False);print(dict(n));T={t['id']:t for f in F for t in P[f]['equipos']}
print([(t['n'],j[0],S[k],j[4],j[5],j[6],j[7]) for t in T.values() for j in t.get('pl') or [] for k in[f"{t['id']}|{j[0]}|{j[4]}"] if k in S and abs(S[k]-j[4])>8][:25])
