import asyncio,json
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':844,'height':390})
        for k in ('jugada','carrera'):
            await pg.goto(f'file:///home/claude/lienzo/project/j-{k}.dc.html');await pg.wait_for_timeout(700);await pg.screenshot(path=f'/home/claude/img/lz-{k}.png')
        await b.close()
asyncio.run(m())
