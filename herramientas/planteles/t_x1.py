import sys;sys.path.insert(0,'/home/claude/scripts')
from t_retos_base import corre,F
async def cuerpo(pg,ev,foto):
    await ev(F)
    print(await ev("()=>rtPueden('mal').map(([t,l])=>nombre(t)+': '+rtDebe(t).name).join(' | ')"))
    print(await ev("()=>rtPueden('diez').slice(0,18).map(([t,l])=>nombre(t)+' sin '+rtFigura(t)[0]+' '+rtFigura(t)[5]+' -> '+rtVara(t,l).pos).join(' | ')"))
    for k in ['mal','diez']:
        for n in [96,12]: print(await ev(f"()=>prueba('{k}',{n})"));await foto('x'+k+str(n))
    print(await ev("()=>rtMed().map(m=>m.k+' '+m.n).join(', ')"))
corre(cuerpo,*sys.argv[1:2])
