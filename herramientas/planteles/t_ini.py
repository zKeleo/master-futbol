import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();ui.rev=null;ui.tab='inicio';render()}")
    for w,h in [(667,331),(740,340),(844,390),(932,430),(1180,820)]:
        await pg.set_viewport_size({'width':w,'height':h});await pg.wait_for_timeout(250);await foto(f'i{w}')
    await pg.set_viewport_size({'width':844,'height':390});await ev("()=>{localStorage.setItem('master-futbol.prueba','1');render()}");await pg.click('[data-act=simIr]');await pg.wait_for_timeout(1500);await ev("()=>{ui.tab='inicio';render()}");await foto('sim1')
    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<20;i++)jugarFecha();ui.rev=null;ui.tab='inicio';render()}");await foto('sim2')
""",'URU','sudamerica'))
