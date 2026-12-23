# Fuerza de cada selección con los jugadores del paquete: python3 t_sel_niv.py [paquete]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
PQ=sys.argv[1] if len(sys.argv)>1 else 'mundo'
async def c(pg,ev,foto):
    r=await ev("()=>{const O=slPorPais();return Object.keys(SEL_COL).map(p=>[p,(O[p]||[]).length,Math.round(slFuerza(p,O)*10)/10]).sort((a,b)=>b[2]-a[2])}")
    print(' '.join(f'{a}{b:g}({n})' for a,n,b in r if n>=40));print('NV',','.join(f'{a}{b:.0f}' for a,n,b in r if n>=40));print('menos de 40:',' '.join(f'{a}({n})' for a,n,b in r if n<40))
corre(c,844,390,PQ)
