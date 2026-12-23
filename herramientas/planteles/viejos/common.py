import json, urllib.parse
BASE='/home/claude/datos/'
def C(completo,apodo,ciudad,estadio,cap,fundado,liga=0,segunda=0,copa=0,lib=0,sud=0,rec=0,inter=0,ult=None,gol=None):
    return dict(completo=completo,apodo=apodo,ciudad=ciudad,estadio=estadio,capacidad=cap,fundado=fundado,
      titulos=dict(liga=liga,segunda=segunda,copa=copa,libertadores=lib,sudamericana=sud,recopa=rec,intercontinental=inter),
      ultima_liga=ult,goleador=gol)
def N(n,div,lv,c1,c2,escudo,d):
    r=dict(n=n,division=div,lv=lv,c1=c1,c2=c2,escudo_url=escudo); r.update(d); return r
def W(title,lang='es'):
    return f'https://{lang}.wikipedia.org/wiki/'+urllib.parse.quote(title.replace(' ','_'))
def commons(path): return 'https://upload.wikimedia.org/wikipedia/commons/'+path
def save(code,obj):
    base={c['id']:c['n'] for c in json.load(open(BASE+f'base-{code}.json'))}
    obj={'pais':code,**obj}
    nuevos={c['n'] for c in obj['clubes_nuevos']}
    probs=[]
    for d,l in obj['miembros_2026'].items():
        if len(set(l))!=len(l): probs.append('dup '+d)
        for x in l:
            if x not in base and x not in nuevos: probs.append('miembro desconocido '+x)
    for i in base:
        if i not in obj['clubes']: probs.append('sin ficha '+i)
    # titulos vs campeones
    names={**{i:n for i,n in base.items()}}
    for kind in ('liga','copa'):
        cnt={}
        for y,n in obj['campeones'].get(kind,[]): cnt[n]=cnt.get(n,0)+1
        clubs=[(names[i],v) for i,v in obj['clubes'].items()]+[(c['n'],c) for c in obj['clubes_nuevos']]
        for n,v in clubs:
            t=v['titulos'][kind]
            if (t or 0)!=cnt.get(n,0): probs.append(f'{kind}: {n} ficha={t} lista={cnt.get(n,0)}')
    json.dump(obj,open(BASE+code+'.json','w'),ensure_ascii=False,indent=1)
    json.load(open(BASE+code+'.json'))
    print(code,'div',{d:len(l) for d,l in obj['miembros_2026'].items()},'nuevos',len(nuevos),'campeones',{k:len(v) for k,v in obj['campeones'].items()})
    print('\n'.join(probs) or 'sin problemas')
