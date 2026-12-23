"""El puesto exacto de cada jugador (lateral, extremo, mediapunta…). Sale de Wikipedia (texto "position" de la ficha) y del registro abierto Reep
(CC0, position_detail). A los que solo figuran como "defensa" o "volante" se les da el que le falta a su plantel. Deja datos/puestos.json: {club: [código por jugador]}.
Código: una o dos cifras (puesto principal y segundo): 0 ARQ, 1 LD, 2 DFC, 3 LI, 4 MCD, 5 MC, 6 MCO, 7 ED, 8 EI, 9 DC"""
import json,csv,re,unicodedata,collections,sys
A='/home/claude/';J=json.load(open(A+'datos/jugadores.json'));P=json.load(open(A+'datos/planteles-junto.json'))['clubes']
pd=json.load(open(A+'reep/r/data/position_detail.json'))
no=lambda s:re.sub(r'[^a-z ]','',unicodedata.normalize('NFD',s.lower().replace('ø','o').replace('ł','l').replace('đ','d').replace('ı','i'))).strip()
fe=lambda f:'-'.join(x.zfill(2) for x in f.split('-')) if f else ''
R=collections.defaultdict(set)
for r in csv.DictReader(open(A+'reep/r/data/people.csv')):
    q=pd.get(r['reep_id']) or r['position_detail']
    if q and r['date_of_birth']:
        for n in {r['name'],r['full_name']}:
            if n:R[(no(n).split()[-1] if no(n) else '',r['date_of_birth'])].add((no(n),q))
T=[(r'goalkeeper|arquero|portero',[0]),(r'right[- ](full[- ])?back|right[- ]wing[- ]?back|lateral derecho',[1]),(r'left[- ](full[- ])?back|left[- ]wing[- ]?back|lateral izquierdo',[3]),(r'cent(re|er)[- ]?(half|back)|central defen|sweeper|defensa central|zaguero',[2]),
 (r'full[- ]?back|wing[- ]?back|lateral',[13]),(r'defensive mid|holding mid|pivote|mediocentro defensivo',[4]),(r'attacking mid|mediapunta|playmaker|second striker|enganche',[6]),(r'central mid|mediocentro|box-to-box',[5]),(r'right[- ]mid|right[- ]wing(er)?\b|extremo derecho',[7]),(r'left[- ]mid|left[- ]wing(er)?\b|extremo izquierdo',[8]),(r'wing(er)?\b|wide mid|extremo',[78]),(r'striker|cent(re|er)[- ]?forward|centro-?delantero',[9])]
def lee(q):
    o=[]
    for t in re.split(r'[,/;]| and | or |\by\b|\|',(q or '').lower()):
        for rx,c in T:
            if re.search(rx,t):
                if c[0] not in o:o.append(c[0])
                break
    return o
g=lambda c:'P' if c==0 else 'D' if c<4 else 'M' if c<7 else 'A'
CU={'D':[(2,.5),(1,.25),(3,.25)],'M':[(5,.45),(4,.32),(6,.23)],'A':[(9,.44),(7,.28),(8,.28)]}
out={};st=collections.Counter();de=collections.Counter()
for cid,L in J.items():
    W={};
    for j in P.get(cid,{}).get('j',[]):W[(no(j['n']),fe(j.get('f')))]=j.get('q');W.setdefault(no(j['n']),j.get('q'))
    S=[]
    for x in L:
        a=lee(W.get((no(x['n']),fe(x['f'])),W.get(no(x['n']))))
        k=no(x['n']);C=R.get((k.split()[-1] if k else '',fe(x['f'])),())
        r=[q for n,q in C if n==k or n.split()[:1]==k.split()[:1]] or ([q for n,q in C] if len({q for _,q in C})==1 else [])
        b=lee(r[0]) if r else []
        # si Wikipedia es vaga, manda el registro; si dicen distinto, primero el de Wikipedia que coincide con la línea del plantel
        o=[c for c in a if c<10]+[c for c in b if c<10 and c not in a];v=[c for c in a+b if c>=10]
        if b and not [c for c in a if c<10]:o=[c for c in b if c<10]
        if 13 in v and not {1,3}&set(o):o.append(13)
        if 78 in v and not {7,8}&set(o):o=o+[78] if a[:1]!=[78] else [78]+o
        if x['p']=='P':o=[0]
        else:
            o=[c for c in o if c!=0];o.sort(key=lambda c:0 if g(c if c<10 else 2 if c==13 else 7)==x['p'] else 1)
        de['wiki' if a and any(c<10 for c in a) else 'registro' if b else 'vago' if a else 'nada']+=1;S.append(o)
    n=collections.Counter(o[0] for o in S if o and o[0]<10)
    def falta(op):return min(op,key=lambda c:(n[c]+.5)/dict(sum(CU.values(),[]))[c])
    for x,o in zip(L,S):
        if not o:o.append(falta([c for c,_ in CU[x['p']]]));n[o[0]]+=1
        elif o[0]>=10:o[0]=falta([1,3] if o[0]==13 else [7,8]);n[o[0]]+=1
    for o in S:o[:]=[c if c<10 else (3 if o[0]==1 else 1) if c==13 else (8 if o[0]==7 else 7) for c in o]
    out[cid]=[''.join(map(str,dict.fromkeys(o)))[:2] for o in S]
    for x,o in zip(L,S):st[(x['p'],o[0])]+=1
json.dump(out,open(A+'datos/puestos.json','w'),separators=(',',':'));print(dict(de));print(sorted(st.items()))
N={i:c for i,c in enumerate('ARQ LD DFC LI MCD MC MCO ED EI DC'.split())}
for t in ('t1','t2'):print(P[t]['n'],[(x['n'],''.join(N[int(c)]+' ' for c in q)) for x,q in zip(J[t],out[t])])
# el archivo para las partidas viejas: 6 letras (nombre y año) y 2 del puesto
def h36(t):
    h=0
    for c in t:
        for u in ([ord(c)] if ord(c)<65536 else [ord(c)]):h=(h*31+(u if u<65536 else 0xD800+((u-0x10000)>>10)))&0xffffffff
    if h>=1<<31:h-=1<<32
    h=abs(h);d='0123456789abcdefghijklmnopqrstuvwxyz';r=''
    while h:r=d[h%36]+r;h//=36
    return r.rjust(6,'0')
M={};
for cid,L in J.items():
    for x,q in zip(L,out[cid]):M[h36(x['n']+'|'+str(int(x['f'][:4])))]=q
t=''.join(k+q.ljust(2) for k,q in sorted(M.items()));open(A+'master-futbol/puestos.txt','w').write(t);print(len(M),len(t))
