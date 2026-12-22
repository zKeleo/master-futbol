# el simulador: la liga primero y las copas después. Y los colores de cada torneo en la tabla
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    async def f(t): 
        await pg.wait_for_timeout(350);await pg.screenshot(path='/home/claude/ref/s-'+t+'.png')
    print(await ev("()=>[PT.l.length]"))
    await ev("()=>{ui.tab='inicio';render()}");await pg.click('[data-act=partidas]');await pg.click('.pa-c:not(.act) [data-act=paAbrir]');await pg.wait_for_timeout(1500)
    r=await pg.evaluate('c=>__t(c)','''(()=>{S.config.ritmo='todos';const o={cop:0,err:[]};for(let y=0;y<2;y++){let n=0;while(!S.se.fin&&n++<300){jugarFecha(true);if(fePen())o.cop++;}if(!S.se.fin)o.err.push('no termina');for(const c in S.se.copas)if(!S.se.copas[c].champ&&S.se.copas[c].teams)o.err.push('sin campeon '+c);nuevaTemporada();}let n=0;while(n++<50&&!copasAparte(S.se.fecha+1).length)jugarFecha();S.config.ritmo='todos';ui.tab='ligas';render();return[!!S.mc,o,S.se.fecha]})()''');print(r)
    await pg.click('[data-act=jugar]');await ev("()=>scrollTo(0,0)");await f('liga');print(await ev("()=>[ui.tab,S.se.cop,document.querySelector('[data-act=jugar]').textContent]"));await pg.click('[data-act=jugar]');await f('copa');print(await ev("()=>[ui.tab,ui.copa,S.se.cop,document.querySelector('[data-act=jugar]').textContent]"))
    await pg.set_viewport_size({'width':1100,'height':900});await ev("()=>{ui.tab='ligas';const l=ligas().find(l=>l.p==='BRA'&&l.tier===1)||ligas().find(l=>l.p==='ITA'&&l.tier===1);ui.liga=l.id;ui.pais=l.p;render();scrollTo(0,0)}");await f('tabla')
""",sys.argv[1],sys.argv[2]))
