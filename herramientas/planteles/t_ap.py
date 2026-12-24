import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'))
exec(arma("""    await pg.set_viewport_size({'width':W,'height':H})
    await ev("()=>{localStorage.setItem('master-futbol.prueba','1');for(let i=0;i<13;i++)jugarFecha();mcMejores();ui.rev=null;S.mc.ap={parejo:78,contra:52,presion:41};ui.tab='mcEq';ui.estT='como';render()}");await pg.wait_for_timeout(400);await pg.screenshot(path=f'/tmp/ap1_{W}.png')
    await pg.click('[data-act=estI]');await pg.wait_for_timeout(300);await pg.screenshot(path=f'/tmp/ap2_{W}.png')
    await ev("()=>{const t=S.mc.club,r=Object.values(S.teams).find(x=>x.id!==t&&S.jug[x.id]);const p=S.mc.pv=pvNuevo('',t,r.id,0);p.st='viv';let q;do q=pvMin(p);while(q!=='ent'&&!p.ent2);p.ent2=0;p.ent=1;p.pa=1;ui.pve='es';ui.tab='mcSem';render()}");await pg.wait_for_timeout(400);await pg.screenshot(path=f'/tmp/ap3_{W}.png')
""",'URU','sudamerica'))
