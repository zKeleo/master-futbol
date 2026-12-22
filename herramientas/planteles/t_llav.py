# las llaves de las copas en pantalla de celular: qué copas hay y cuántas rondas
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
W,H=(int(x) for x in (sys.argv[3] if len(sys.argv)>3 else '844x390').split('x'))
exec(arma("""    await pg.set_viewport_size({'width':W,'height':H})
    HS=sys.argv[5] if len(sys.argv)>5 else '1'
    r=await ev(("()=>{S.config.ritmo='todos';const h=HASTA||1;if(h===1){while(!S.se.fin)jugarFecha();}else{const c=S.se.copas['CID'];while(!S.se.fin&&!(c.ko.filter(Boolean).length>=h&&c.ko.filter(Boolean).pop().ties.some(t=>t.legs.length)))jugarFecha();}ui.rev=null;return Object.keys(S.se.copas).map(id=>{const c=S.se.copas[id];return[id,nomComp(id),c.n,c.plan.R,c.def.formato,c.def.llavesIV,(c.ko||[]).map(r=>r?r.ties.length:0).join(',')]}).sort((a,b)=>b[3]-a[3])}").replace('HASTA',HS).replace('CID',(sys.argv[4] if len(sys.argv)>4 else 'x').split(',')[0]))
    for x in r: print(x)
    for id in sys.argv[4].split(',') if len(sys.argv)>4 else [r[0][0]]:
        await ev("()=>{ui.tab='copas';ui.copa='%s';render();const h=[...document.querySelectorAll('#vista h2')].find(h=>/Eliminatorias/.test(h.textContent))||document.querySelector('.cuadro');if(h)h.scrollIntoView({block:'start'})}"%id);await pg.wait_for_timeout(300);await pg.screenshot(path="/home/claude/ref/k-%s-%s%s.png"%(W,id,HS if HS!="1" else ""))
    # RONDA: la lista de una ronda anterior y un cruce elegido
        if await pg.query_selector('[data-act=llRon][data-v="0"]') and HS=='1':
            await pg.click('[data-act=llRon][data-v="0"]');await pg.wait_for_timeout(200);await pg.screenshot(path='/home/claude/ref/k-%s-%s-l.png'%(W,id));await pg.click('[data-act=llRon][data-v="c"]')
        n=await pg.query_selector_all('.lk[data-act=llVer]')
        if n: await n[1].click();print('elige',await ev("()=>document.querySelector('.ll-d p').textContent"))
""",sys.argv[1],sys.argv[2]))