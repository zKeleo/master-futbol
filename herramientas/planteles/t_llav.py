# las llaves de las copas en pantalla de celular: qué copas hay y cuántas rondas
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
W,H=(int(x) for x in (sys.argv[3] if len(sys.argv)>3 else '844x390').split('x'))
exec(arma("""    await pg.set_viewport_size({'width':W,'height':H})
    r=await ev("()=>{S.config.ritmo='todos';while(S.se.fecha<S.se.total-1&&!S.se.fin)jugarFecha();if(!S.se.fin)jugarFecha();ui.rev=null;return Object.keys(S.se.copas).map(id=>{const c=S.se.copas[id];return[id,nomComp(id),c.n,c.plan.R,c.def.formato,c.def.llavesIV,(c.ko||[]).map(r=>r?r.ties.length:0).join(',')]}).sort((a,b)=>b[3]-a[3])}")
    for x in r: print(x)
    for id in sys.argv[4].split(',') if len(sys.argv)>4 else [r[0][0]]:
        await ev("()=>{ui.tab='copas';ui.copa='%s';render();const h=[...document.querySelectorAll('#vista h2')].find(h=>/Eliminatorias/.test(h.textContent));if(h)h.scrollIntoView({block:'start'})}"%id);await pg.wait_for_timeout(300);await pg.screenshot(path=f'/home/claude/ref/k-{W}-{id}.png')
""",sys.argv[1],sys.argv[2]))
