"""Los puestos de todos los clubes, juntando seis fuentes: Transfermarkt (principal), Transfermarkt por los pases 2020-26, FotMob (planteles de hoy),
el lugar en que cada uno fue titular desde 2023 (API-Football, con la formación), EA FC (15 a 27) y Football Manager (2020 a 2023).
Lee pqc/ (arma_anios.py, con los años corregidos), deja pq30/ y puestos.txt (6 letras de nombre y año, y 2 de puesto) para las partidas empezadas. Antes: fd/cruza_*.py y fd/lugar_pu.py."""
import json,collections,os,sys
A='/home/claude/';exec(open(A+'fd/lugar_pu.py').read().split('if __name__')[0])
sc=open(A+'scripts/arma_datos27.py').read();i=sc.index('def h36');exec(sc[i:sc.index('b36=',i)])
TX,FO,EA,FM=[json.load(open(A+f'fd/cruce_{x}.json')) for x in('tmx','fot','ea','fm')]
s=open(A+'scripts/uru_pu29.txt').read();UR={s[i:i+6]:s[i+6:i+8].strip() for i in range(0,len(s),8)}
VA=json.load(open(A+'fd/anios.json'));VI={k.rsplit('|',1)[0]+'|'+str(y):k for k,y in VA.items()}      # clave vieja -> nueva
UB={}
for f in('uru_b_pu.txt','sud_pu.txt'):
    if os.path.exists(A+'fd/'+f):
        for l in open(A+'fd/'+f):
            c=l.strip().split('|')
            if len(c)>3 and c[3].isdigit(): k='|'.join(c[:3]);UB[VI.get(k,k)]=c[3][:2]
Gr={'P':{0},'D':{1,2,3,4},'M':{1,3,4,5,6,7,8},'A':{6,7,8,9}}
FW=[2,1.7,1.4,1,1]
def votos(k,sin=()):
    v=collections.Counter();f=[]
    t=tm(k) if 'tm' not in sin else None;x=(TX.get(k)or[[]])[0][:1] if 'tm' not in sin else []
    if t is not None: v[t]+=3;f.append('tm')
    if x and (t is None or x[0]!=t): v[x[0]]+=3 if t is None else 1.2;f.append('tx')
    if k in FO and 'fo' not in sin:
        for n,p in enumerate(FO[k][0][:5]): v[p]+=FW[n]
        f.append('fo')
    r=calc(I[k][4]) if k in I and 'li' not in sin else None
    if r and r[0]!=0:
        w=4.5*min(1,(r[2]+3)/18)
        for p,q in r[3].items():
            if q>=.08: v[p]+=w*q
        f.append('li')
    if k in EA and 'ea' not in sin:
        w=1 if EA[k][1]>=25 else .55
        for n,p in enumerate(EA[k][0][:4]): v[p]+=w*(2 if n==0 else 1.2 if n==1 else .9)
        f.append('ea')
    if k in FM and 'fm' not in sin:
        for p in FM[k][0][:5]: v[p]+=.6+(.3 if p in FM[k][2] else 0)
        f.append('fm')
    if not v and k in I and 'li' not in sin:
        r=calc(I[k][4],1)      # uno o dos partidos de titular: poco, pero es donde jugó
        if r and r[0]!=0:
            for p,q in r[3].items(): v[p]+=q
            f.append('li poco')
    return v,f
def elige(v,li):
    if li!='P': v.pop(0,None)
    if not v: return ''
    # un puesto pegado a otro (extremo por las dos bandas, 5 y 8) suma un poco para el lado del grupo
    P=max(v,key=lambda a:v[a]+.22*sum(q for b,q in v.items() if b!=a and X[a][b]<=3))
    R=[a for a in v if a!=P and v[a]>=max(1.0,.17*v[P])]
    return str(P)+(str(max(R,key=lambda a:v[a])) if R else '')
if __name__=='__main__':
    F=['sudamerica','europa','norteamerica','asia','africa'];n=collections.Counter();out={};HOM=set();pone=lambda h,q:(HOM.add(h) if out.get(h,q)!=q else None,out.__setitem__(h,q));Z=collections.defaultdict(lambda:[0,0]);u=[0,0,0]
    for quita in((),('tm',),('fo',),('li',),('ea',),('fm',)):pass
    os.makedirs(A+'pq30',exist_ok=True);falta=collections.defaultdict(list);cam=collections.Counter()
    # cuánto se parece a Transfermarkt cuando Transfermarkt no vota, y a lo revisado a mano en Uruguay
    c=collections.Counter()
    for f in F:
        d=json.load(open(A+f'pqc/{f}.json'));lv={t:c_['id'] for c_ in d['competiciones'] if c_.get('type')=='liga' for t in c_['teams']}
        for t in d['equipos']:
            for j in t.get('pl') or []:
                k=f"{t['id']}|{j[0]}|{j[4]}";h=h36(f'{j[0]}|{j[4]}');z=Z[lv.get(t['id'],t['p'])];z[0]+=1;v0=str(j[10] or '')
                r=R.get(k)
                if not j[7] and r and r['pj']: j[7],j[8]=r['pj'],r['g'];cam['partidos nuevos']+=1
                elif not j[7] and k in I and I[k][0]: j[7]=I[k][0];j[8]=max(I[k][1],0) if I[k][3]<.5 else round(I[k][1]/I[k][3]);cam['partidos nuevos']+=1
                if k=='t127|Matías Dufour|1999': j[2]='P';j[8]=0          # es arquero (FotMob)
                if j[2]=='P': z[1]+=1;pone(h,'0');j[10]='0';continue
                v,fu=votos(k);t0=tm(k)
                if t0 not in(None,0):
                    q=elige(votos(k,('tm',))[0],j[2])
                    if q: c['tot']+=1;c['igual']+=int(q[0])==t0;c['cerca']+=X[int(q[0])][t0]<=3;c['alguno']+=str(t0) in q;c['alguno cerca']+=min(X[int(a)][t0] for a in q)<=3
                h0=h36(f'{j[0]}|{VA[k]}') if k in VA else None;m=(UR.get(h) or h0 and UR.get(h0)) if t['p']=='URU' else None
                if m and v:
                    q=elige(collections.Counter(v),j[2])
                    if q: u[0]+=1;u[1]+=q[0]==m[0];u[2]+=min(X[int(a)][int(b)] for a in q for b in m)<=3
                q=m or UB.get(k) or elige(v,j[2])
                if q: z[1]+=1;n['+'.join(fu) if not m else 'a mano']+=1
                else: falta[t['id']+' '+t['n']].append([j[0],j[4],j[2],j[7]]);q=v0
                if q and v0:
                    cam['tot']+=1;cam['cambia el principal']+=q[0]!=v0[0];cam['estaba lejos']+=min(X[int(v0[0])][int(a)] for a in q)>3
                if q:
                    j[10]=q;pone(h,q)
                    if h0: pone(h0,q)
                    L='PDDDMMMAAA'[int(q[0])]
                    if (j[2]=='D')!=(L=='D'): cam['cambia de línea']+=1;j[2]=L
        open(A+f'pq30/{f}.json','w').write(json.dumps(d,ensure_ascii=False,separators=(',',':')))
    print('sin Transfermarkt, contra Transfermarkt',{a:round(b/c['tot'],3) if a!='tot' else b for a,b in c.items()});print('Uruguay a mano',u);print(cam)
    print(sum(z[1] for z in Z.values()),'de',sum(z[0] for z in Z.values()));print([(k,f'{z[0]-z[1]}/{z[0]}') for k,z in sorted(Z.items(),key=lambda x:x[1][1]-x[1][0]) if z[0]-z[1]>8])
    json.dump(falta,open(A+'fd/falta30.json','w'),ensure_ascii=False);open(A+'fd/puestos30.txt','w').write(''.join(k+v.ljust(2) for k,v in out.items() if k not in HOM));print(len(out),'homónimos que no van',len(HOM))
