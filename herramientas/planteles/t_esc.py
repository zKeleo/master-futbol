import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{ui.tab='inicio';render()}");await pg.wait_for_timeout(500)
    print(await pg.evaluate("(()=>{const c=document.querySelector('.ib-k .ib-c'),e=c.firstElementChild,a=c.getBoundingClientRect(),b=e.getBoundingClientRect(),q=getComputedStyle(e);return[e.outerHTML.slice(0,60),a.x,a.width,b.x,b.y-a.y,b.width,b.height,q.margin,q.display,q.position,q.transform,q.top]})()"))
    for n in ['Montevideo City Torque','Universidad Católica del Ecuador']:
        await ev("()=>{const t=S.teams[S.mc.club];t.n='"+n+"';delete t.c;ui.tab='inicio';render()}");await foto('n'+str(len(n)))
        print(await pg.evaluate("(()=>{const q=document.querySelector('.ib-k small');return[q.textContent,q.scrollWidth,q.clientWidth]})()"))
""",'URU','sudamerica'))
