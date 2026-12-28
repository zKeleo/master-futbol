import asyncio,json,sys
from base import corre
W,H=int(sys.argv[1]),int(sys.argv[2])
def f(k,q):
    async def a(pg,ev):
        await ev(q);await pg.wait_for_timeout(500);await pg.screenshot(path=f'c-{k}1-{W}.png')
        b=pg.locator('#vista [data-act=hiRet]');await b.scroll_into_view_if_needed();print(k,await pg.evaluate("()=>[...document.querySelectorAll('[data-act=hiRet],#top .prim')].map(e=>{const r=e.getBoundingClientRect();return[e.textContent,r.x|0,r.y|0,r.width|0,r.height|0]})"))
        await b.click();await pg.wait_for_timeout(400);await pg.screenshot(path=f'c-{k}2-{W}.png')
        await pg.wait_for_timeout(700);await pg.click('.hi-pr .prim');await pg.wait_for_timeout(700);print('sigue',await ev("()=>[!!hiRet(),!!document.querySelector('.hi-pr')]"))
        await b.click();await pg.wait_for_timeout(800);await pg.click('[data-act=hiSiRet]');await pg.wait_for_timeout(700);print('retirado',await ev("()=>[!!hiRet(),document.querySelector('.hi-gr h1').textContent]"))
    return a
asyncio.run(corre('mj',f('x',"()=>{ui.tab='mjCar';render()}"),W,H,json.load(open('largo-mj.json'))['L']))
asyncio.run(corre('mc',f('y',"()=>{S.mc.dt.n='Sergio Ledesma';ui.tab='mcClub';ui.ecV='car';render()}"),W,H,json.load(open('largo-mc.json'))['L']))
