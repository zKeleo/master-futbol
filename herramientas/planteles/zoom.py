import asyncio,sys
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':844,'height':390},device_scale_factor=4)
        for k in ('jugada','jugadagol','jugadadef','jugadaarq','jugadavol'):
            await pg.goto(f'file:///home/claude/img/n-mj-{k}.html');await pg.wait_for_timeout(500);await pg.screenshot(path=f'/home/claude/img/z-{k}.png')
        await b.close()
asyncio.run(m())
from PIL import Image
d=lambda k,x,y,w=90,h=100:Image.open(f'/home/claude/img/z-{k}.png').convert('RGB').crop((x*4,y*4,(x+w)*4,(y+h)*4))
L=[d('jugadadef',72,110),d('jugadadef',290,190),d('jugadadef',440,70),d('jugadadef',545,165),d('jugadadef',670,165),d('jugadaarq',225,125),d('jugadaarq',500,145),d('jugada',270,185),d('jugada',235,70),d('jugada',660,80),d('jugadagol',420,115),d('jugadagol',680,140),d('jugadagol',520,75),d('jugadavol',140,195),d('jugadavol',670,125)]
R=Image.new('RGB',(5*365,3*405))
for i,a in enumerate(L):R.paste(a,((i%5)*365,(i//5)*405))
R.save('/home/claude/img/zoom.png')
