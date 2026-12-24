import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
JS="""()=>{const n=['Peñarol','Nacional','Danubio','Racing','Wanderers','Defensor Sporting','Progreso','Cerro','River Plate'],T=n.map(x=>Object.values(S.teams).find(t=>t.n===x)).filter(Boolean);document.body.innerHTML='<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px">'+T.map(t=>'<div style="height:232px">'+figVest(t.id).replace('<svg','<svg style="width:100%;height:100%"')+'</div>').join('')+'</div>';return T.map(t=>t.n)}"""
exec(arma("""    await pg.set_viewport_size({'width':1240,'height':720})
    print(await ev(JS));await pg.wait_for_timeout(900);await pg.screenshot(path='/tmp/ve.png')
""",'URU','sudamerica'))
