import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();ui.rev=null;ui.tab='mcSem';render()}")
    for k,t in [('semana','mcSem'),('equipo','mcEq'),('mercado','mcMerc'),('tabla','ligas'),('copas','copas'),('cantera','mcCan'),('club','mcClub')]:
        await pg.click(f'[data-act=tab][data-v={t}]');await pg.wait_for_timeout(300);await pg.screenshot(path=f'/home/claude/ref/{k}.png')
""",'URU','sudamerica'))
