"""Pone los planteles (jugadores.json) adentro de cada paquete: equipo.pl = [[nombre,dorsal,puesto,país,año,nivel,techo,partidos,goles,altura]]"""
import json,sys,os
D='/home/claude/master-futbol-paquetes/';O=sys.argv[1] if len(sys.argv)>1 else '/home/claude/pq/'
J=json.load(open('/home/claude/datos/jugadores.json'));import subprocess
for f in ['sudamerica','europa','norteamerica','asia','africa']:
    p=json.loads(subprocess.run(['git','-C',D,'show',f'main:{f}.json'],capture_output=True).stdout);n=0
    for t in p['equipos']:
        l=J.get(t['id'],[])
        if not l: continue
        t['pl']=[[x['n'],x['d'] or 0,x['p'],x['c'] or t['p'],int(x['f'][:4]),x['lv'],x['t'],*(x.get('k') or [0,0]),x.get('h')] for x in l[:32]];n+=len(t['pl'])
    s=json.dumps(p,ensure_ascii=False,separators=(',',':'));open(O+f+'.json','w').write(s);print(f,n,'jugadores',round(len(s.encode())/1e6,2),'MB')
