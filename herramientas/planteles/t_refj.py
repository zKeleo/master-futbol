import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
s=arma("""    await ev("()=>{S.config.ritmo='todos';for(let i=0;i<14;i++)jugarFecha();mcMejores();ui.rev=null;ui.tab='mcSem';render()}");await pg.wait_for_timeout(400)
    r=await ev("()=>{const o={};for(const f of ['mcProx','camiseta','cara','jugNom','jugNv','pue','nvC','dot','plata','valorJ','mcForma','mcPos','ICO','CANCHA','pvBt','avatar','retrato'])try{o[f]=String(eval(f)).slice(0,900)}catch(e){o[f]=null};o.j=S.jug[S.mc.club].slice(0,3);o.club=S.mc.club;o.col=S.teams[S.mc.club];if(o.col.escudo)o.col={...o.col,escudo:'x'};return o}")
    import json;print(json.dumps(r,ensure_ascii=False,indent=1))
    await pg.click('.btn.prim');await pg.wait_for_timeout(500);await pg.screenshot(path='/home/claude/ref/previa.png')
    try:
        await pg.click('text=Empezar el partido',timeout=3000);await pg.wait_for_timeout(6000);await pg.screenshot(path='/home/claude/ref/vivo.png')
    except Exception as e: print('x',str(e)[:200])
""",'URU','sudamerica')
s=s.replace("await pg.fill('.mc-form input','Bruno Olivera')","await pg.screenshot(path='/home/claude/ref/crear.png');await pg.fill('.mc-form input','Bruno Olivera')").replace("await pg.click('[data-act=paNueva]')","await pg.screenshot(path='/home/claude/ref/inicio.png');await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(200);await pg.screenshot(path='/home/claude/ref/modo.png')")
exec(s)
