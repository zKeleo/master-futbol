import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
exec(arma("""    await pg.click('[data-act=tab][data-v=mcEq]');await foto('eq1')
    print(await ev('''()=>[...document.querySelectorAll('.ju')].map(e=>{const s=e.querySelector('span'),m=e.querySelector('em');if(!s||!m)return 0;return [s.innerText,s.scrollWidth-s.clientWidth,Math.round(s.getBoundingClientRect().width)]})'''))
""",'URU','sudamerica'))
