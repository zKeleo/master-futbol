import json,collections
exec(open('/home/claude/fd/lugar_pu.py').read().split("if __name__")[0])
exec(open('/home/claude/scripts/arma_datos29.py').read().split("S=json.load")[0].replace('"""Puestos','x="""Puestos'))
s=open('/home/claude/scripts/uru_pu29.txt').read();U={s[i:i+6] for i in range(0,len(s),8)}
TX=json.load(open('/home/claude/fd/cruce_tmx.json'));SO=json.load(open('/home/claude/fd/cruce_ea.json'));FM=json.load(open('/home/claude/fd/cruce_fm.json'));C=collections.Counter();Z=collections.defaultdict(lambda:[0,0,0,set()]);falta=collections.defaultdict(list)
for f in ['sudamerica','europa','norteamerica','asia','africa']:
    d=json.load(open(f'/home/claude/pq/{f}.json'));lv={t:(c['p'],c.get('tier')) for c in d['competiciones'] if c.get('type')=='liga' for t in c['teams']}
    for t in d['equipos']:
        for j in t.get('pl') or []:
            k=f"{t['id']}|{j[0]}|{j[4]}";z=Z[lv.get(t['id'],(t['p'],0))];z[0]+=1
            if j[2]=='P': C['arquero']+=1;z[1]+=1
            elif tm(k) is not None: C['tm']+=1;z[1]+=1
            elif TX.get(k): C['tmx']+=1;z[1]+=1
            elif t['p']=='URU' and h36(f'{j[0]}|{j[4]}') in U: C['a mano']+=1;z[1]+=1
            elif k in I and calc(I[k][4]) and calc(I[k][4])[0]: C['por formación']+=1;z[1]+=1
            elif SO.get(k): C['fifa']+=1;z[1]+=1
            elif FM.get(k): C['fm']+=1;z[1]+=1
            else: C['falta']+=1;z[2]+=1;z[3].add(t['id'])
print(C);print([(k[0]+str(k[1] or '-'),f'{v[2]}/{v[0]}',len(v[3])) for k,v in sorted(Z.items(),key=lambda x:-x[1][2]) if v[2]>15])
