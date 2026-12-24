import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
JS=r"""()=>{const T=Object.values(S.teams).filter(t=>FRANJAS.has(t.n)).slice(0,+N);document.body.innerHTML='<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px">'+T.map(t=>'<div style="height:345px">'+figVest(t.id).replace('<svg','<svg style="width:100%;height:100%"')+'</div>').join('')+'</div>';return T.map(t=>t.n)}"""
exec(arma("""    await pg.set_viewport_size({'width':1240,'height':700})
    print(await ev(JS.replace('+N','4')));await pg.wait_for_timeout(900);await pg.screenshot(path='/tmp/ve.png')
""",'URU','sudamerica'))
