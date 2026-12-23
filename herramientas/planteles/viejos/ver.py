import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for n,w,h in [('s-formato-tel',844,700),('s-reglas-tel',844,560),('s-propio-tel',844,760),('s-copa-tel',844,620),('s-formato-tab',1180,820)]:
      pg=await b.new_page(viewport={'width':w,'height':h}); await pg.goto(f'file:///home/claude/lienzo/project/{n}.dc.html'); await pg.wait_for_timeout(400); await pg.screenshot(path=f'/home/claude/img/v-{n}.png')
    await b.close()
asyncio.run(main())
