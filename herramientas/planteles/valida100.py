"""Compara los valores propios con cifras de prensa de unos 100 jugadores (solo para medir: esas cifras no entran al juego)."""
import json,math,unicodedata,sys
b=lambda s:''.join(c for c in unicodedata.normalize('NFD',(s or '').lower()) if not unicodedata.combining(c)).replace('ø','o').replace('ı','i').replace('ł','l').strip()
O=json.load(open('/home/claude/datos/jugadores.json'));P=json.load(open('/home/claude/datos/planteles-junto.json'))['clubes'];U={t['id']:t for t in json.load(open('/home/claude/datos/mundo-junto.json'))['equipos']}
ix={}
for k,l in O.items():
    for x in l: ix.setdefault(b(x['n']),[]).append((x,k))
F=[];no=[]
for r in open('/home/claude/datos/prensa100.txt'):
    n,v=r.strip().split('|');v=float(v);c=ix.get(b(n)) or []
    if not c: no.append(n);continue
    x,k=max(c,key=lambda z:z[0]['v']);j=next(j for j in P[k]['j'] if j['n']==x['n']);F.append((x['v']/1e6*.9/v,n,U[k]['n'],U[k]['lv'],x,j,v))
F.sort(key=lambda z:z[0])
e=[math.log(f[0]) for f in F];print('jugadores',len(F),'sesgo',round(sum(e)/len(e),2),'error típico x',round(math.exp(sum(abs(a) for a in e)/len(e)),2),'dentro de x1,5:',sum(abs(a)<math.log(1.5) for a in e),'no están',no)
if len(sys.argv)>1:
    for r,n,c,L,x,j,v in F: print(f"{r:5.2f} {n[:22]:22} {c[:16]:16} {L} {x['p']} {2027-int(x['f'][:4])} {x['lv']}/{x['t']} real {v:g} k{j.get('k')} s{j.get('s')} v{j.get('v')} u{(j.get('u') or [])[:2]}")
