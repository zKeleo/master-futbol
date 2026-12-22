import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();ui.rev=null;ui.tab='mcEq';render()}")
    F=await ev('()=>Object.keys(FORMAS)');print(F)
    for i,k in enumerate(F[:7]):
        await pg.evaluate("k=>__t(`S.mc.f='${k}';mcMejores();render()`)",k);await pg.wait_for_timeout(200);await pg.screenshot(path=f'/home/claude/ref/v-p{i}.png',clip={'x':15,'y':160,'width':520,'height':230})
    await ev("()=>{ui.estT='rol';render()}");await pg.wait_for_timeout(200);await pg.screenshot(path='/home/claude/ref/v-p7.png',clip={'x':15,'y':160,'width':520,'height':230})
""",'URU','sudamerica'))
