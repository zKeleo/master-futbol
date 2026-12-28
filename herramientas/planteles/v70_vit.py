import asyncio,json
from base import corre
def f(n,q):
    async def a(pg,ev):
        await pg.wait_for_timeout(3000);await ev(q);await pg.wait_for_timeout(900);await pg.screenshot(path=f'c-{n}-844.png')
        print(n,await pg.evaluate("()=>[...document.querySelectorAll('.hv-t')].filter(e=>{const i=e.querySelector('img'),s=e.querySelector('span');if(!i)return 0;const a=i.getBoundingClientRect(),b=s.getBoundingClientRect();return a.bottom>b.bottom+1||a.top<b.top-1}).length"))
    return a
for n,m,W,H,q in [('w1','mc',844,390,"()=>{ui.tab='mcClub';ui.ecV='vit';render()}"),('w2','mj',844,390,"()=>{ui.tab='mjVit';render()}"),('w3','mc',1180,820,"()=>{ui.tab='mcClub';ui.ecV='vit';render()}"),('w4','mj',740,360,"()=>{ui.tab='mjVit';render()}")]:
    asyncio.run(corre(m,f(n,q),W,H,json.load(open(f'largo-{m}.json'))['L'],2))
