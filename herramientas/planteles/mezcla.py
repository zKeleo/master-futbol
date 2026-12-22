"""Junta la bajada nueva con las anteriores: a cada jugador le completa lo que en la última no vino (partidos, selección, popularidad, altura, fecha)."""
import json,sys,subprocess
R='/home/claude/master-futbol-paquetes';H=subprocess.run(['git','-C',R,'log','--format=%h','origin/planteles-datos','--','planteles/planteles.json'],capture_output=True,text=True).stdout.split()
L=[json.loads(subprocess.run(['git','-C',R,'show',h+':planteles/planteles.json'],capture_output=True).stdout) for h in H]
P=L[0];U={t['id']:t for t in json.load(open('/home/claude/datos/mundo-junto.json'))['equipos']}
def pocas(P): return sorted([(U[k]['lv'],U[k]['n'],round(sum(1 for j in c['j'] if j.get('k'))/len(c['j']),2)) for k,c in P['clubes'].items() if k in U and c['j'] and sum(1 for j in c['j'] if j.get('k'))/len(c['j'])<.35],reverse=True)
print('bajadas',[(h,len(x['clubes']),sum(1 for c in x['clubes'].values() for j in c['j'] if j.get('k'))) for h,x in zip(H,L)]);a=pocas(P);print('antes',len(a),a[:14])
n=0
for V in L[1:]:
    ix={}
    for c in V['clubes'].values():
        for j in c['j']: ix.setdefault((j['n'],j.get('p')),[]).append(j)
    for k,c in P['clubes'].items():
        o=V['clubes'].get(k)
        if o and o['j'] and not c['j']: c.update(o);n+=len(o['j']);continue
        ay={j['n']:j for j in (o or {'j':[]})['j']}
        for j in c['j']:
            q=ay.get(j['n']) or (ix.get((j['n'],j.get('p')),[None])[0] if len(ix.get((j['n'],j.get('p')),[]))==1 else None)
            if q and not(j.get('f') and q.get('f') and j['f']!=q['f']):
                for x in q:
                    if q[x] is not None and j.get(x) is None: j[x]=q[x];n+=1
print('datos completados',n);a=pocas(P);print('después',len(a),a[:14])
json.dump(P,open(sys.argv[1],'w'),ensure_ascii=False,separators=(',',':'))
