import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'))
exec(arma("""    await pg.set_viewport_size({'width':W,'height':H})
    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');for(let i=0;i<13;i++)jugarFecha();mcMejores();ui.rev=null;ui.tab='mcSem';render()}");await pg.click('.mc-top [data-act=jugar], #top [data-act=jugar]');await pg.click('[data-act=pvIr]')
    await ev("()=>{const p=pvA();pvCon(()=>{while(p.min<62)pvMin(p,true);p.gm=1;p.gr=0;pvOrden(p,1);while(p.min<67)pvMin(p,true);p.gm=1;p.gr=0;pvOrden(p,-1);});p.pa=true;render()}");await pg.wait_for_timeout(400)
    await pg.screenshot(path=f'/home/claude/ref/peso-{W}.png');print(await ev("()=>[...document.querySelectorAll('.rl span')].map(e=>e.textContent)"));print('desborda',await ev("()=>[...document.querySelectorAll('.rl')].filter(e=>e.scrollWidth>e.clientWidth+1).length"))
""",'URU','sudamerica'))
