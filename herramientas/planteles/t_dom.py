import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();mcMejores();ui.rev=null;ui.tab='mcSem';render()}");await pg.wait_for_timeout(300)
    print(await pg.evaluate('c=>__t(c)',open('/home/claude/scripts/dom.js').read()))
""",'URU','sudamerica'))
