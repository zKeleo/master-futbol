import json
O=json.load(open('/home/claude/datos/jugadores.json'));U={t['id']:t for t in json.load(open('/home/claude/datos/mundo-junto.json'))['equipos']}
R=[('Yamal',250),('Erling Haaland',220),('Jude Bellingham',200),('Olise',200),('Mbappé',200),('Pedri',150),('Vinícius',130),('Arda Güler',120),('Diomande',120),('Antonio Nusa',70),('Musiala',80),('Lennart Karl',60),('Harry Kane',60),('El Mala',55),('Álvaro Montero',0),('Almada',18),('Matías Arezo',6),('Maxi Gómez',1.5),('Leonardo Fernández',7),('Merentiel',5.5)]
for n,v in R:
    if not v: continue
    c=[(x,U[k]) for k,l in O.items() for x in l if n in x['n']];c.sort(key=lambda z:-z[0]['v'])
    print(f'{n:20} real {v:>6}  ->',', '.join(f"{x['v']/1e6*.9:.1f} ({x['n']}, {t['n']}, {x['lv']}/{x['t']})" for x,t in c[:2]) or 'NO ESTÁ')
T=[('Peñarol','URU',38.4),('Nacional','URU',22.7),('Boca Juniors','ARG',149.2),('River Plate','ARG',127),('Colonia','GER',165),('Bayern','GER',1040)]
for n,p,v in T:
    for k,l in O.items():
        if n.lower() in U[k]['n'].lower() and U[k]['p']==p and U[k]['lv']>60: print(f"{U[k]['n']:20} real {v:>6}  -> {sum(x['v'] for x in l)/1e6*.9:.1f}")
