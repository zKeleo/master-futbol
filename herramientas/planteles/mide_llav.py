# ¿algún nombre o sigla se corta en las llaves?
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await ev("()=>{S.config.ritmo='todos';while(!S.se.fin)jugarFecha();ui.rev=null}")
    for W,H in ((844,390),(932,430),(771,393),(667,375),(1280,800)):
        await pg.set_viewport_size({'width':W,'height':H})
        print(W,await ev("()=>{let n=0,c=[];for(const id in S.se.copas){const C=S.se.copas[id];if(!C.plan.R||!C.ko.length||C.plan.R<2)continue;ui.tab='copas';ui.copa=id;ui.ll=null;render();for(const b of document.querySelectorAll('.ll .lk b,.ll-f strong span,.ll h3')){n++;const r=document.createRange();r.selectNodeContents(b);const x=r.getBoundingClientRect(),p=b.closest('.lk')?b.getBoundingClientRect():b.parentElement.getBoundingClientRect();if(x.width>p.width+1)c.push(b.textContent+' '+Math.round(x.width-p.width));}if(document.documentElement.scrollWidth>innerWidth)c.push('se pasa de ancho '+id);}return[n,c.length,[...new Set(c)].slice(0,12).join(', ')]}"))
""",sys.argv[1],sys.argv[2]))
