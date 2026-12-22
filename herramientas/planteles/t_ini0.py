import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':844,'height':390},device_scale_factor=1.5,service_workers='block');pg=await c.new_page()
    await pg.goto('http://localhost:8765/index.html?tienda=prueba');await pg.wait_for_timeout(620);await pg.screenshot(path='/home/claude/img/mc-carga.png');await pg.wait_for_selector('.in-bt');await pg.wait_for_timeout(3500);await pg.screenshot(path='/home/claude/img/mc-i0.png');await b.close()
asyncio.run(main())
