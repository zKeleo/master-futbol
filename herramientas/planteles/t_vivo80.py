# El partido en vivo sobre el final, empatado
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await pg.set_viewport_size({'width':844,'height':390})
    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');for(let i=0;i<13;i++)jugarFecha();mcMejores();ui.rev=null;ui.tab='mcSem';render()}")
    await pg.click('.mc-top [data-act=jugar], #top [data-act=jugar]');await pg.click('[data-act=pvIr]')
    await ev("()=>{const p=pvA();while(p.min<80&&p.st!=='fin')pvMin(p);p.ent2=0;p.ent=0;p.gm=p.gr=1;p.go=[];p.pa=1;ui.fg=null;render()}");await pg.wait_for_timeout(500);await pg.screenshot(path='/home/claude/ref/vivo80.png')
""",'URU','sudamerica'))
