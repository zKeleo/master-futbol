import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w,h in((844,390),(667,331),(1180,820),(932,430)):
            c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5,service_workers='block');pg=await c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)))
            await pg.goto('http://localhost:8765/index.html',wait_until='commit');await pg.wait_for_selector('#carga img');await pg.wait_for_timeout(700);await pg.screenshot(path=f'/home/claude/img/cg{w}.png');await pg.wait_for_timeout(1700)
            print(w,'se fue',await pg.evaluate("()=>!document.getElementById('carga')"),'inicio',await pg.evaluate("()=>document.querySelector('#vista').children.length"),er)
            await pg.reload();await pg.wait_for_timeout(150);print(' al recargar',await pg.evaluate("()=>!document.getElementById('carga')"));await c.close()
        await b.close()
asyncio.run(main())
