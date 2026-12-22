import sys;sys.path.insert(0,'/home/claude/scripts')
from t_retos_base import corre,F
async def cuerpo(pg,ev,foto):
    await foto('r0');await pg.click('[data-act=rtLista]');await foto('r1')
    for k in ['asc','fun','cla','pai','inv']:
        await pg.click(f'[data-act=rtVer][data-v={k}]');await foto('r1'+k)
    await pg.click('[data-act=rtVer][data-v=ocho]');await pg.click('[data-act=rtElegir]');await foto('r2');await ev(F)
    for k in ['fun','cla','chi']:
        await ev("()=>{ui.mcn.paso='rtclub';ui.mcn.rt='"+k+"';render()}");await foto('r2'+k)
    print(await ev("()=>Object.keys(RETOS).map(k=>k+' '+rtPueden(k).length).join(', ')"))
    for k in ['ocho','asc','can','cla','fun','inv','chi','pai']:
        for n in [96,12]:
            print(await ev(f"()=>prueba('{k}',{n})"));await foto('f'+k+str(n))
    print('medallas',await ev("()=>rtMed().map(m=>m.k+' '+m.n+' '+(m.e?m.e.length:'-')).join(', ')"))
corre(cuerpo)
