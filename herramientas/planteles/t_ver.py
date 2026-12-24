# La previa y el entretiempo con clubes de estilos distintos
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await pg.set_viewport_size({'width':844,'height':390})
    for i,(m,r) in enumerate([('River Plate','Boca Juniors'),('Vélez Sarsfield','Gimnasia La Plata'),('São Paulo','Flamengo')]):
        await ev("([m,r])=>{const q=n=>Object.values(S.teams).find(t=>t.n===n&&t.p!=='URU');S.mc.club=q(m).id;S.mc.on=[];S.mc.en={};S.mc.les={};mcMejores();S.mc.pv=pvNuevo('',q(m).id,q(r).id,0);ui.tab='mcSem';ui.pvf=null;render()}",[m,r]) if 0 else await pg.evaluate("a=>__t(`(${a[0]})(${JSON.stringify(a[1])})`)",["([m,r])=>{const q=n=>Object.values(S.teams).find(t=>t.n===n&&t.p!=='URU');S.mc.club=q(m).id;S.mc.on=[];S.mc.en={};S.mc.les={};mcMejores();S.mc.pv=pvNuevo('',q(m).id,q(r).id,0);ui.tab='mcSem';ui.pvf=null;render()}",[m,r]])
        await pg.wait_for_timeout(500);await pg.screenshot(path=f'/home/claude/ref/v{i}a.png')
        await ev("()=>{const p=pvA();p.st='viv';let r;do r=pvMin(p);while(r!=='ent'&&!p.ent2&&p.st!=='fin');p.ent2=0;p.ent=1;p.pa=1;render()}");await pg.wait_for_timeout(500);await pg.screenshot(path=f'/home/claude/ref/v{i}b.png')
""",'ARG','sudamerica'))
