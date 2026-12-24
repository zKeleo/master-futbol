exec(open('/home/claude/fd/fot/lg.py').read().split("d=baja")[0])
def b(o):
    if isinstance(o,dict):
        if 'positionIdsDesc' in o: yield o
        for v in o.values(): yield from b(v)
    elif isinstance(o,list):
        for v in o: yield from b(v)
def plantel(i):
    p=baja(f'https://www.fotmob.com/teams/{i}/squad')
    if not p: return None
    t=(p.get('fallback') or {}).get(f'team-{i}') or {}
    return dict(n=(t.get('details') or {}).get('name'),p=(t.get('details') or {}).get('country'),pl=[[x['name'],x.get('dateOfBirth'),x.get('positionIdsDesc'),x.get('ccode'),x.get('shirtNumber')] for x in b((t.get('squad') or {}).get('squad') or [])])
