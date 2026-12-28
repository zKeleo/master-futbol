import json,os,sys,hashlib
from wm import *
from cand import CAND
F=json.load(open('archivos.json'));F.update(json.load(open('fotos_t.json')));F.update({k:v for d in (json.load(open('busca.json')) if os.path.exists('busca.json') else {}).values() for k,v in d.items()})
os.makedirs('img',exist_ok=True);n=0;mal=[]
for i in range(4):
    for t,L in CAND.items():
        if i>=len(L):continue
        x=L[i]
        v=F.get('File:'+x)
        if not v:mal.append((t,x,'no esta'));continue
        d='img/'+hashlib.md5(x.encode()).hexdigest()[:10]
        if os.path.exists(d):continue
        o=v['o'].split('?')[0];nm=o.rsplit('/',1)[1];sv=v['mime']=='image/svg+xml';T=[z for z in((960,) if v['mime']=='image/jpeg' and v['w']>1200 else ())+(500,330,250,120,60) if sv or z<v['w']];u=o.replace('/commons/','/commons/thumb/')+f'/{T[0]}px-{nm}'+('.png' if sv else '')
        try:b=baja(u,3);open(d,'wb').write(b);n+=1;print(t,i,flush=True)
        except Exception as e:mal.append((t,x,str(e)[:80]))
print(n,'bajadas',mal)
