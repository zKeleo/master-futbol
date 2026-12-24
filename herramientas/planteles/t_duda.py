# El ayudante pregunta sobre el final. bash probar.sh t_duda.py 844x390
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'))
exec(arma("""    await pg.set_viewport_size({'width':W,'height':H})
    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');for(let i=0;i<13;i++)jugarFecha();mcMejores();ui.rev=null;ui.tab='mcSem';render()}")
    await pg.click('.mc-top [data-act=jugar], #top [data-act=jugar]');await pg.click('[data-act=pvIr]')
    await ev("()=>{const p=pvA();while(p.min<76&&p.st!=='fin')pvMin(p);p.ent2=0;p.ent=0;p.vac=[];p.on=p.on.map((k,i)=>k||p.ini[i]);p.gm=p.gr=1;p.les=[];p.pa=0;ui.pvc=null;ui.fg=null;render()}")
    for i in range(60):
        await pg.wait_for_timeout(300)
        if await pg.query_selector('.du'): break
        await ev("()=>{const p=pvA();if(p&&p.gm!==p.gr){p.gm=p.gr=1}if(p&&ui.pvc){ui.pvc=null;p.les=[];render()}}")
    print('sale',await ev("()=>{const p=pvA();return p&&[p.min,p.du,p.pa,pvPregunta(p),pvTasas(p).slice(0,2).map(x=>+x.toFixed(2))]}"));await pg.wait_for_timeout(400);await pg.screenshot(path=f'/home/claude/ref/du{W}.png')
    await pg.click('[data-act=pvDu][data-v=g]');await pg.wait_for_timeout(1500);print('sigue',await ev("()=>{const p=pvA();return p&&[p.min,p.du,p.pa,p.act,p.ev.slice(-3).map(e=>e[3]),pvTasas(p).slice(0,2).map(x=>+x.toFixed(2))]}"))
""",'URU','sudamerica'))
