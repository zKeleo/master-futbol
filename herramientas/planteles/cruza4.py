# temporada 2026 de la B uruguaya (BeSoccer, plantilla de cada club): da los partidos y goles de ese año, como piso de la carrera
import json,collections
exec(open('/home/claude/fd/cruza.py').read().split('PR={}')[0])
P=json.load(open('/home/claude/pq27/sudamerica.json'));T={t['id']:t for t in P['equipos']};U=[t for t in P['equipos'] if t['p']=='URU'];B={};c=None
for l in open('/home/claude/fd/uru_bs.txt'):
    l=l.strip()
    if '|' not in l:c=l;continue
    B[c]=[(x.split('|')[0],int(x.split('|')[1]),int(x.split('|')[2])) for x in l.split(';')]
def casa(a,b):
    a,b=no(a).split(),no(b).split()
    if a==b:return 5
    if len(a)<2 or len(b)<2:return 0
    if a[0][0]!=b[0][0] or (len(a[0])>1 and len(b[0])>1 and a[0]!=b[0]):return 0
    x,y=set(a[1:]),set(b[1:]);return 4 if x==y else 3 if x<=y or y<=x else 0
out={};L=collections.Counter()
for c,X in B.items():
    for n,pj,g in X:
        h=[(casa(j[0],n)+(1 if t['id']==c else 0),t,j) for t in U for j in t.get('pl') or [] if casa(j[0],n)>=(3 if t['id']==c else 5)]
        h.sort(key=lambda q:-q[0])
        if not h or len(h)>1 and h[0][0]==h[1][0]: L['sin pareja']+=1;continue
        _,t,j=h[0];k=f"{t['id']}|{j[0]}|{j[4]}";o=out.get(k,[0,0]);out[k]=[o[0]+pj,o[1]+(0 if j[2]=='P' else g)];L['estaba en cero' if not j[7] else 'ya tenía']+=1
json.dump(out,open('/home/claude/fd/cruce4.json','w'));print(dict(L),len(out))
for i in('t21','t23','t25','t27','t28','t30','t19','t20'): print(T[i]['n'],'quedan en cero:',[f"{j[0]} {2026-j[4]}" for j in T[i]['pl'] if not j[7] and f"{i}|{j[0]}|{j[4]}" not in out])
