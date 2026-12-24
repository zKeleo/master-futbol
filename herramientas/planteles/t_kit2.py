# Las camisetas de verdad, como salen en el juego. bash probar.sh t_kit2.py sudamerica|europa...
import sys;sys.path.insert(0,'/home/claude/scripts')
import json
from mkfp import arma
sys.path.insert(0,'/home/claude/kits')
from fichas import E
G=sys.argv[1] if len(sys.argv)>1 else 'sudamerica';a,b=(int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '0-240').split('-'))
L=[[e['p'],e['n'],(e['c1'] or '#888888'),(e['c2'] or e['c1'] or '#eeeeee')] for e in E if e['f'] in G.split(',')][a:b]
JS="()=>{const L="+json.dumps(L)+r""";document.body.innerHTML='<div style="background:#1f6b45;display:grid;grid-template-columns:repeat(24,1fr);gap:3px;font:9px system-ui;color:#fff;padding:3px">'+L.map(([p,n,c1,c2])=>`<div style="text-align:center;overflow:hidden;white-space:nowrap">${kitCam(kitT({p,n,c1,c2}),{w:52})}<br>${n.slice(0,11)}</div>`).join('')+'</div>';}"""
exec(arma("""    await pg.set_viewport_size({'width':1450,'height':620})
    await ev(JS);await pg.wait_for_timeout(500);await pg.screenshot(path='/tmp/kk.png')
""",'URU','sudamerica'))
