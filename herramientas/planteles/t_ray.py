import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await pg.set_viewport_size({'width':844,'height':390})
    await ev("()=>{const a=S.teams[S.mc.club],p=Object.values(S.teams).find(t=>t.n==='Peñarol');for(let i=0;i<3;i++)jugarFecha();mcMejores();ui.rev=null;ui.tab='mcSem';const v=figVest;figVest=()=>v(p.id);render()}")
    await pg.click('.mc-top [data-act=jugar], #top [data-act=jugar]');await pg.click('[data-act=pvIr]')
    await ev("()=>{const p=pvA();let r;do r=pvMin(p);while(r!=='ent'&&!p.ent2&&p.st!=='fin');p.ent2=0;p.ent=1;p.pa=1;ui.fg=null;render()}");await pg.wait_for_timeout(500);await (await pg.query_selector('.en-v')).screenshot(path='/home/claude/ref/Vestuario a rayas.png')
""",'URU','sudamerica'))
