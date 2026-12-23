# recorta una zona de una pantalla exportada, muy ampliada: cerca.py pantalla x y ancho alto salida [escala]
import asyncio,sys
from playwright.async_api import async_playwright
k,x,y,w,h,o=sys.argv[1:7];e=float(sys.argv[7]) if len(sys.argv)>7 else 10
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':844,'height':390},device_scale_factor=e)
        await pg.goto(f'file:///home/claude/img/n-mj-{k}.html');await pg.wait_for_timeout(400)
        await pg.screenshot(path=o,clip=dict(x=float(x),y=float(y),width=float(w),height=float(h)));await b.close()
asyncio.run(m())
