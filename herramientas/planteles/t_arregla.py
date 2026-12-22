import sys,json,subprocess;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
old=json.loads(subprocess.check_output(['git','-C','/home/claude/master-futbol-paquetes','show','HEAD:sudamerica.json']));V={t['n']+'|'+t['p']:t['escudo'] for t in old['equipos'] if t['n'] in('Peñarol','Flamengo','Danubio')}
exec(arma("""    await pg.evaluate("v=>{window.VV=v}",V)
    r=await ev("""+"\'\'\'"+"""async()=>{const v=window.VV,k=t=>t.n+'|'+t.p,F=()=>Object.values(S.teams).filter(t=>v[k(t)]).map(t=>[t.n,ESC[t.id].length]);for(const t of Object.values(S.teams))if(v[k(t)])ESC[t.id]=v[k(t)];delete S.escV;const a=F();await escArregla();return[a,F(),S.escV]}"""+"\'\'\'"+""");print(r)
""",'URU','sudamerica'))
